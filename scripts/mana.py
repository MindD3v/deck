"""Card model and mana for the goldfish: costs, what a permanent taps for, paying.

Everything is read from Scryfall oracle text and tags, not from card names.
A "unit" is one mana: a frozenset of the colors it can be (C is colorless).
"""

import re
from dataclasses import dataclass, field

from deck_io import front_name

COLORS = "WUBRG"
WORDS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}
REACTIVE_TAGS = {"removal", "board-wipe", "counterspell", "protection", "fog", "combat-trick"}
BASIC_TYPES = {"Plains": "W", "Island": "U", "Swamp": "B", "Mountain": "R", "Forest": "G"}
OPPONENTS = 3


@dataclass(eq=False)
class CardInfo:
    name: str
    mv: int
    generic: int
    pips: list
    phyrexian: list
    has_x: bool
    type_line: str
    text: str
    colors: frozenset
    tags: list
    power: int = 0
    is_land: bool = False
    is_creature: bool = False
    is_instant: bool = False
    is_sorcery: bool = False
    is_aura: bool = False
    units: list = field(default_factory=list)  # mana when tapped
    min_lands: int = 0  # Temple of the False God: makes mana only with this many lands
    enters_tapped: str = "no"  # "no", "yes", or a condition key
    reveal_types: tuple = ()
    fetch: tuple = ()  # land types a sacrifice-fetch land finds; ("basic",) for any basic
    fetch_tapped: bool = False
    draws: int = 0
    discards: int = 0
    tutor: tuple = ()  # (types or (), "hand" or "top")
    partner: str = ""
    land_ramp: tuple = (0, 0)  # (to battlefield, to hand)
    delve: bool = False
    ritual: list = field(default_factory=list)
    reducers: list = field(default_factory=list)  # [(kind, amount)]
    reducer_min_lessons: int = 0  # reducers work only with this many Lessons in the graveyard
    second_spell_reduction: int = 0
    drain_x: bool = False
    held: bool = False
    etb: list = field(default_factory=list)  # plan-style steps when it enters or resolves: [["food", 1]]
    firebending: int = 0

    @property
    def is_spell(self):
        return not self.is_land

    @property
    def is_permanent(self):
        return not (self.is_instant or self.is_sorcery or self.is_land)


def parse_cost(cost):
    generic, pips, phyrexian, has_x = 0, [], [], False
    for symbol in re.findall(r"\{([^}]+)\}", cost):
        if symbol.isdigit():
            generic += int(symbol)
        elif symbol == "X":
            has_x = True
        elif symbol == "C":
            generic += 1
        elif "P" in symbol.split("/"):
            phyrexian.append(frozenset(s for s in symbol.split("/") if s != "P"))
        else:
            pips.append(frozenset(s for s in symbol.split("/") if s in COLORS))
    return generic, pips, phyrexian, has_x


def _front(card):
    faces = card.get("card_faces")
    if faces and card.get("layout") != "adventure":
        return faces[0]
    if faces:
        return {**card, "oracle_text": faces[0].get("oracle_text", ""), "mana_cost": faces[0].get("mana_cost", "")}
    return card


def tap_units(text, identity):
    """Mana one tap of this permanent adds, from its "{T}: Add ..." abilities."""
    choices = []
    for cost, clause in re.findall(r"(?:^|\n|\()([^:\n(]*\{T\}[^:\n]*): Add ([^.]+)\.", text):
        if "Sacrifice" in cost:
            continue
        if re.search(r"any color|any type", clause):
            choices.append([frozenset(identity)])
            continue
        symbols = re.findall(r"\{([WUBRGC])\}", clause)
        if not symbols:
            continue
        if " or " in clause or ", " in clause:
            choices.append([frozenset(symbols)])
        elif re.search(r"\{\d\}", cost):  # filters and signets: pay 1, get 2, net one flexible mana
            choices.append([frozenset(symbols)])
        else:
            choices.append([frozenset({s}) for s in symbols])
    if not choices:
        return []
    if len(choices) == 1:
        return choices[0]
    # Several abilities, one tap: the most flexible single mana, unless one gives more.
    biggest = max(choices, key=len)
    if len(biggest) > 1:
        return biggest
    merged = set().union(*(unit for choice in choices for unit in choice))
    if len(merged) > 1:
        merged.discard("C")
    return [frozenset(merged)]


