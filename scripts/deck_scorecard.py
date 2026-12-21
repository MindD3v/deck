#!/usr/bin/env python3
"""Layer 1 of the deck evaluation plan: a static scorecard for one deck.

Reads the deck markdown and scryfall_cache.json, then pulls the Game Changer
list (Scryfall), combos and bracket flags (Commander Spellbook) and commander
card stats (EDHREC). Network results are cached. Writes
<deck>-vN-scorecard.md next to the deck file and appends a line to
deck-metrics.jsonl.

Usage (from the repo root):
    python3 scripts/deck_scorecard.py path/to/deck.md [--refresh]
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import edhrec_fetch
import spellbook_fetch
from deck_io import ROOT, Tagger, binder_copies, front_name, load_oracle, parse_deck
from scryfall_fetch import fetch_by_names, game_changers

RULES_PATH = ROOT / "bracket_rules.json"
METRICS_PATH = ROOT / "deck-metrics.jsonl"
EDHREC_BRACKETS = ("upgraded", "optimized")
COLORS = "WUBRG"
BASICS = {"Plains", "Island", "Swamp", "Mountain", "Forest", "Wastes"}
SPELLBOOK_LETTERS = {
    "R": "Ruthless", "S": "Spicy", "P": "Powerful", "O": "Oddball",
    "C": "Core", "E": "Exhibition", "B": "Banned",
}
# Command Zone style template ranges; context only, not pass/fail.
TEMPLATE = {
    "Lands": (36, 38),
    "Ramp": (10, 12),
    "Card draw": (10, 12),
    "Targeted removal": (8, 10),
    "Board wipes": (2, 4),
}
ROLES = [
    ("Ramp", lambda t: "ramp" in t),
    ("Card draw", lambda t: "draw" in t),
    ("Targeted removal", lambda t: "removal" in t and "board-wipe" not in t),
    ("Board wipes", lambda t: "board-wipe" in t),
    ("Counterspells", lambda t: "counterspell" in t),
    ("Protection", lambda t: "protection" in t),
    ("Tutors", lambda t: "tutor" in t),
    ("Recursion", lambda t: "recursion" in t or "reanimation" in t),
]
CUT_INCLUSION = 0.05
CUT_SYNERGY = 0.0


def front_type(card):
    return (card.get("type_line") or "").split(" // ")[0]


def is_land(card):
    return "Land" in front_type(card)


def front_cost(card):
    cost = card.get("mana_cost")
    if not cost and card.get("card_faces"):
        cost = card["card_faces"][0].get("mana_cost")
    return (cost or "").split(" // ")[0]


def pips(cost):
    counts = {}
    for symbol in re.findall(r"\{([^}]+)\}", cost):
        for color in set(symbol.split("/")) & set(COLORS):
            counts[color] = counts.get(color, 0) + 1
    return counts


def role_counts(rows, oracle, tagger):
    """rows: [(qty, name)]. Returns {role: (count, [names])} including Lands."""
    result = {"Lands": [0, []]}
    result.update({role: [0, []] for role, _ in ROLES})
    for qty, name in rows:
        card = oracle[name]
        if is_land(card):
            result["Lands"][0] += qty
            continue
        tags = tagger.tags(name)
        for role, test in ROLES:
            if test(tags):
                result[role][0] += qty
                result[role][1].append(name)
    return result


def curve(rows, oracle):
    buckets = {}
    total = count = 0
    for qty, name in rows:
        card = oracle[name]
        if is_land(card):
            continue
        mv = int(card.get("cmc") or 0)
        buckets[min(mv, 7)] = buckets.get(min(mv, 7), 0) + qty
        total += mv * qty
        count += qty
    return (total / count if count else 0.0), buckets, count


def color_table(rows, oracle, tagger, identity):
    table = {c: {"cards": 0, "pips": 0, "lands": 0, "other": 0} for c in identity}
    for qty, name in rows:
        card = oracle[name]
        produced = set(card.get("produced_mana") or [])
        if is_land(card):
            for c in produced & set(identity):
                table[c]["lands"] += qty
            continue
        for c, n in pips(front_cost(card)).items():
            if c in table:
                table[c]["cards"] += qty
                table[c]["pips"] += n * qty
        if "ramp" in tagger.tags(name):
            for c in produced & set(identity):
                table[c]["other"] += qty
    return table


def rules_bracket(rules, gc, fast, two_card, extra_turns, mld):
    for bracket in rules["brackets"]:
        ok = (
            (bracket["max_game_changers"] is None or len(gc) <= bracket["max_game_changers"])
            and (bracket["max_fast_mana"] is None or len(fast) <= bracket["max_fast_mana"])
            and (bracket["two_card_combos"] or not two_card)
            and (bracket["multiple_extra_turns"] or len(extra_turns) <= 1)
            and (bracket["mass_land_denial"] or not mld)
        )
        if ok:
            return bracket
    return rules["brackets"][-1]


def bracket_checks(rules, gc_list, deck_names, spell):
    """Game Changers, combos and other bracket checks for a card list, plus the rules bracket."""
    gc = sorted(n for n in deck_names if n in gc_list or front_name(n) in gc_list)
    fast = [n for n in gc if n in set(rules["fast_mana_game_changers"])]
    relevant = [c for c in spell["combos"] if c["relevant"]]
    # The official rule is "No two-card combos" with no qualifier, so arguable ones count.
    two_card = [c for c in relevant if c["arguably_two_card"] or c["definitely_two_card"]]
    extra_turns = [c["name"] for c in spell["cards"] if c["extra_turn"]]
    mld = [c["name"] for c in spell["cards"] if c["mass_land_denial"]]
    bracket = rules_bracket(rules, gc, fast, two_card, extra_turns, mld)
    return {"gc": gc, "fast": fast, "two_card": two_card, "extra_turns": extra_turns, "mld": mld, "bracket": bracket}


def combo_label(combo):
    parts = combo["cards"] + [f"({t})" for t in combo["templates"]]
    return " + ".join(parts)


def pct(value):
    return f"{value * 100:.0f}%"


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path)
    parser.add_argument("--refresh", action="store_true", help="refetch network data")
    args = parser.parse_args(argv)

    oracle = load_oracle()
    deck = parse_deck(args.deck, oracle)
    tagger = Tagger(oracle)
    rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    identity = [c for c in COLORS if any(c in (oracle[n].get("color_identity") or []) for n in deck.commanders)]
    deck_names = {name for _, name in deck.entries}
    deck_fronts = {front_name(n) for n in deck_names}

    print("Fetching Game Changers, Spellbook and EDHREC data (cached)...")
    gc_list = set(game_changers(args.refresh))
    spell = spellbook_fetch.estimate_bracket(deck.commanders, deck.main, args.refresh)
    combos = spellbook_fetch.find_combos(deck.commanders, deck.main, args.refresh)
    pages, edh_decks, edh = edhrec_fetch.combined_cards(deck.commanders, EDHREC_BRACKETS, args.refresh)
    avg_brackets = [b for b in pages if b in EDHREC_BRACKETS] or [None]
    averages = {b: edhrec_fetch.average_deck(deck.commanders, b, args.refresh) for b in avg_brackets}

    almost = []
    for combo in combos["almostIncluded"]:
        missing = [n for n in combo["cards"] if front_name(n) not in deck_fronts]
        almost.append((combo, missing))
    wanted = {name for rows in averages.values() for name, _ in rows}
    wanted |= {n for _, missing in almost for n in missing}
    not_found = fetch_by_names(sorted(wanted))
    oracle = load_oracle()
    tagger = Tagger(oracle)

    # Roles, curve, colors
    roles = role_counts(deck.main, oracle, tagger)
    avg_roles = {}
    for bracket, rows in averages.items():
        known = [(qty, name) for name, qty in rows if name in oracle]
        avg_roles[bracket] = role_counts(known, oracle, tagger)
    avg_mv, buckets, nonland = curve(deck.main, oracle)
    colors = color_table(deck.main, oracle, tagger, identity)

    # Bracket
    checks = bracket_checks(rules, gc_list, deck_names, spell)
    gc, fast, two_card = checks["gc"], checks["fast"], checks["two_card"]
    extra_turns, mld, bracket = checks["extra_turns"], checks["mld"], checks["bracket"]
    in_target = bracket["bracket"] in rules["target_brackets"]
    tutors = roles["Tutors"][1]

    # EDHREC comparison
    copies = binder_copies()
    for name, qty in list(copies.items()):
        copies.setdefault(front_name(name), qty)
    deck_rows = []
    for qty, name in deck.main:
        if name in BASICS:
            continue
        stats = edh.get(front_name(name))
        cut = stats is None or (stats["inclusion"] < CUT_INCLUSION and stats["synergy"] <= CUT_SYNERGY)
        deck_rows.append((name, stats, cut))
    deck_rows.sort(key=lambda r: (r[1]["inclusion"] if r[1] else -1))
    cuts = [r for r in deck_rows if r[2]]
    missing_top = sorted(
        (
            (name, s) for name, s in edh.items()
            if name not in deck_fronts and name not in BASICS and s["synergy"] > 0
        ),
        key=lambda r: -r[1]["inclusion"],
    )[:20]
    no_role = [
        name for _, name in deck.main
        if not is_land(oracle[name]) and not any(test(tagger.tags(name)) for _, test in ROLES)
    ]

    # Report
    folder = args.deck.parent
    version = re.search(r"-v(\d+)$", folder.name)
    out_path = folder / f"{folder.name}-scorecard.md"
    today = date.today().isoformat()
    lines = [
        f"# Scorecard: {deck.title}",
        "",
        f"Generated {today} by `scripts/deck_scorecard.py` from [{args.deck.name}]({args.deck.name}). "
        f"Brackets: Commander Brackets beta, {rules['date']} update. "
        f"EDHREC data: {', '.join(p for p in pages)} pages ({edh_decks:,} decks). "
        "Combo data from [Commander Spellbook](https://commanderspellbook.com).",
        "",
        "## Summary",
        "",
        f"- **Rules bracket:** {bracket['bracket']} ({bracket['name']}), the lowest bracket these cards allow. "
        f"Target is {' or '.join(str(b) for b in rules['target_brackets'])}: "
        + (
            "in target."
            if in_target
            else "the cards also fit Bracket 3, since Brackets 1 to 3 differ only by Game Changers and intent; "
            "the goldfish speed says whether it plays like a 3."
            if bracket["bracket"] < min(rules["target_brackets"])
            else "**outside target**."
        ),
    ]
    lines += [
        f"- **Commander Spellbook's estimate:** {SPELLBOOK_LETTERS.get(spell['letter'], spell['letter'])} "
        "(its own letter scale, which predates the December 2026 brackets; a second opinion only).",
        f"- **Game Changers:** {len(gc)} (fast mana: {len(fast)}). **Two-card combos:** {len(two_card)}. "
        f"**Combos in the deck:** {len(combos['included'])}.",
        f"- **Lands:** {roles['Lands'][0]}. **Average mana value** (nonland): {avg_mv:.2f}.",
        f"- **Cut candidates** (EDHREC inclusion under {pct(CUT_INCLUSION)} and synergy at or below 0, "
        f"or not on EDHREC's page): {len(cuts)}.",
        "",
        "## Rules bracket",
        "",
        "| Check | This deck | Bracket 3 (Clash) | Bracket 4 (High-Power) |",
        "| --- | --- | --- | --- |",
        f"| Game Changers | {len(gc)} | up to 3 | up to 6 |",
        f"| Fast-mana Game Changers | {len(fast)} | 0 | up to 3 |",
        f"| Two-card combos | {len(two_card)} | none | allowed |",
        f"| Extra-turn cards | {len(extra_turns)} | at most 1 | allowed |",
        f"| Mass land denial | {len(mld)} | none | none |",
        "",
    ]
    if gc:
        lines.append("**Game Changers:** " + ", ".join(f"{n}{' (fast mana)' if n in fast else ''}" for n in gc) + ".")
        lines.append("")
    if two_card:
        lines.append(
            "**Two-card combos.** Spellbook calls some only *arguably* two-card (they need a common "
            "condition, such as a life gain source); the official rule has no exception, so they count."
        )
        lines.append("")
        lines += [
            f"- {combo_label(c)} ({'definitely' if c['definitely_two_card'] else 'arguably'} two-card): "
            f"{', '.join(c['produces'])}"
            for c in two_card
        ]
        lines.append("")
    if extra_turns:
        lines.append("**Extra-turn cards:** " + ", ".join(extra_turns) + ".")
        lines.append("")
    if mld:
        lines.append("**Mass land denial:** " + ", ".join(mld) + ".")
        lines.append("")
    lines.append(f"Tutors (context only, no bracket rule): {len(tutors)}" + (f": {', '.join(tutors)}." if tutors else "."))
    lines.append("")

    avg_labels = [b or "all brackets" for b in averages]
    lines += [
        "## Roles",
        "",
        "Counts come from `Functional_Tags` rules (curated, then `manual_tags.json`, then regex). "
        "A card can fill several roles. Template ranges and EDHREC average decks are context, not targets.",
        "",
        "| Role | This deck | Template | " + " | ".join(f"EDHREC avg ({l})" for l in avg_labels) + " |",
        "| --- | --- | --- | " + " | ".join("---" for _ in avg_labels) + " |",
    ]
    for role in ["Lands"] + [r for r, _ in ROLES]:
        low_high = TEMPLATE.get(role)
        template = f"{low_high[0]} to {low_high[1]}" if low_high else ""
        avg_cells = " | ".join(str(avg_roles[b][role][0]) for b in averages)
        lines.append(f"| {role} | {roles[role][0]} | {template} | {avg_cells} |")
    lines.append("")
    for role, _ in ROLES:
        if roles[role][1]:
            lines.append(f"- **{role}:** {', '.join(roles[role][1])}")
    lines.append("")
    if no_role:
        lines += [
            f"**No role tag** ({len(no_role)} nonland cards). Engines and payoffs belong in the plan file; "
            "real misses (removal, draw, ramp) should be added to `manual_tags.json`: "
            + ", ".join(no_role) + ".",
            "",
        ]

    lines += [
        "## Mana curve",
        "",
        f"{nonland} nonland cards, average mana value {avg_mv:.2f}.",
        "",
        "| MV | " + " | ".join("7+" if mv == 7 else str(mv) for mv in range(8)) + " |",
        "| --- | " + " | ".join("---" for _ in range(8)) + " |",
        "| Cards | " + " | ".join(str(buckets.get(mv, 0)) for mv in range(8)) + " |",
        "",
        "## Colors",
        "",
        "Pip share is this color's share of all colored pips in nonland cards. Land share is this color's share "
        "of colored land sources. A pip share well above the land share hints at color problems; the goldfish "
        "(Layer 2) will measure them directly.",
        "",
        "| Color | Cards needing it | Pips | Pip share | Land sources | Land share | Ramp sources |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    pip_total = sum(c["pips"] for c in colors.values()) or 1
    land_total = sum(c["lands"] for c in colors.values()) or 1
    color_flags = []
    for c in identity:
        row = colors[c]
        pip_share, land_share = row["pips"] / pip_total, row["lands"] / land_total
        if pip_share - land_share > 0.10:
            color_flags.append(c)
        lines.append(
            f"| {c} | {row['cards']} | {row['pips']} | {pct(pip_share)} | {row['lands']} | {pct(land_share)} | {row['other']} |"
        )
    lines.append("")
    if color_flags:
        lines += [f"Pip share exceeds land share by more than 10 points for: {', '.join(color_flags)}.", ""]

    lines += [
        "## Combos",
        "",
        "**In the deck:**",
        "",
    ]
    lines += [f"- {combo_label(c)}: {', '.join(c['produces'])}" for c in combos["included"]] or ["- none"]
    lines += [
        "",
        "**One card away** (owned binder copies shown; a two-card combo would require Bracket 4):",
        "",
        "| Missing | Combo | Result | Binder copies | Bracket effect |",
        "| --- | --- | --- | --- | --- |",
    ]
    almost.sort(key=lambda r: (-sum(copies.get(n, 0) for n in r[1]), combo_label(r[0])))
    for combo, missing in almost[:30]:
        owned = ", ".join(str(copies.get(n, 0)) for n in missing)
        two = len(combo["cards"]) == 2 and not combo["templates"]
        effect = "two-card combo: Bracket 4" if two else "no bracket change"
        lines.append(
            f"| {', '.join(missing)} | {combo_label(combo)} | {', '.join(combo['produces'][:2])} | {owned} | {effect} |"
        )
    if len(almost) > 30:
        lines.append(f"\n{len(almost) - 30} more not shown.")
    lines += [
        "",
        "## EDHREC comparison",
        "",
        f"Inclusion is the share of {edh_decks:,} {'/'.join(pages)} decks that run the card. Synergy compares "
        "that with how often the card appears in all decks of these colors. Basic lands are left out.",
        "",
        "**Cut candidates:**",
        "",
    ]
    for name, stats, _ in cuts:
        detail = "not on EDHREC's page" if stats is None else f"inclusion {pct(stats['inclusion'])}, synergy {stats['synergy']:+.2f}"
        lines.append(f"- {name}: {detail}")
    if not cuts:
        lines.append("- none")
    lines += [
        "",
        "**Top EDHREC cards not in the deck** (positive synergy):",
        "",
        "| Card | Inclusion | Synergy | Lift | Binder copies |",
        "| --- | --- | --- | --- | --- |",
    ]
    for name, s in missing_top:
        lines.append(f"| {name} | {pct(s['inclusion'])} | {s['synergy']:+.2f} | {s['lift']:.1f} | {copies.get(name, 0)} |")
    lines += [
        "",
        "**Every card in the deck**, lowest inclusion first:",
        "",
        "| Card | Inclusion | Synergy | Lift |",
        "| --- | --- | --- | --- |",
    ]
    for name, stats, _ in deck_rows:
        if stats is None:
            lines.append(f"| {name} | not listed | | |")
        else:
            lines.append(f"| {name} | {pct(stats['inclusion'])} | {stats['synergy']:+.2f} | {stats['lift']:.1f} |")
    if not_found:
        lines += ["", f"Scryfall could not find: {', '.join(not_found)}."]
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    metrics = {
        "deck": folder.parent.name,
        "version": int(version.group(1)) if version else None,
        "date": today,
        "layer": "scorecard",
        "rules_bracket": bracket["bracket"],
        "spellbook_letter": spell["letter"],
        "game_changers": len(gc),
        "fast_mana": len(fast),
        "two_card_combos": len(two_card),
        "combos_included": len(combos["included"]),
        "average_mana_value": round(avg_mv, 2),
        "roles": {role: count for role, (count, _) in roles.items()},
        "cut_candidates": len(cuts),
    }
    with METRICS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(metrics) + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
