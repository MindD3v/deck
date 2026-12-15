#!/usr/bin/env python3
"""Goldfish a Commander deck with the Solitaire Test.

The commander stays in the command zone. The script shuffles the other 99,
deals the hands the tests ask for, and plays a greedy on-the-play goldfish.
It writes a markdown report with results, red flags, and findings.

Mana costs and oracle text come from scryfall_cache.json. A Sol Ring is
played only when it is actually drawn.

Usage (from the repo root):
    python3 scripts/solitaire_test.py path/to/deck.md
    python3 scripts/solitaire_test.py path/to/deck.md --seed 20261001 --runs 5
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from copy import copy
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE_PATH = ROOT / "scryfall_cache.json"
SPELL_CAP = 14
REDUCERS = {
    "Baral, Chief of Compliance",
    "Goblin Electromancer",
    "Stormcatch Mentor",
}
BASIC_TYPE = {
    "Forest": "G",
    "Island": "U",
    "Mountain": "R",
    "Plains": "W",
    "Swamp": "B",
}
WIN_PIECES = {
    "Dualcaster Mage",
    "Twinflame",
    "Grapeshot",
    "Brain Freeze",
    "Aetherflux Reservoir",
    "Exquisite Blood",
    "Sanguine Bond",
    "Vito, Thorn of the Dusk Rose",
    "Exsanguinate",
}
COMBO_PAIRS = (
    ("Dualcaster Mage", "Twinflame"),
    ("Exquisite Blood", "Sanguine Bond"),
    ("Exquisite Blood", "Vito, Thorn of the Dusk Rose"),
)
HELD_UNLESS_USEFUL = {
    # Empty-table interaction. Leave it in hand so Test 6 can see it.
    "Counterspell",
    "Arcane Denial",
    "Swan Song",
    "It'll Quench Ya!",
    "Beast Within",
    "Nature's Claim",
    "Combustion Technique",
    "Firebending Lesson",
    "Iroh's Demonstration",
    "Boomerang Basics",
    "Octopus Form",
    "Origin of Metalbending",
    "Lightning Greaves",
    "Blasphemous Act",
    "Windfall",
    "Mana Geyser",
}


@dataclass
class Card:
    name: str
    mana_cost: str
    cmc: int
    type_line: str
    oracle: str
    color_identity: tuple
    produced_mana: tuple
    generic: int
    pips: list
    phyrexian: list
    is_land: bool
    is_creature: bool
    is_instant: bool
    is_sorcery: bool
    is_lesson: bool
    is_artifact: bool
    is_enchantment: bool
    table_cmc: int | None = None

    def fresh(self):
        return copy(self)


def parse_mana_cost(mana_cost: str):
    generic = 0
    pips = []
    phyrexian = []
    for symbol in re.findall(r"\{([^}]+)\}", mana_cost or ""):
        if symbol.isdigit():
            generic += int(symbol)
            continue
        if symbol == "X":
            continue
        parts = symbol.split("/")
        if "P" in parts:
            colors = [part for part in parts if part != "P"]
            phyrexian.append(frozenset(colors or ["C"]))
            continue
        if len(parts) > 1:
            pips.append(frozenset(parts))
            continue
        if symbol == "C":
            generic += 1
            continue
        pips.append(frozenset([symbol]))
    return generic, pips, phyrexian


def load_oracle():
    cache = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    by_name = {}
    for card in cache.values():
        if not isinstance(card, dict) or not card.get("name"):
            continue
        current = by_name.get(card["name"])
        if current is None or (card.get("released_at") or "") > (current.get("released_at") or ""):
            by_name[card["name"]] = card
    return by_name


def card_from_scryfall(raw, table_cmc=None):
    generic, pips, phyrexian = parse_mana_cost(raw.get("mana_cost") or "")
    type_line = raw.get("type_line") or ""
    return Card(
        name=raw["name"],
        mana_cost=raw.get("mana_cost") or "",
        cmc=int(raw.get("cmc") or 0),
        type_line=type_line,
        oracle=raw.get("oracle_text") or "",
        color_identity=tuple(raw.get("color_identity") or []),
        produced_mana=tuple(raw.get("produced_mana") or []),
        generic=generic,
        pips=pips,
        phyrexian=phyrexian,
        is_land="Land" in type_line,
        is_creature="Creature" in type_line,
        is_instant="Instant" in type_line,
        is_sorcery="Sorcery" in type_line,
        is_lesson="Lesson" in type_line,
        is_artifact="Artifact" in type_line,
        is_enchantment="Enchantment" in type_line,
        table_cmc=table_cmc,
    )


def parse_deck(path: Path, oracle):
    text = path.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    commander_match = re.search(r"## Commander\s+\*\*(.+?)\*\*", text)
    if not commander_match:
        raise SystemExit(f"{path} has no ## Commander **Name** line")
    commander_name = commander_match.group(1).strip()

    table_cmc = {}
    for line in text.splitlines():
        if not line.startswith("|") or line.startswith("| Name") or line.startswith("| ---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[2].isdigit():
            continue
        table_cmc[cells[0]] = int(cells[2])

    import_match = re.search(r"## Import list.*?```(.*?)```", text, re.S)
    if not import_match:
        raise SystemExit(f"{path} has no ## Import list code block")
    entries = []
    for line in import_match.group(1).splitlines():
        line = line.strip()
        match = re.match(r"^(\d+)\s+(.+)$", line)
        if match:
            entries.append((int(match.group(1)), match.group(2).strip()))

    if not entries:
        raise SystemExit(f"{path} import list is empty")

    missing = [name for _, name in entries if name not in oracle]
    if missing:
        raise SystemExit("Missing from scryfall_cache.json: " + ", ".join(missing))

    commander = card_from_scryfall(oracle[commander_name], table_cmc.get(commander_name))
    library = []
    saw_commander = False
    for qty, name in entries:
        if name == commander_name:
            saw_commander = True
            qty -= 1
        template = card_from_scryfall(oracle[name], table_cmc.get(name))
        library.extend(template.fresh() for _ in range(qty))
    if not saw_commander:
        raise SystemExit(f"{commander_name} is not in the import list")
    if len(library) != 99:
        raise SystemExit(f"Expected 99 cards in the library, found {len(library)}")
    return title, commander, library


def land_types(card):
    found = set()
    for name, color in BASIC_TYPE.items():
        if re.search(rf"\b{name}\b", card.type_line):
            found.add(color)
    return found


def enters_tapped(card, battlefield, opponents=3):
    oracle = card.oracle
    if "enters tapped unless you have two or more opponents" in oracle:
        return opponents < 2
    if "enters tapped unless you control a Forest or an Island" in oracle:
        for perm in battlefield:
            types = land_types(perm)
            if "G" in types or "U" in types:
                return False
        return True
    if "you may pay 2 life" in oracle and "enters tapped" in oracle:
        return False
    if re.search(r"\benters tapped\b", oracle) and "unless" not in oracle:
        return True
    return False


def mana_units_from_permanent(card, battlefield, commander_colors):
    """Mana this permanent adds once this turn. Signets are handled later."""
    if card.name == "Izzet Signet":
        return []
    if card.name in ("Sol Ring",):
        return [frozenset({"C"}), frozenset({"C"})]
    if card.name in ("Command Tower", "Arcane Signet"):
        return [frozenset(commander_colors)]
    if card.name == "Exotic Orchard":
        # Opponent-dependent. Count one commander color and flag the card.
        return [frozenset(commander_colors)]
    if card.name == "Thornspire Verge":
        colors = {"R"}
        if any(land_types(perm) & {"R", "G"} for perm in battlefield):
            colors.add("G")
        return [frozenset(colors)]
    if card.name in ("Cascade Bluffs", "Flooded Grove"):
        # Net +1 only when a matching color is already available. Caller adds it.
        return []
    types = land_types(card)
    if types and "Land" in card.type_line and "—" in card.type_line:
        return [frozenset(types)]
    if card.is_land and card.produced_mana and card.name in BASIC_TYPE:
        return [frozenset(card.produced_mana)]
    # Pain lands, filters' colorless mode, and other "{T}: Add {X} or {Y}".
    adds = re.findall(r"\{T\}: Add ([^.]+)\.", card.oracle)
    units = []
    for clause in adds:
        if "any color in your commander's color identity" in clause:
            return [frozenset(commander_colors)]
        if "any color that a land an opponent controls" in clause:
            return [frozenset(commander_colors)]
        symbols = re.findall(r"\{([^}]+)\}", clause)
        if not symbols:
            continue
        if "or" in clause and all(len(symbol) == 1 for symbol in symbols):
            colors = set(symbols)
            if "C" in colors and len(colors) > 1:
                colors.discard("C")
            units.append(frozenset(colors))
            continue
        for symbol in symbols:
            units.append(frozenset({symbol}))
    if units:
        # A land with both a colorless mode and a colored mode adds one mana.
        if card.is_land or card.is_artifact:
            merged = set()
            for unit in units:
                merged |= set(unit)
            if "C" in merged and len(merged) > 1:
                merged.discard("C")
            return [frozenset(merged)]
        return units
    if types:
        return [frozenset(types)]
    return []


def filter_bonus(battlefield, units):
    bonus = []
    have = set()
    for unit in units:
        have |= set(unit)
    if any(card.name == "Cascade Bluffs" for card in battlefield) and have & {"U", "R"}:
        bonus.append(frozenset({"U", "R"}))
    if any(card.name == "Flooded Grove" for card in battlefield) and have & {"G", "U"}:
        bonus.append(frozenset({"G", "U"}))
    return bonus


def activate_signets(battlefield, units, already):
    """Izzet Signet taps once: pay {1}, add {U}{R}, if any other mana exists."""
    if already or not any(card.name == "Izzet Signet" for card in battlefield) or not units:
        return units, already
    units = list(units)
    colorless = next((i for i, unit in enumerate(units) if unit == frozenset({"C"})), None)
    index = colorless if colorless is not None else 0
    units.pop(index)
    units.append(frozenset({"U"}))
    units.append(frozenset({"R"}))
    return units, True


def pool(battlefield, commander_colors, tapped_out_names):
    units = []
    for card in battlefield:
        if card.name in tapped_out_names:
            continue
        if card.name == "Treasure":
            units.append(frozenset(commander_colors))
            continue
        units.extend(mana_units_from_permanent(card, battlefield, commander_colors))
    units.extend(filter_bonus(battlefield, units))
    return units


def pay(units, generic, pips, phyrexian):
    units = list(units)
    for pip in pips:
        index = next((i for i, unit in enumerate(units) if unit & pip), None)
        if index is None:
            return None
        units.pop(index)
    for pip in phyrexian:
        index = next((i for i, unit in enumerate(units) if unit & pip), None)
        if index is None:
            continue
        units.pop(index)
    for _ in range(generic):
        colorless = next((i for i, unit in enumerate(units) if unit == frozenset({"C"})), None)
        index = colorless if colorless is not None else (0 if units else None)
        if index is None:
            return None
        units.pop(index)
    return units


def reduction_for(card, battlefield, lessons_in_gy):
    if card.is_creature:
        return 0
    amount = 0
    if card.is_instant or card.is_sorcery:
        amount += sum(1 for perm in battlefield if perm.name in REDUCERS)
    if lessons_in_gy >= 3 and any(perm.name == "Gran-Gran" for perm in battlefield):
        amount += 1
    return amount


def spell_cost(card, battlefield, lessons_in_gy, tax=0, flashback=None):
    if flashback == "lesson":
        generic, pips, phyrexian = 1, [], []
    elif flashback == "printed":
        generic, pips, phyrexian = card.generic, list(card.pips), list(card.phyrexian)
    else:
        generic, pips, phyrexian = card.generic, list(card.pips), list(card.phyrexian)
    generic = max(0, generic + tax - reduction_for(card, battlefield, lessons_in_gy))
    return generic, pips, phyrexian


@dataclass
class State:
    commander: Card
    commander_colors: tuple
    library: list
    hand: list
    battlefield: list
    graveyard: list
    exile: list
    commander_casts: int = 0
    spells_this_turn: int = 0
    commander_on_board: bool = False
    life: int = 40
    damage_to_one: int = 0
    max_spells_one_turn: int = 0
    lessons_cast: int = 0
    mulligans: int = 0
    kept_reason: str = ""
    opening_hand: list = field(default_factory=list)
    turns: list = field(default_factory=list)
    identity_turn: int | None = None
    commander_turn: int | None = None
    mode: str = "velocity"
    past_in_flames: bool = False
    suppress_commander: bool = False
    lesson_deck: bool = False
    cast_role_spell: bool = False
    notes: list = field(default_factory=list)

    @property
    def lessons_in_gy(self):
        return sum(1 for card in self.graveyard if card.is_lesson)


def colors_available(cards, commander_colors):
    colors = set()
    for card in cards:
        if not card.is_land and card.name not in ("Arcane Signet", "Sol Ring", "Izzet Signet", "Talisman of Curiosity"):
            continue
        for unit in mana_units_from_permanent(card, cards, commander_colors):
            colors |= set(unit) - {"C"}
        if card.name == "Izzet Signet":
            colors |= {"U", "R"}
    return colors


def hold_in_goldfish(card, battlefield):
    """Leave a spell in hand when the empty table gives it no legal or useful target."""
    if card.name in HELD_UNLESS_USEFUL or card.name in ("Grapeshot", "Brain Freeze", "Twinflame"):
        return True
    if "X" in (card.mana_cost or ""):
        return True
    text = card.oracle.lower()
    if "counter target" in text:
        return True
    if "enchant creature an opponent controls" in text or "enchant target creature an opponent" in text:
        return True
    if "enchant creature" in text and not any(perm.is_creature for perm in battlefield):
        return True
    if "destroy each creature" in text or "all creatures get -" in text:
        return True
    if "each creature" in text and "deals" in text and "damage" in text:
        return True
    if any(phrase in text for phrase in ("destroy target", "exile target", "return target")):
        return True
    return False


def is_counterspell(card):
    return "counter target" in card.oracle.lower()


def is_removal_spell(card):
    text = card.oracle.lower()
    if any(phrase in text for phrase in ("destroy target", "exile target")):
        return True
    return "destroy each creature" in text or ("each creature" in text and "damage" in text)


def is_protection_spell(card):
    text = card.oracle.lower()
    return any(phrase in text for phrase in ("hexproof", "shroud", "indestructible"))


def early_action(card):
    """A keep can count interaction even when the goldfish will not cast it."""
    if card.is_land:
        return False
    if card.cmc <= 3 and (
        card.is_instant or card.is_sorcery or card.is_artifact or card.is_creature or card.is_enchantment
    ):
        return True
    return False


def hand_keeps(hand, commander):
    lands = [card for card in hand if card.is_land]
    colors = colors_available(hand, commander.color_identity)
    actions = []
    for card in hand:
        if not early_action(card):
            continue
        needed = set()
        for pip in card.pips:
            needed |= set(pip)
        for pip in card.phyrexian:
            # Life can pay a phyrexian pip, so it does not strand the spell.
            needed = set()
            break
        if needed and not needed & ({"C"} | colors) and not any(color in colors for color in needed):
            # Hybrid and mono both need at least one matching color.
            if not any(set(pip) & colors for pip in card.pips):
                continue
        actions.append(card)
    expensive = [card for card in hand if not card.is_land and card.cmc >= 7]
    reasons = []
    fails = []
    if len(lands) == 0:
        fails.append("no land")
    if len(lands) >= 6:
        fails.append(f"{len(lands)} lands and not enough action")
    if len(lands) >= 5 and len(expensive) >= 1 and len(actions) == 0:
        fails.append("five or more lands whose other cards do not cast early")
    if len(lands) <= 1 and not any(card.name == "Sol Ring" for card in hand):
        fails.append("fewer than two lands and no Sol Ring")
    if not actions and not any(card.name == "Sol Ring" and lands for card in hand):
        fails.append("no spell that advances the plan before the commander")
    only_commander = (
        actions == []
        and any(not card.is_land for card in hand)
        and all(card.is_land or card.cmc >= commander.cmc for card in hand)
    )
    if only_commander:
        fails.append("the hand only functions once the commander arrives")
    if fails:
        return False, "Mulligan: " + "; ".join(fails)
    if len(lands) == 2 and any(card.cmc <= 1 and (card.is_instant or card.is_sorcery) for card in actions):
        reasons.append("two lands with cheap selection and a path to the next land")
    elif any(card.name == "Sol Ring" for card in hand):
        reasons.append("Sol Ring was in the seven, with a land that casts it")
    else:
        reasons.append(f"{len(lands)} lands and an early play ({actions[0].name})")
    color_note = "colors " + "".join(sorted(colors)) if colors else "no colored mana"
    reasons.append(color_note)
    return True, "Keep: " + "; ".join(reasons)


def bottom_score(card, land_count):
    if card.is_land and land_count > 3:
        return (0, card.cmc, card.name)
    if card.is_land:
        return (4, card.cmc, card.name)
    if card.name in WIN_PIECES or early_action(card):
        return (3, -card.cmc, card.name)
    if hold_in_goldfish(card, []):
        return (1, -card.cmc, card.name)
    return (2, -card.cmc, card.name)


def mulligan_to_keep(library, commander, rng):
    """London mulligan, at most twice. The commander is not in the library."""
    hand = []
    reason = "Kept"
    for attempt in range(3):
        rng.shuffle(library)
        hand = [library.pop() for _ in range(7)]
        keep, reason = hand_keeps(hand, commander)
        bottoms = attempt
        if keep or attempt == 2:
            if bottoms:
                land_count = sum(1 for card in hand if card.is_land)
                ordered = sorted(hand, key=lambda card: bottom_score(card, land_count))
                put_back = ordered[:bottoms]
                put_ids = {id(card) for card in put_back}
                hand = [card for card in hand if id(card) not in put_ids]
                library = put_back + library
                _keep, reason = hand_keeps(hand, commander)
                reason = f"Mulligan to {7 - bottoms}. " + reason
            return hand, library, bottoms, reason
        library.extend(hand)
    return hand, library, 2, reason


def choose_land(hand, battlefield, commander_colors):
    lands = [card for card in hand if card.is_land]
    if not lands:
        return None
    have = colors_available(battlefield, commander_colors)

    def score(card):
        tapped = enters_tapped(card, battlefield)
        produced = set()
        for unit in mana_units_from_permanent(card, battlefield + [card], commander_colors):
            produced |= set(unit) - {"C"}
        new_colors = produced - have
        basic = 1 if card.name in BASIC_TYPE else 0
        return (tapped, -len(new_colors), -basic, card.name)

    return min(lands, key=score)


def is_ramp_spell(card):
    return (
        (card.is_instant or card.is_sorcery)
        and "Search your library for" in card.oracle
        and "land" in card.oracle.lower()
    )


def is_ritual(card):
    return card.name in {
        "Desperate Ritual",
        "Pyretic Ritual",
        "Seething Song",
        "Rite of Flame",
        "Manamorphose",
    }


def is_cantrip(card):
    if card.name in HELD_UNLESS_USEFUL:
        return False
    text = card.oracle.lower()
    return card.cmc <= 3 and (
        "draw a card" in text
        or "draw two" in text
        or "draw three" in text
        or "look at the top" in text
    )


def choose_discard(hand, count, want_lesson_in_yard):
    discarded = []
    pool_cards = list(hand)
    for _ in range(count):
        if not pool_cards:
            break
        lands = [card for card in pool_cards if card.is_land]
        lessons = [card for card in pool_cards if card.is_lesson and card.name in HELD_UNLESS_USEFUL]

        def rank(card):
            if card.is_land and len(lands) > 2:
                return (0, -card.cmc, card.name)
            if want_lesson_in_yard and card in lessons:
                return (1, card.cmc, card.name)
            if card.name in WIN_PIECES or card.name in ("Sol Ring", "Arcane Signet"):
                return (5, card.cmc, card.name)
            return (3, -card.cmc, card.name)

        pick = min(pool_cards, key=rank)
        pool_cards.remove(pick)
        discarded.append(pick)
    return discarded


def take_cards(library, count):
    drawn = []
    for _ in range(count):
        if not library:
            break
        drawn.append(library.pop())
    return drawn


def search_basic(state, allowed_types, tapped):
    """Pull a land of one of these basic types. Prefer a missing commander color."""
    have = colors_available(state.battlefield, state.commander_colors)
    missing = [color for color in state.commander_colors if color not in have]

    def ok(card):
        types = land_types(card)
        return bool(types & set(allowed_types.values())) if False else bool(types & {BASIC_TYPE[name] for name in allowed_types})

    wanted_colors = {BASIC_TYPE[name] for name in allowed_types}
    candidates = [card for card in state.library if land_types(card) & wanted_colors]
    if not candidates:
        return None

    def rank(card):
        types = land_types(card)
        fixes = bool(types & set(missing))
        basic = card.name in BASIC_TYPE
        # Shocks fix two colors and enter untapped off Nature's Lore.
        return (not fixes, basic and not fixes, card.name)

    pick = min(candidates, key=rank)
    state.library.remove(pick)
    state.battlefield.append(pick)
    return pick, tapped


def resolve_spell(state, card, units, turn, from_yard=False):
    """Move the spell to its zone and apply a small set of goldfish effects."""
    notes = []
    if card.is_instant or card.is_sorcery:
        if not from_yard:
            state.graveyard.append(card)
        if card.is_lesson:
            state.lessons_cast += 1
        if any(perm.name == "Archmage Emeritus" for perm in state.battlefield):
            draws = 2 if any(perm.name == "Veyran, Voice of Duality" for perm in state.battlefield) else 1
            state.hand.extend(take_cards(state.library, draws))
        if any(perm.name == "Guttersnipe" for perm in state.battlefield):
            ping = 4 if any(perm.name == "Veyran, Voice of Duality" for perm in state.battlefield) else 2
            state.damage_to_one += ping
        if any(perm.name == "Coruscation Mage" for perm in state.battlefield) and not card.is_creature:
            ping = 2 if any(perm.name == "Veyran, Voice of Duality" for perm in state.battlefield) else 1
            state.damage_to_one += ping
        if any(perm.name == "Storm-Kiln Artist" for perm in state.battlefield):
            treasures = 2 if any(perm.name == "Veyran, Voice of Duality" for perm in state.battlefield) else 1
            units.extend(frozenset(state.commander_colors) for _ in range(treasures))
        if from_yard and any(perm.name == "Secrets of the Dead" for perm in state.battlefield):
            state.hand.extend(take_cards(state.library, 1))
        if any(perm.name == "Chakra Meditation" for perm in state.battlefield):
            state.hand.extend(take_cards(state.library, 1))
            if state.lessons_in_gy < 3:
                discarded = choose_discard(state.hand, 1, True)
                for item in discarded:
                    state.hand.remove(item)
                    state.graveyard.append(item)
        if any(perm.name == "Aetherflux Reservoir" for perm in state.battlefield):
            state.life += state.spells_this_turn
    elif card.name != state.commander.name:
        state.battlefield.append(card)

    oracle = card.oracle
    if card.name == "Shared Roots":
        found = search_basic(state, ("Forest", "Island", "Mountain"), tapped=True)
        if found:
            notes.append(f"finds {found[0].name} tapped")
    elif card.name == "Farseek":
        found = search_basic(state, ("Island", "Mountain"), tapped=True)
        if found:
            notes.append(f"finds {found[0].name} tapped")
    elif card.name in ("Nature's Lore", "Three Visits"):
        found = search_basic(state, ("Forest",), tapped=False)
        if found:
            land, _tapped = found
            units.extend(mana_units_from_permanent(land, state.battlefield, state.commander_colors))
            notes.append(f"finds {land.name} untapped")
    elif card.name == "Solstice Revelations":
        while state.library:
            top = state.library.pop()
            if top.is_land:
                state.exile.append(top)
                continue
            state.hand.append(top)
            notes.append(f"impulses {top.name}")
            break
    elif card.name in ("Opt", "Consider", "Ponder", "Preordain", "Gitaxian Probe"):
        state.hand.extend(take_cards(state.library, 1))
    elif card.name == "Sleight of Hand":
        peeked = take_cards(state.library, 2)
        if peeked:
            keep = choose_keep_top(peeked, state)
            peeked.remove(keep)
            state.hand.append(keep)
            state.library.extend(peeked)
    elif card.name == "Accumulate Wisdom":
        peeked = take_cards(state.library, 3)
        if state.lessons_in_gy >= 3:
            state.hand.extend(peeked)
        elif peeked:
            keep = choose_keep_top(peeked, state)
            peeked.remove(keep)
            state.hand.append(keep)
            state.library = peeked + state.library
    elif card.name == "Expressive Iteration":
        peeked = take_cards(state.library, 3)
        if peeked:
            keep = choose_keep_top(peeked, state)
            peeked.remove(keep)
            state.hand.append(keep)
            if peeked:
                state.exile.append(peeked.pop())
            state.library = peeked + state.library
    elif card.name == "Brainstorm":
        drawn = take_cards(state.library, 3)
        state.hand.extend(drawn)
        put = choose_discard(state.hand, 2, state.lessons_in_gy < 3)
        for item in put:
            state.hand.remove(item)
        state.library.extend(put)
    elif card.name in ("Faithless Looting", "Frantic Search", "Abandon Attachments"):
        state.hand.extend(take_cards(state.library, 2))
        put = choose_discard(state.hand, 2 if card.name != "Abandon Attachments" else 1, True)
        for item in put:
            if item in state.hand:
                state.hand.remove(item)
                state.graveyard.append(item)
        if card.name == "Frantic Search":
            lands = [perm for perm in state.battlefield if perm.is_land][:3]
            for land in lands:
                units.extend(mana_units_from_permanent(land, state.battlefield, state.commander_colors))
    elif card.name == "Energybending":
        state.hand.extend(take_cards(state.library, 1))
    elif card.name == "Manamorphose":
        units.append(frozenset(state.commander_colors))
        units.append(frozenset(state.commander_colors))
        state.hand.extend(take_cards(state.library, 1))
    elif card.name == "Desperate Ritual" or card.name == "Pyretic Ritual":
        units.extend(frozenset({"R"}) for _ in range(3))
    elif card.name == "Rite of Flame":
        units.extend(frozenset({"R"}) for _ in range(2))
    elif card.name == "Seething Song":
        units.extend(frozenset({"R"}) for _ in range(5))
    elif "search your library for" in card.oracle.lower() and not is_ramp_spell(card):
        pick = tutor_pick(state, card, turn)
        if pick is not None:
            state.library.remove(pick)
            if "on top" in card.oracle.lower():
                state.library.append(pick)
                notes.append(f"tops {pick.name}")
            else:
                state.hand.append(pick)
                notes.append(f"finds {pick.name}")
    elif card.name == "Mystical Tutor":
        instants = [item for item in state.library if item.is_instant or item.is_sorcery]
        if instants:
            pick = min(instants, key=lambda item: (item.name not in WIN_PIECES, item.cmc, item.name))
            state.library.remove(pick)
            state.library.append(pick)
            notes.append(f"tops {pick.name}")
    elif card.name == "Gamble":
        pick = tutor_target(state)
        if pick is not None:
            state.library.remove(pick)
            state.hand.append(pick)
            random_discard = state.hand[random.Random(turn * 17 + len(state.library)).randrange(len(state.hand))]
            state.hand.remove(random_discard)
            state.graveyard.append(random_discard)
            notes.append(f"tutors {pick.name}, discards {random_discard.name}")
    elif card.name == "Mizzix's Mastery":
        targets = [item for item in state.graveyard if item.is_instant or item.is_sorcery and item is not card]
        if targets:
            target = min(targets, key=lambda item: (not is_cantrip(item) and not is_ritual(item), item.cmc))
            state.graveyard.remove(target)
            state.exile.append(target)
            notes.append(f"copies {target.name}")
            # Resolve the copy without casting Mastery again.
            resolve_spell(state, target.fresh(), units, turn, from_yard=False)
        if card in state.graveyard:
            state.graveyard.remove(card)
        state.exile.append(card)
    elif card.name == "Past in Flames":
        state.past_in_flames = True
    elif card.name == "Chakra Meditation":
        targets = [item for item in state.graveyard if (item.is_instant or item.is_sorcery) and item is not card]
        if targets:
            target = min(targets, key=lambda item: (item.cmc, item.name))
            state.graveyard.remove(target)
            state.hand.append(target)
            notes.append(f"returns {target.name}")
    return notes


def choose_keep_top(peeked, state):
    land_count = sum(1 for card in state.hand if card.is_land)
    def rank(card):
        if card.is_land and land_count < 3:
            return (0, card.cmc, card.name)
        if early_action(card) or is_cantrip(card) or is_ramp_spell(card):
            return (1, card.cmc, card.name)
        return (2, card.cmc, card.name)
    return min(peeked, key=rank)


def tutor_pick(state, card, turn):
    """What a goldfish searches for. A tutor is allowed to find a card. It is not allowed to find one that was not in the library."""
    text = card.oracle.lower()
    pool = list(state.library)
    if "artifact or enchantment" in text:
        pool = [item for item in pool if item.is_artifact or item.is_enchantment]
    elif "instant or sorcery" in text or "instant or sorcery card" in text:
        pool = [item for item in pool if item.is_instant or item.is_sorcery]
    if not pool:
        return None
    ready = {item.name for item in state.hand + state.battlefield}
    for left, right in COMBO_PAIRS:
        if left in ready and any(item.name == right for item in pool):
            return next(item for item in pool if item.name == right)
        if right in ready and any(item.name == left for item in pool):
            return next(item for item in pool if item.name == left)
    if turn <= 3:
        basic = tutor_target(state)
        if basic is not None and basic in pool:
            return basic
    def rank(item):
        win = item.name in WIN_PIECES
        role = (not item.is_creature) and 3 <= item.cmc <= 5
        return (not win, not role, item.cmc, item.name)
    return min(pool, key=rank)


def tutor_target(state):
    have = colors_available(state.hand + state.battlefield, state.commander_colors)
    missing = [color for color in state.commander_colors if color not in have]
    if missing:
        basics = [card for card in state.library if card.name in BASIC_TYPE and BASIC_TYPE[card.name] in missing]
        if basics:
            return basics[0]
    cantrips = [card for card in state.library if is_cantrip(card) or is_ramp_spell(card)]
    if cantrips:
        return min(cantrips, key=lambda card: (card.cmc, card.name))
    return None


def flashback_kind(state, card):
    if not (card.is_instant or card.is_sorcery):
        return None
    if state.commander_on_board and card.is_lesson:
        return "lesson"
    if state.commander_on_board or state.past_in_flames:
        return "printed"
    if any(perm.name == "Underworld Breach" for perm in state.battlefield):
        others = [item for item in state.graveyard if item is not card]
        if len(others) >= 3:
            return "printed"
    return None


def candidate_priority(card, from_yard, turn, commander_name, commander_castable):
    if is_ramp_spell(card):
        return (0, card.cmc, card.name)
    if card.is_artifact and "Add" in card.oracle and card.cmc <= 2:
        return (1, card.cmc, card.name)
    if is_ritual(card):
        # A ritual that only exists to pay for the commander goes before cantrips.
        return (2 if not commander_castable else 5, card.cmc, card.name)
    if card.name == commander_name:
        return (3, turn, card.name)
    if is_cantrip(card) or (card.is_lesson and card.cmc <= 2 and card.name not in HELD_UNLESS_USEFUL):
        return (4, card.cmc, from_yard, card.name)
    if card.name in REDUCERS or card.name == "Gran-Gran":
        return (4, card.cmc, card.name)
    if card.name in ("Guttersnipe", "Coruscation Mage", "Archmage Emeritus", "Storm-Kiln Artist", "Veyran, Voice of Duality"):
        return (6, card.cmc, card.name)
    if card.name in ("Chakra Meditation", "Secrets of the Dead", "Underworld Breach", "Past in Flames", "Mizzix's Mastery"):
        return (6, card.cmc, card.name)
    return (8, card.cmc, card.name)


def play_turn(state, turn):
    state.past_in_flames = False
    state.spells_this_turn = 0
    state.suppress_commander = False
    state.cast_role_spell = False
    if turn > 1:
        state.hand.extend(take_cards(state.library, 1))
    # Treasures crack for mana and do not survive the turn.
    state.battlefield = [card for card in state.battlefield if card.name != "Treasure"]
    units = pool(state.battlefield, state.commander_colors, set())
    signet_used = False
    units, signet_used = activate_signets(state.battlefield, units, signet_used)
    lessons_before = state.lessons_cast
    land = choose_land(state.hand, state.battlefield, state.commander_colors)
    missed = land is None
    land_name = None
    if land is not None:
        state.hand.remove(land)
        tapped = enters_tapped(land, state.battlefield)
        state.battlefield.append(land)
        land_name = land.name + (" (tapped)" if tapped else "")
        if not tapped:
            units.extend(mana_units_from_permanent(land, state.battlefield, state.commander_colors))
            units, signet_used = activate_signets(state.battlefield, units, signet_used)
    cast_names = []
    safety = 0
    while safety < SPELL_CAP:
        safety += 1
        options = []
        commander_ready = False
        if not state.commander_on_board and not state.suppress_commander:
            tax = 2 * state.commander_casts
            generic, pips, phyrexian = spell_cost(
                state.commander, state.battlefield, state.lessons_in_gy, tax=tax
            )
            commander_ready = pay(units, generic, pips, phyrexian) is not None
        for card in list(state.hand):
            if card.is_land or hold_in_goldfish(card, state.battlefield):
                continue
            generic, pips, phyrexian = spell_cost(card, state.battlefield, state.lessons_in_gy)
            paid = pay(units, generic, pips, phyrexian)
            if paid is None:
                continue
            if is_ritual(card):
                bonus = ritual_units(card)
                ritual_paid = pay(units, generic, pips, phyrexian)
                if not ritual_is_useful(state, units, ritual_paid, bonus):
                    continue
            options.append(
                (candidate_priority(card, False, turn, state.commander.name, commander_ready), card, paid, False, None)
            )
        if commander_ready:
            tax = 2 * state.commander_casts
            generic, pips, phyrexian = spell_cost(
                state.commander, state.battlefield, state.lessons_in_gy, tax=tax
            )
            paid = pay(units, generic, pips, phyrexian)
            options.append(
                (
                    candidate_priority(state.commander, False, turn, state.commander.name, True),
                    state.commander,
                    paid,
                    False,
                    None,
                )
            )
        if state.commander_on_board or state.past_in_flames or any(
            perm.name == "Underworld Breach" for perm in state.battlefield
        ):
            for card in list(state.graveyard):
                kind = flashback_kind(state, card)
                if kind is None or hold_in_goldfish(card, state.battlefield):
                    continue
                generic, pips, phyrexian = spell_cost(
                    card, state.battlefield, state.lessons_in_gy, flashback=kind
                )
                paid = pay(units, generic, pips, phyrexian)
                if paid is None:
                    continue
                options.append(
                    (candidate_priority(card, True, turn, state.commander.name, commander_ready), card, paid, True, kind)
                )
        if not options:
            break
        _priority, card, paid, from_yard, _kind = min(options, key=lambda item: item[0])
        units = paid
        if from_yard:
            state.graveyard.remove(card)
            if any(perm.name == "Underworld Breach" for perm in state.battlefield) and not (
                state.commander_on_board or state.past_in_flames
            ):
                extras = [item for item in state.graveyard if item is not card][:3]
                for extra in extras:
                    state.graveyard.remove(extra)
                    state.exile.append(extra)
        elif card in state.hand:
            state.hand.remove(card)
        if card.name == state.commander.name:
            state.commander_casts += 1
            state.spells_this_turn += 1
            state.commander_turn = state.commander_turn or turn
            if state.mode == "commander_removed" and state.commander_casts == 1:
                state.commander_on_board = False
                state.suppress_commander = True
                cast_names.append(card.name + " (removed, tax now +" + str(2 * state.commander_casts) + ")")
                state.notes.append(
                    f"Turn {turn}: commander cast and returned to the command zone before the next turn."
                )
                continue
            state.commander_on_board = True
            state.battlefield.append(card)
            cast_names.append(card.name)
            continue
        state.spells_this_turn += 1
        if card.is_lesson or (
            not card.is_creature and not card.is_land and card.cmc >= 3
        ):
            state.cast_role_spell = True
        label = card.name + (" (flashback)" if from_yard else "")
        cast_names.append(label)
        notes = resolve_spell(state, card, units, turn, from_yard=from_yard)
        if from_yard and card.name != "Mizzix's Mastery":
            state.exile.append(card)
        cast_names[-1] += (("; " + ", ".join(notes)) if notes else "")
        if card.is_artifact and "Add" in card.oracle and card in state.battlefield:
            units.extend(mana_units_from_permanent(card, state.battlefield, state.commander_colors))
            units, signet_used = activate_signets(state.battlefield, units, signet_used)

    spells = len(cast_names)
    state.max_spells_one_turn = max(state.max_spells_one_turn, spells)
    if state.identity_turn is None:
        if state.lesson_deck and (spells >= 2 or state.lessons_cast > lessons_before):
            state.identity_turn = turn
        elif not state.lesson_deck and state.cast_role_spell:
            state.identity_turn = turn
    held_instants = [
        card for card in state.hand
        if card.is_instant and hold_in_goldfish(card, state.battlefield)
    ]
    unused = len(units)
    held_for_interaction = False
    if held_instants and unused:
        needs_creature = {"Octopus Form", "Twinflame", "Combustion Technique", "Firebending Lesson"}
        have_creature = any(card.is_creature for card in state.battlefield)
        for card in held_instants:
            if card.name in needs_creature and not have_creature:
                continue
            generic, pips, phyrexian = spell_cost(card, state.battlefield, state.lessons_in_gy)
            if pay(units, generic, pips, phyrexian) is not None:
                held_for_interaction = True
                unused = 0
                break
    log = {
        "turn": turn,
        "missed_land": missed,
        "land": land_name,
        "spells": cast_names,
        "unused": unused,
        "held_interaction": held_for_interaction,
        "hand": len(state.hand),
        "lessons_in_gy": state.lessons_in_gy,
    }
    state.turns.append(log)
    return log


def ritual_units(card):
    count = {"Desperate Ritual": 3, "Pyretic Ritual": 3, "Rite of Flame": 2, "Seething Song": 5, "Manamorphose": 2}[
        card.name
    ]
    color = state_color(card)
    return [frozenset({color}) for _ in range(count)]


def state_color(card):
    if card.name == "Manamorphose":
        return "R"
    return "R"


def ritual_is_useful(state, units, after_paying, bonus):
    """True when the mana left after paying the ritual is what makes the commander castable."""
    if state.commander_on_board or after_paying is None:
        return False
    tax = 2 * state.commander_casts
    generic, pips, phyrexian = spell_cost(
        state.commander, state.battlefield, state.lessons_in_gy, tax=tax
    )
    if pay(units, generic, pips, phyrexian) is not None:
        return False
    return pay(list(after_paying) + list(bonus), generic, pips, phyrexian) is not None


def fresh_library(template_cards):
    return [card.fresh() for card in template_cards]


def run_game(template, commander, seed, mode, lesson_deck=False):
    rng = random.Random(seed)
    library = fresh_library(template)
    hand, library, mulligans, reason = mulligan_to_keep(library, commander, rng)
    state = State(
        commander=commander,
        commander_colors=tuple(commander.color_identity),
        library=library,
        hand=hand,
        battlefield=[],
        graveyard=[],
        exile=[],
        mulligans=mulligans,
        kept_reason=reason,
        opening_hand=list(hand),
        mode=mode,
        lesson_deck=lesson_deck,
    )
    last_turn = 7 if mode == "close" else 6 if mode == "commander_removed" else 5
    for turn in range(1, last_turn + 1):
        play_turn(state, turn)
        if mode == "wipe" and turn == 5:
            destroy_creatures(state)
    if mode == "wipe":
        play_turn(state, 6)
    if mode == "commander_removed" and state.commander_turn == last_turn:
        play_turn(state, last_turn + 1)
    return state


def destroy_creatures(state):
    """CR 701.8a. The commander may move to the command zone (CR 903.9a)."""
    survivors = []
    destroyed = []
    for card in state.battlefield:
        if card.is_creature or card.name == state.commander.name:
            destroyed.append(card)
        else:
            survivors.append(card)
    state.battlefield = survivors
    state.commander_on_board = False
    for card in destroyed:
        if card.name == state.commander.name:
            state.notes.append(
                "Wipe: commander destroyed and moved to the command zone. "
                f"Next command-zone cast costs +{2 * state.commander_casts} (CR 903.8)."
            )
            continue
        state.graveyard.append(card)
    if destroyed:
        names = ", ".join(card.name for card in destroyed)
        state.notes.append(f"Wipe destroyed: {names}.")


def names(cards):
    return ", ".join(card.name for card in cards) if cards else "(none)"


def turn_lines(state):
    lines = []
    for log in state.turns:
        spells = " · ".join(log["spells"]) if log["spells"] else "(none)"
        land = log["land"] or "missed land drop"
        unused = "held for an instant" if log["held_interaction"] else str(log["unused"])
        extra = f" Lessons in graveyard: {log['lessons_in_gy']}." if state.lesson_deck else ""
        lines.append(
            f"- Turn {log['turn']}: {land}. Spells: {spells}. Unused mana: {unused}. "
            f"Hand: {log['hand']}.{extra}"
        )
    return lines


def interaction_flags(state):
    available = state.hand + state.battlefield
    counters = sorted(card.name for card in available if is_counterspell(card))
    removal = sorted({card.name for card in available if is_removal_spell(card)})
    protection = sorted({card.name for card in available if is_protection_spell(card)} | set(counters))
    return {
        "stop_wipe": counters,
        "stop_combo": counters,
        "remove_threat": removal,
        "protect": protection,
    }


def close_verdict(state):
    ready = {card.name for card in state.hand + state.battlefield}
    drawn = ready | {card.name for card in state.graveyard}
    lines = []
    wins = False
    for left, right in COMBO_PAIRS:
        if left not in drawn and right not in drawn:
            continue
        if left in ready and right in ready:
            lines.append(f"{left} and {right} are both on the battlefield or in hand.")
            wins = True
        else:
            present = ", ".join(name for name in (left, right) if name in drawn)
            if present and present not in lines and not any(present in line for line in lines):
                lines.append(f"Combo is incomplete on this board. Present: {present}.")
    if "Aetherflux Reservoir" in ready:
        lines.append(f"Aetherflux Reservoir is on the battlefield. Life is {state.life}, short of 50.")
        if state.life >= 50:
            wins = True
    storm = [card.name for card in state.hand if card.name in ("Grapeshot", "Brain Freeze")]
    if storm:
        lines.append(
            f"{', '.join(storm)} is in hand. The busiest turn cast {state.max_spells_one_turn} spells, "
            "which is not a storm kill."
        )
    x_spells = [card.name for card in state.hand if "X" in (card.mana_cost or "") and card.name in WIN_PIECES]
    if x_spells:
        lines.append(
            f"{', '.join(x_spells)} is in hand. It is an X spell, and this board did not show a lethal X."
        )
    if state.damage_to_one:
        lines.append(
            f"Pingers dealt about {state.damage_to_one} damage to one opponent. "
            "That is a clock, not a turn-7 kill, until it reaches 40."
        )
        if state.damage_to_one >= 40:
            wins = True
    backups = [
        name
        for name in ("Past in Flames", "Underworld Breach", "Mizzix's Mastery")
        if name in ready
    ]
    if backups:
        lines.append("Recursion on the board or in hand: " + ", ".join(backups) + ".")
    if not lines:
        lines.append("No finisher was drawn. The plan is waiting on a card still in the library.")
    return wins, lines


def repeated(count, runs, label):
    return count >= 4 if runs >= 5 else count >= max(2, runs // 2 + 1)


def opening_sample(template, commander, seed, hands):
    rows = []
    for index in range(hands):
        rng = random.Random(seed + 1000 + index)
        library = fresh_library(template)
        rng.shuffle(library)
        hand = [library.pop() for _ in range(7)]
        keep, reason = hand_keeps(hand, commander)
        sol = any(card.name == "Sol Ring" for card in hand)
        rows.append(
            {
                "hand": hand,
                "keep": keep,
                "reason": reason,
                "sol_ring": sol,
                "lands": sum(1 for card in hand if card.is_land),
            }
        )
    return rows


def fmt_hand(cards):
    return ", ".join(
        f"{card.name} ({'land' if card.is_land else 'cmc ' + str(card.cmc)})" for card in cards
    )


def build_report(title, deck_path, commander, template, seed, runs, opening_hands):
    lesson_deck = sum(1 for card in template if card.is_lesson) >= 8
    openings = opening_sample(template, commander, seed, opening_hands)
    velocity = [run_game(template, commander, seed + i, "velocity", lesson_deck) for i in range(runs)]
    removed = [run_game(template, commander, seed + i, "commander_removed", lesson_deck) for i in range(runs)]
    wipes = [run_game(template, commander, seed + i, "wipe", lesson_deck) for i in range(runs)]
    closes = [run_game(template, commander, seed + 50 + i, "close", lesson_deck) for i in range(runs)]

    cmc_notes = []
    if commander.table_cmc is not None and commander.table_cmc != commander.cmc:
        cmc_notes.append(
            f"The deck table lists {commander.name} at CMC {commander.table_cmc}. "
            f"Scryfall mana cost is {commander.mana_cost or '(none)'} (CMC {commander.cmc}). "
            "This run casts the Scryfall cost."
        )
    for card in template:
        if card.table_cmc is not None and card.table_cmc != card.cmc and card.name != commander.name:
            cmc_notes.append(
                f"{card.name}: table CMC {card.table_cmc}, Scryfall CMC {card.cmc} ({card.mana_cost})."
            )

    red_flags = []
    findings = []

    # Test 1 aggregates
    keeps = sum(1 for row in openings if row["keep"])
    color_fails = sum(1 for row in openings if "no colored" in row["reason"] or "only functions once" in row["reason"])
    no_action = sum(1 for row in openings if "no spell that advances" in row["reason"])
    few_lands = sum(1 for row in openings if "fewer than two lands" in row["reason"])
    if keeps <= opening_hands // 2:
        red_flags.append(
            f"Opening hands: only {keeps} of {opening_hands} sevens were keeps. The deck does not reliably start."
        )
    if no_action >= 4:
        red_flags.append("Opening hands repeatedly have no action before the commander.")
    if few_lands >= 4:
        red_flags.append("Opening hands repeatedly miss early lands.")

    # Test 2
    slow = 0
    missed_early = 0
    dead_turns = 0
    setup_only = 0
    for state in velocity:
        identity = state.identity_turn
        if identity is None or identity > 4:
            slow += 1
        early_misses = sum(1 for log in state.turns if log["turn"] <= 3 and log["missed_land"])
        if early_misses:
            missed_early += 1
        if sum(1 for log in state.turns if not log["spells"]) >= 3:
            dead_turns += 1
        if state.identity_turn is None:
            setup_only += 1
    if repeated(slow, runs, "slow"):
        red_flags.append(
            f"First five turns: {slow} of {runs} runs had not reached the deck's role by turn 4."
        )
        if lesson_deck:
            findings.append(
                f"{slow} of {runs} runs had not cast a Lesson or two spells by turn 4. "
                "The deck is still setting the table when it should already be the named plan. "
                "Look at the early curve before adding another payoff."
            )
        else:
            findings.append(
                f"{slow} of {runs} runs had not cast a noncreature spell of mana value 3 or more by turn 4. "
                "The early turns are lands, rocks, and small creatures, and the commander often arrives before the spell that makes her drain. "
                "Look at the density of those mana-value-3 spells before adding another engine piece."
            )
    if repeated(missed_early, runs, "lands"):
        red_flags.append(f"First five turns: {missed_early} of {runs} runs missed a land drop in turns 1–3.")
    if repeated(dead_turns, runs, "dead"):
        red_flags.append(f"First five turns: {dead_turns} of {runs} runs spent three or more turns casting nothing.")

    # Test 3. A run where the commander is never cast did not take the removal.
    stalled = 0
    never_cast = 0
    for state in removed:
        if state.commander_turn is None:
            never_cast += 1
            continue
        later = False
        for log in state.turns:
            others = [
                name for name in log["spells"]
                if "removed" not in name and not name.startswith(state.commander.name)
            ]
            if log["turn"] > state.commander_turn and others:
                later = True
        if not later:
            stalled += 1
    if repeated(never_cast, runs, "commander"):
        red_flags.append(
            f"Commander removal: the commander was not cast by turn 5 in {never_cast} of {runs} runs, "
            "so the tax was never paid. The six-mana cast is the thing those games were waiting on."
        )
    if repeated(stalled, runs, "commander"):
        red_flags.append(
            f"Commander removal: {stalled} of {runs} runs cast nothing on the turns after the commander left."
        )

    # Test 4
    no_recovery = 0
    for state in wipes:
        recovery = state.turns[-1] if state.turns else None
        if recovery is None or recovery["turn"] != 6 or not recovery["spells"]:
            no_recovery += 1
    if repeated(no_recovery, runs, "wipe"):
        red_flags.append(
            f"Board wipe: {no_recovery} of {runs} recovery turns cast nothing from the board the wipe left."
        )

    # Test 5
    named_wins = 0
    waiting = 0
    for state in closes:
        won, lines = close_verdict(state)
        if won:
            named_wins += 1
        if any("waiting on a card" in line or "incomplete" in line for line in lines):
            waiting += 1
    if named_wins == 0:
        red_flags.append(
            "Closing: none of the turn-7 boards had both halves of a combo together, "
            "a lethal damage total, or a finisher that already won."
        )
    if waiting == runs:
        red_flags.append(
            "Closing: every run was still waiting on a finisher or the other half of the combo."
        )

    # Test 6 from velocity end
    blind = 0
    for state in velocity:
        flags = interaction_flags(state)
        if not flags["stop_wipe"] and not flags["remove_threat"] and not flags["protect"]:
            blind += 1
    if repeated(blind, runs, "interaction"):
        red_flags.append(
            f"Interaction: {blind} of {runs} turn-5 boards had no counter, removal, or protection in hand or on board."
        )

    # Findings, capped at the spirit of three changes. Categories, not a shopping list.
    if repeated(missed_early, runs, "lands") or few_lands >= 4:
        findings.append(
            "Early land drops failed often enough to treat the mana base or the cheap land finders as the weak component. "
            "A missed land drop pushes every spell in hand back a turn. Change lands or a cheap finder before adding another payoff."
        )
    if color_fails >= 4:
        findings.append(
            "Keeps failed on color often enough that spells will sit in hand. Fix sources before adding payoffs. "
            "Exotic Orchard was counted as a commander color here and is still opponent-dependent in a real pod."
        )
    if repeated(never_cast, runs, "commander"):
        findings.append(
            f"{commander.name} costs {commander.mana_cost} (CMC {commander.cmc}) and did not come down by turn 5 "
            f"in {never_cast} of {runs} removal runs. Turns 1–3 have to be the 99. "
            "A hand that is only waiting on the commander is a mulligan even when the colors are right. "
            "Look at ramp and green sources before adding another payoff."
        )
    elif repeated(stalled, runs, "commander"):
        findings.append(
            "Removing the commander stalled the following turns. The tax is two generic mana per earlier command-zone cast, "
            "so the recast consumes the turn when the rest of the hand has no second job. Add another route into the engine "
            "that does not require the commander on the battlefield, and do not add another payoff that needs him."
        )
    if repeated(no_recovery, runs, "wipe"):
        findings.append(
            "The recovery turn after a creature wipe cast nothing. Trade one redundant payoff for a spell that can be cast "
            "from an empty creature board with the mana a turn-6 goldfish actually has. An eight-mana spell untapped into six mana is not recovery."
        )
    if named_wins == 0:
        findings.append(
            "The goldfish built resources and did not convert them. By turn 7 the two halves of a combo were not "
            "both in hand or on the battlefield, and damage had not reached a kill. "
            "Another setup card does not give the board a sentence of the form \"this board wins by doing X.\" "
            "Do not cut Mana Geyser, Windfall, or Fellwar Stone for failing this goldfish; they need opponents the sim does not have."
        )
    if not findings:
        findings.append(
            "No failure repeated on four of the five runs. Keep the list stable and compare a later run against these notes "
            "before changing cards."
        )
    findings = findings[:3]

    lines = []
    lines.append(f"# Solitaire Test Results — {title}")
    lines.append("")
    lines.append(f"Deck list: [{deck_path.name}]({deck_path.name})")
    lines.append("")
    lines.append(
        "Method: [Commander Solitaire Test](../../solidaite-test/Commander_Solitaire_Test_Analysis.md). "
        "The commander started in the command zone and was not in the shuffled 99. "
        "A Sol Ring appears in a hand only when the shuffle dealt it."
    )
    lines.append("")
    lines.append("## Setup")
    lines.append("")
    lines.append(f"- Commander: **{commander.name}** {commander.mana_cost} (CMC {commander.cmc}). Tax adds {{2}} per earlier cast from the command zone.")
    lines.append(f"- Library: 99 cards. Seed: `{seed}`. Velocity, removal, and wipe runs reuse that seed. Closing runs use `{seed + 50}`.")
    lines.append(f"- Opening sample: {opening_hands} sevens. Game runs: {runs}.")
    lines.append("- On the play: turn 1 does not draw.")
    lines.append("- Battlebond lands enter untapped (two or more opponents). Shock lands enter untapped (pay 2 life).")
    lines.append("- Exotic Orchard and Fellwar Stone add one commander color in this sim and are still opponent-dependent at a real table.")
    lines.append("- Mana Geyser, Windfall, X spells, and targeted interaction are not cast into an empty table. Mana held for an instant in hand is not unused mana.")
    lines.append("- Scry and surveil cantrips draw the top card. That understates Ponder, Preordain, and Brainstorm.")
    if lesson_deck:
        lines.append("- Identity turn for this list: the first turn that casts a Lesson or casts two or more spells.")
    else:
        lines.append("- Identity turn for this list: the first turn that casts a noncreature spell of mana value 3 or more. Two cheap cantrips do not count.")
    lines.append("- Destroy follows CR 701.8a. The commander moves to the command zone under CR 903.9a, and the next cast pays CR 903.8.")
    if cmc_notes:
        lines.append("")
        lines.append("Mana-cost notes:")
        for note in cmc_notes[:8]:
            lines.append(f"- {note}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Test | Result |")
    lines.append("| --- | --- |")
    lines.append(f"| 1. Opening hand | {keeps} of {opening_hands} sevens kept |")
    identity_hits = sum(1 for state in velocity if state.identity_turn and state.identity_turn <= 4)
    role = "a Lesson or a two-spell turn" if lesson_deck else "a mana-value-3-or-greater noncreature spell"
    lines.append(f"| 2. First five turns | {identity_hits} of {runs} reached {role} by turn 4 |")
    functioned = runs - stalled - never_cast
    removal_cell = f"{functioned} of {runs - never_cast} kept casting after the commander left" if never_cast < runs else "commander was not cast"
    if never_cast and never_cast < runs:
        removal_cell += f"; not cast in {never_cast}"
    elif never_cast == runs:
        removal_cell = f"not cast by turn 5 in {never_cast} of {runs}"
    lines.append(f"| 3. Commander removal | {removal_cell} |")
    recovered = runs - no_recovery
    lines.append(f"| 4. Board wipe | {recovered} of {runs} cast a spell on the recovery turn |")
    lines.append(f"| 5. Closing | {named_wins} of {runs} boards could name a lethal line |")
    answered = runs - blind
    lines.append(f"| 6. Interaction | {answered} of {runs} turn-5 states held a counter, a removal spell, or protection |")
    lines.append("")

    lines.append("## Test 1: The Opening Hand")
    lines.append("")
    lines.append("Each row is a shuffled seven. The keep rule is the one in the solitaire write-up: usable colors, a path to early land drops, and one action that does not wait on the commander. The next card was not looked at.")
    lines.append("")
    for index, row in enumerate(openings, start=1):
        lines.append(f"**Hand {index}.** {row['reason']}")
        lines.append("")
        lines.append(fmt_hand(row["hand"]))
        lines.append("")
        if row["sol_ring"]:
            lines.append("Sol Ring was in the seven that were dealt.")
            lines.append("")
    if keeps < opening_hands:
        lines.append(
            f"{opening_hands - keeps} sevens failed the keep. Those are mulligans, not hopeful keeps."
        )
        lines.append("")

    lines.append("## Test 2: The First Five Turns")
    lines.append("")
    lines.append("Five shuffles, played through turn 5 with no opponent. One slow run is a story. Four slow runs are a list problem.")
    lines.append("")
    for index, state in enumerate(velocity, start=1):
        lines.append(f"### Run {index}")
        lines.append("")
        lines.append(f"Opening ({7 - state.mulligans} cards): {fmt_hand(state.opening_hand)}")
        lines.append("")
        lines.append(state.kept_reason)
        lines.append("")
        lines.extend(turn_lines(state))
        identity = f"turn {state.identity_turn}" if state.identity_turn else "not reached"
        commander_turn = f"turn {state.commander_turn}" if state.commander_turn else "not cast"
        lines.append("")
        lines.append(f"Identity turn: {identity}. Commander cast: {commander_turn}.")
        lines.append("")

    lines.append("## Test 3: Commander Removal")
    lines.append("")
    lines.append(
        "Same seeds as Test 2, played through turn 6 so the turn after a turn-5 cast is visible. "
        "The first time the commander is cast, it returns to the command zone before the next turn "
        "and the commander tax applies to the recast. A later recast is allowed to stay."
    )
    lines.append("")
    for index, state in enumerate(removed, start=1):
        lines.append(f"### Run {index}")
        lines.append("")
        lines.append(state.kept_reason)
        lines.append("")
        lines.extend(turn_lines(state))
        for note in state.notes:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("## Test 4: Board Wipe Recovery")
    lines.append("")
    lines.append(
        "Same seeds as Test 2. At the end of turn 5 every creature is destroyed (CR 701.8a). "
        "The commander may move from the graveyard to the command zone (CR 903.9a). "
        "Turn 6 is the recovery turn, played from the permanents the wipe actually left. "
        "This is a destroy test. An exile wipe would not fill the graveyard."
    )
    lines.append("")
    for index, state in enumerate(wipes, start=1):
        lines.append(f"### Run {index}")
        lines.append("")
        saved = state.turns
        state.turns = [log for log in saved if log["turn"] <= 5]
        lines.extend(turn_lines(state))
        state.turns = saved
        for note in state.notes:
            lines.append(f"- {note}")
        recovery = next((log for log in saved if log["turn"] == 6), None)
        if recovery:
            state.turns = [recovery]
            lines.extend(turn_lines(state))
            state.turns = saved
        if recovery and recovery["spells"]:
            lines.append("- Recovery turn cast a spell from the post-wipe state.")
        else:
            lines.append("- Recovery turn cast nothing. The wipe ended the goldfish.")
        lines.append("")

    lines.append("## Test 5: Closing the Game")
    lines.append("")
    lines.append(
        "Five further shuffles, played through turn 7 with no removal and no wipe. "
        "The board is the one the list actually drew, not a hand assembled by searching for the combo."
    )
    lines.append("")
    for index, state in enumerate(closes, start=1):
        won, verdict = close_verdict(state)
        lines.append(f"### Run {index}")
        lines.append("")
        lines.append(state.kept_reason)
        lines.append("")
        lines.append(f"Commander cast: {'turn ' + str(state.commander_turn) if state.commander_turn else 'not cast'}. Busiest turn: {state.max_spells_one_turn} spells. Ping damage to one opponent: {state.damage_to_one}.")
        lines.append("")
        lines.append("This board wins by doing X:" if won else "This board does not yet win:")
        lines.append("")
        for verdict_line in verdict:
            lines.append(f"- {verdict_line}")
        lines.append("")

    lines.append("## Test 6: Interaction")
    lines.append("")
    lines.append(
        "Scored from the Test 2 boards at the end of turn 5. A card still in the library does not count. "
        "This is the boundary of goldfishing: the empty table cannot show how three opponents will sequence their answers."
    )
    lines.append("")
    lines.append("| Run | Stop a wipe or a combo | Remove a threat | Protect the engine |")
    lines.append("| --- | --- | --- | --- |")
    for index, state in enumerate(velocity, start=1):
        flags = interaction_flags(state)
        lines.append(
            "| {run} | {counters} | {removal} | {protect} |".format(
                run=index,
                counters=", ".join(flags["stop_wipe"]) or "—",
                removal=", ".join(flags["remove_threat"]) or "—",
                protect=", ".join(flags["protect"]) or "—",
            )
        )
    lines.append("")

    lines.append("## Red Flags")
    lines.append("")
    if red_flags:
        for flag in red_flags:
            lines.append(f"- {flag}")
    else:
        lines.append("- No red flag repeated across the sample. Single awkward hands stay in the run notes above.")
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    lines.append(
        "Change at most three cards, then rerun this same seed so the next report is a comparison. "
        "The comparison is not a win-rate forecast."
    )
    lines.append("")
    for index, finding in enumerate(findings, start=1):
        lines.append(f"{index}. {finding}")
        lines.append("")
    lines.append(
        "Cards the sim refuses to treat as failures: Mana Geyser (no opposing tapped lands), "
        "Windfall (no opposing hands), and Exotic Orchard (no opposing lands). "
        "They can still be wrong in a pod. This goldfish does not show that."
    )
    lines.append("")
    return "\n".join(lines)


def main(argv):
    parser = argparse.ArgumentParser(description="Run the Commander Solitaire Test on a deck markdown file.")
    parser.add_argument("deck", type=Path, help="Deck markdown with a ## Commander line and an ## Import list")
    parser.add_argument("--seed", type=int, default=20261001)
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--opening-hands", type=int, default=10)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)
    deck_path = args.deck if args.deck.is_absolute() else ROOT / args.deck
    oracle = load_oracle()
    title, commander, library = parse_deck(deck_path, oracle)
    report = build_report(title, deck_path, commander, library, args.seed, args.runs, args.opening_hands)
    output = args.output
    if output is None:
        output = deck_path.with_name(deck_path.stem + "-solitaire-test.md")
    elif not output.is_absolute():
        output = ROOT / output
    output.write_text(report, encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main(sys.argv[1:])