def _enters_tapped(text):
    if not re.search(r"enters tapped|enters the battlefield tapped|If you don't, (this land|it) enters tapped", text):
        return "no", ()
    if "you may pay 2 life" in text:
        return "no", ()
    reveal = re.search(r"reveal an? (\w+) or (\w+) card from your hand", text)
    if reveal:
        return "reveal", (reveal.group(1), reveal.group(2))
    check = re.search(r"unless you control an? (\w+) or an? (\w+)", text)
    if check:
        return "check", (check.group(1), check.group(2))
    if "unless you control two or more basic lands" in text:
        return "two_basics", ()
    if "unless you control two or fewer other lands" in text:
        return "fast", ()
    if "unless you control two or more other lands" in text:
        return "slow", ()
    if "unless you have two or more opponents" in text:
        return "no", ()
    return "yes", ()


def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=\.)\s+|\n", text) if s.strip()]


def _draws(info, text, identity):
    total = 0
    for sentence in _sentences(text):
        if re.match(r"(Whenever|At the beginning)", sentence):
            continue
        if re.search(r"draws? \w+ cards? instead", sentence, re.I):  # conditional upgrade: keep the base amount
            continue
        if info.is_permanent and not re.match(r"When ", sentence):
            continue
        match = re.search(r"draws? (a|an|one|two|three|four|five|x) cards?(?! for each)", sentence, re.I)
        if match:
            word = match.group(1).lower()
            total += len(identity) if word == "x" and "converge" in text.lower() else WORDS.get(word, 0)
        match = re.search(r"put (one|two|three) of them into your hand", sentence, re.I)
        if match:
            total += WORDS[match.group(1).lower()]
        if re.search(r"You draw a card for each card discarded", sentence):
            total += OPPONENTS
        match = re.search(r"put (one|two|three) cards from your hand on top", sentence)
        if match:
            total -= WORDS[match.group(1)]
    return max(total, 0)


def build_card(card, tags, identity):
    face = _front(card)
    text = face.get("oracle_text") or card.get("oracle_text") or ""
    type_line = (face.get("type_line") or card.get("type_line") or "").split(" // ")[0]
    generic, pips, phyrexian, has_x = parse_cost(face.get("mana_cost") or "")
    power = face.get("power") or card.get("power") or "0"
    info = CardInfo(
        name=card["name"],
        mv=int(card.get("cmc") or 0),
        generic=generic,
        pips=pips,
        phyrexian=phyrexian,
        has_x=has_x,
        type_line=type_line,
        text=text,
        colors=frozenset(card.get("colors") or face.get("colors") or []),
        tags=tags,
        power=int(power) if str(power).isdigit() else 0,
        is_land="Land" in type_line,
        is_creature="Creature" in type_line,
        is_instant="Instant" in type_line,
        is_sorcery="Sorcery" in type_line,
        is_aura="Aura" in type_line,
    )
    if info.is_land or info.is_permanent:
        info.units = tap_units(text, identity)
    if info.is_land:
        if not info.units:
            types = [t for t in BASIC_TYPES if t in type_line]
            info.units = [frozenset(BASIC_TYPES[t] for t in types)] if types else []
        info.enters_tapped, info.reveal_types = _enters_tapped(text)
        match = re.search(r"activate only if you control (\w+) or more lands", text, re.I)
        if match:
            info.min_lands = WORDS.get(match.group(1).lower(), 0)
        if "Sacrifice" in text and "Search your library for" in text:
            pair = re.search(r"Search your library for an? (\w+) or (\w+) card", text)
            if pair:
                info.fetch = (pair.group(1), pair.group(2))
            elif re.search(r"Search your library for a basic land card, put it onto the battlefield", text):
                info.fetch = ("basic",)
            info.fetch_tapped = "onto the battlefield tapped" in text
        return info
    fire = re.search(r"[Ff]irebending (\d+|X)", text)
    if fire:
        info.firebending = int(fire.group(1)) if fire.group(1).isdigit() else max(info.power, 1)
    if info.is_permanent:
        info.enters_tapped, _ = _enters_tapped(text)
        for sentence in _sentences(text):
            made = re.match(r"When [^,]*enters[^,]*, create (a|an|one|two|three) (Food|Treasure|Clue) tokens?", sentence)
            if made:
                info.etb.append([made.group(2).lower(), WORDS[made.group(1)]])

    info.draws = _draws(info, text, identity)
    discard = re.search(r"then discard (a|one|two|three) cards?", text)
    if discard:
        info.discards = WORDS[discard.group(1)]
    tutor = re.search(r"Search your library for an? (?:(\w+)(?: or (\w+))? )?card", text)
    if tutor and "land card" not in text[tutor.start():tutor.end() + 10]:
        types = tuple(t.capitalize() for t in tutor.groups() if t)
        info.tutor = (types, "top" if "on top" in text else "hand")
    partner = re.match(r"Partner with ([^(\n]+?)(?: \(|\n|$)", text)
    if partner:
        info.partner = partner.group(1).strip()
    ramp = re.search(r"[Ss]earch your library for (?:up to )?(a|one|two) basic land cards?", text)
    if ramp:
        to_field = WORDS[ramp.group(1)] if "onto the battlefield" in text else 0
        if "the other into your hand" in text:
            to_field, to_hand = 1, 1
        else:
            to_hand = 0 if to_field else WORDS[ramp.group(1)]
        info.land_ramp = (to_field, to_hand)
    info.delve = "Delve" in text
    if (info.is_instant or info.is_sorcery) and re.search(r"(?<!: )Add \{", text):
        clause = re.search(r"Add ((?:\{[WUBRGC]\})+)", text)
        if clause:
            info.ritual = [frozenset({s}) for s in re.findall(r"\{([WUBRGC])\}", clause.group(1))]
    for kind, amount in re.findall(
        r"(Noncreature|Instant and sorcery|Instant or sorcery|Artifact|Creature|Lesson|White|Blue|Black|Red|Green|"
        r"White spells and black|Blue spells and black|White spells and blue)? ?spells you cast cost \{(\d)\} less",
        text,
    ):
        info.reducers.append((kind.lower() or "all", int(amount)))
    condition = re.search(r"cost \{\d\} less to cast as long as there are (\w+) or more Lesson cards in your graveyard", text)
    if condition:
        info.reducer_min_lessons = WORDS[condition.group(1)]
    second = re.search(r"The second spell you cast each turn costs \{(\d)\} less", text)
    if second:
        info.second_spell_reduction = int(second.group(1))
    info.drain_x = info.has_x and bool(re.search(r"Each opponent loses X life|X damage to each opponent", text))
    reactive = bool(set(tags) & REACTIVE_TAGS) and "ramp" not in tags
    opponent_aura = info.is_aura and re.search(r"Enchant (creature|permanent) (an opponent controls|you don't control)", text)
    info.held = bool(
        (reactive and (info.is_instant or info.is_sorcery or opponent_aura))
        or opponent_aura
        or (info.has_x and not info.drain_x)
    )
    return info


def reduction(card, reducer, spells_this_turn):
    kind, amount = reducer
    if kind == "all":
        return amount
    if kind == "noncreature":
        return amount if not card.is_creature else 0
    if kind in ("instant and sorcery", "instant or sorcery"):
        return amount if (card.is_instant or card.is_sorcery) else 0
    if kind in ("artifact", "creature", "lesson"):
        return amount if kind.capitalize() in card.type_line else 0
    names = {"white": "W", "blue": "U", "black": "B", "red": "R", "green": "G"}
    wanted = {names[w] for w in re.findall(r"white|blue|black|red|green", kind)}
    return amount if card.colors & wanted else 0


def pay(units, generic, pips, phyrexian):
    """Remaining units after paying, or None. Uses the least flexible mana first."""
    units = sorted(units, key=len)
    for pip in sorted(pips, key=len):
        index = next((i for i, unit in enumerate(units) if unit & pip), None)
        if index is None:
            return None
        units.pop(index)
    for pip in phyrexian:  # pay with mana when possible, else 2 life
        index = next((i for i, unit in enumerate(units) if unit & pip), None)
        if index is not None:
            units.pop(index)
    if generic > len(units):
        return None
    return units[generic:]


def basic_type_of(card):
    return {BASIC_TYPES[t] for t in BASIC_TYPES if t in card.type_line}


def matches_types(card, types):
    return any(t in card.type_line for t in types) if types else True


def is_named(card, names):
    return card.name in names or front_name(card.name) in names
