#!/usr/bin/env python3
"""Layer 3 of the deck evaluation plan: propose and test up to N swaps for one deck.

Cut candidates follow the scorecard's rule (low EDHREC inclusion and synergy at
or below 0, or not on EDHREC's page); cards the plan file names are never cut.
Add candidates are EDHREC cards with positive synergy, in color identity and
available from the chosen source. Each swap is goldfished alone against the
unchanged deck on the same shuffles, then the best ones together. A swap is
kept when the goldfish win turn is not worse; EDHREC favors every incoming
card by construction. With --source any, a binder-only package and a package
that may buy singles are built from the same tests and compared. Writes <deck>-vN-proposal.md next to the deck and
appends a line to deck-metrics.jsonl. Never edits deck files.

Usage (from the repo root):
    python3 scripts/propose_swaps.py path/to/deck.md [--source binder|any] [--max-price 10]
        [--max-swaps 5] [--seed N --runs N --stress-runs N --hands N] [--refresh]
"""

import argparse
import csv
import json
import math
import re
import statistics
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import edhrec_fetch
import spellbook_fetch
from deck_io import COLLECTION, ROOT, Deck, Tagger, front_name, load_oracle, parse_deck
from deck_scorecard import (
    BASICS, CUT_INCLUSION, CUT_SYNERGY, EDHREC_BRACKETS, ROLES, bracket_checks, is_land, pct, role_counts,
    rules_bracket,
)
from goldfish import MAX_TURN, MODES, Sim, fmt_turn, measure
from scryfall_fetch import fetch_by_names, game_changers

DECK_MAP_PATH = ROOT / "decks.json"
RULES_PATH = ROOT / "bracket_rules.json"
METRICS_PATH = ROOT / "deck-metrics.jsonl"
ADDS_PER_CUT = 3
LAND_ADDS = 5
BASIC_COLOR = {"Plains": "W", "Island": "U", "Swamp": "B", "Mountain": "R", "Forest": "G", "Wastes": "C"}


@dataclass
class Swap:
    out: str
    add: str
    source: str
    reason: str  # role text for the "why" column
    out_stats: dict = None
    add_stats: dict = None
    result: dict = None  # measure() of the deck with this swap alone
    delta: float = 0.0  # change in average win turn (negative is faster)
    se: float = 0.0
    verdict: str = ""
    notes: list = field(default_factory=list)


def binder_stock():
    """{card name: [binder names]} for rows in binders marked free in decks.json."""
    deck_map = json.loads(DECK_MAP_PATH.read_text(encoding="utf-8"))
    stock, unknown = {}, set()
    with COLLECTION.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            entry = deck_map.get(row["Binder Name"])
            if entry is None:
                unknown.add(row["Binder Name"])
            elif entry["kind"] == "binder":
                stock.setdefault(row["Name"], []).append(row["Binder Name"])
    if unknown:
        raise SystemExit("Binder names missing from decks.json: " + ", ".join(sorted(unknown)))
    return stock


def protected_names(plan):
    """Cards never cut: the plan's `protected` list and every goal piece. Cards named only to model them can be cut."""
    names = set(plan.get("protected", []))
    for goal in plan.get("goals", []):
        for group in goal.get("any_of", []):
            names.update(group)
        names.update(goal.get("cards", []))
        names.update(goal.get("all", []))
    return names


def roles_of(name, oracle, tagger):
    if is_land(oracle[name]):
        return {"Lands"}
    tags = tagger.tags(name)
    return {role for role, test in ROLES if test(tags)}


def swapped(deck, swaps):
    """The deck with each swap applied in place, so the same shuffles put the new card where the old one was."""
    entries = []
    for qty, name in deck.entries:
        outs = [s for s in swaps if s.out == name]
        if qty - len(outs):
            entries.append((qty - len(outs), name))
        entries += [(1, s.add) for s in outs]
    return Deck(deck.title, deck.path, deck.commanders, entries)


def win_turns(result):
    return [g.get("win") or MAX_TURN + 1 for g in result["results"]["normal"]]


def compare(base, other):
    """Paired change in win turn over the same seeds: (mean change, standard error, verdict)."""
    diffs = [b - a for a, b in zip(win_turns(base), win_turns(other))]
    delta = statistics.mean(diffs)
    se = statistics.stdev(diffs) / math.sqrt(len(diffs)) if len(diffs) > 1 else 0.0
    verdict = "faster" if delta < -2 * se else "slower" if delta > 2 * se else "no change"
    return delta, se, verdict


def is_bought(source):
    return source.startswith("buy ")


def by_source(options, n, source_of):
    """The top n free options plus the top n to buy, so cards to buy never push binder cards out of the test."""
    free = [o for o in options if not is_bought(source_of(o))]
    bought = [o for o in options if is_bought(source_of(o))]
    return free[:n] + bought[:n]


def price(swap):
    return float(swap.source.split("$")[1]) if is_bought(swap.source) else 0.0


def edh_text(stats):
    if stats is None:
        return "not on EDHREC's page"
    return f"EDHREC {pct(stats['inclusion'])}, synergy {stats['synergy']:+.2f}"


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path)
    parser.add_argument("--source", choices=("binder", "any"), default="binder",
                        help="binder: free binder cards only; any: also singles to buy")
    parser.add_argument("--max-price", type=float, default=10.0, help="per card, for --source any")
    parser.add_argument("--max-swaps", type=int, default=5)
    parser.add_argument("--seed", type=int, default=20261216)
    parser.add_argument("--runs", type=int, default=2000)
    parser.add_argument("--stress-runs", type=int, default=500)
    parser.add_argument("--hands", type=int, default=5000)
    parser.add_argument("--refresh", action="store_true", help="refetch network data")
    args = parser.parse_args(argv)

    oracle = load_oracle()
    deck = parse_deck(args.deck, oracle)
    stock = binder_stock()
    folder = args.deck.parent
    plan_path = folder / f"{folder.name}-plan.json"
    plan = json.loads(plan_path.read_text(encoding="utf-8")) if plan_path.exists() else {}
    rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    identity = {c for n in deck.commanders for c in (oracle[n].get("color_identity") or [])}
    deck_names = {name for _, name in deck.entries}
    deck_fronts = {front_name(n) for n in deck_names}

    print("Fetching Game Changers, Spellbook and EDHREC data (cached)...")
    gc_list = set(game_changers(args.refresh))
    spell = spellbook_fetch.estimate_bracket(deck.commanders, deck.main, args.refresh)
    combos = spellbook_fetch.find_combos(deck.commanders, deck.main, args.refresh)
    pages, edh_decks, edh = edhrec_fetch.combined_cards(deck.commanders, EDHREC_BRACKETS, args.refresh)
    avg_brackets = [b for b in pages if b in EDHREC_BRACKETS] or [None]
    averages = [edhrec_fetch.average_deck(deck.commanders, b, args.refresh) for b in avg_brackets]
    fetch_by_names(sorted(set(edh) | {name for rows in averages for name, _ in rows}))
    oracle = load_oracle()
    tagger = Tagger(oracle)
    stock_fronts = {}
    for name, binders in stock.items():
        stock_fronts.setdefault(front_name(name), binders)

    # Role balance against EDHREC average decks
    roles = role_counts(deck.main, oracle, tagger)
    avg_counts = [role_counts([(q, n) for n, q in rows if n in oracle], oracle, tagger) for rows in averages]
    avg_role = {role: statistics.mean(a[role][0] for a in avg_counts) for role in roles}
    short = {r for r in roles if r != "Lands" and roles[r][0] < avg_role[r]}
    crowded = {r for r in roles if r != "Lands" and roles[r][0] > avg_role[r]}

    # Bracket now, and what each add would change
    before = bracket_checks(rules, gc_list, deck_names, spell)
    completes = {}
    for combo in combos["almostIncluded"]:
        missing = [n for n in combo["cards"] if front_name(n) not in deck_fronts]
        if len(missing) == 1 and len(combo["cards"]) == 2 and not combo["templates"]:
            completes.setdefault(front_name(missing[0]), []).append(" + ".join(combo["cards"]))

    def bracket_after_add(add):
        gc = before["gc"] + ([add] if add in gc_list or front_name(add) in gc_list else [])
        fast = [n for n in gc if n in set(rules["fast_mana_game_changers"])]
        two = before["two_card"] + completes.get(front_name(add), [])
        return rules_bracket(rules, gc, fast, two, before["extra_turns"], before["mld"])["bracket"]

    # Add candidates
    adds = []
    for name, stats in edh.items():
        if stats["synergy"] <= 0 or name in deck_fronts or name in BASICS or name not in oracle:
            continue
        card = oracle[name]
        if card.get("legalities", {}).get("commander") != "legal":
            continue
        if not set(card.get("color_identity") or []) <= identity:
            continue
        if name in stock_fronts:
            source = stock_fronts[name][0]
        elif args.source == "any" and card.get("prices", {}).get("usd") and float(card["prices"]["usd"]) <= args.max_price:
            source = f"buy ${float(card['prices']['usd']):.2f}"
        else:
            continue
        new_bracket = bracket_after_add(card["name"])
        if new_bracket not in rules["target_brackets"]:
            continue
        adds.append((card["name"], stats, source, roles_of(card["name"], oracle, tagger), new_bracket))
    adds.sort(key=lambda a: -a[1]["inclusion"])

    # Cut candidates
    protected = protected_names(plan)
    cut_inclusion = plan.get("cut_inclusion", CUT_INCLUSION)
    cut_synergy = plan.get("cut_synergy", CUT_SYNERGY)
    cuts = []
    for qty, name in deck.main:
        if name in BASICS or name in protected:
            continue
        stats = edh.get(front_name(name))
        if stats is None or (stats["inclusion"] < cut_inclusion and stats["synergy"] <= cut_synergy):
            cuts.append((name, stats, roles_of(name, oracle, tagger)))

    # Pair each cut with its best adds
    def role_text(role):
        return f"{role} ({roles[role][0]}, EDHREC average {avg_role[role]:.0f})"

    pairs = []
    for name, stats, cut_roles in cuts:
        if "Lands" in cut_roles:
            options = [(a, "Land") for a in adds if "Lands" in a[3]]
        else:
            nonland = [a for a in adds if "Lands" not in a[3]]
            options = [(a, ", ".join(sorted(a[3] & cut_roles))) for a in nonland if a[3] & cut_roles]
            if not cut_roles or cut_roles <= crowded:
                for a in nonland:
                    if a[3] & short and not a[3] & cut_roles:
                        target = sorted(a[3] & short)[0]
                        origin = role_text(sorted(cut_roles)[0]) if cut_roles else "no role"
                        options.append((a, f"Moves a slot from {origin} to {role_text(target)}"))
            options.sort(key=lambda o: -o[0][1]["inclusion"])
        for a, reason in by_source(options, ADDS_PER_CUT, lambda o: o[0][2]):
            pairs.append(Swap(name, a[0], a[2], reason, stats, a[1]))
    basics = {name: qty for qty, name in deck.main if name in BASICS}
    for a in by_source([a for a in adds if "Lands" in a[3]], LAND_ADDS, lambda a: a[2]):
        produced = set(oracle[a[0]].get("produced_mana") or [])
        fitting = [b for b in basics if BASIC_COLOR[b] in produced] or list(basics)
        if fitting:
            basic = max(fitting, key=lambda b: basics[b])
            pairs.append(Swap(basic, a[0], a[2], f"Land: replaces one {basic}", None, a[1]))
    add_bracket = {a[0]: a[4] for a in adds}

    # Test each swap alone
    def run(variant):
        return measure(Sim(variant, oracle, tagger, plan), args.seed, args.runs, args.stress_runs, args.hands)

    print(f"Baseline, then {len(pairs)} swaps alone ({args.runs} games each plus stress modes)...")
    base = run(deck)
    for i, swap in enumerate(pairs, 1):
        swap.result = run(swapped(deck, [swap]))
        swap.delta, swap.se, swap.verdict = compare(base, swap.result)
        print(f"  {i}/{len(pairs)} {swap.out} -> {swap.add}: {swap.delta:+.3f} turns ({swap.verdict})")

    # Pick the best, one use per cut and add (basics may be cut more than once), then test them together
    order = {"faster": 0, "no change": 1}

    def build(pool):
        ranked = sorted(
            (s for s in pool if s.verdict in order),
            key=lambda s: (order[s.verdict], s.delta, -s.add_stats["inclusion"]),
        )
        chosen, used_out, used_add = [], {}, set()
        for swap in ranked:
            if swap.add in used_add or used_out.get(swap.out, 0) >= basics.get(swap.out, 1):
                continue
            chosen.append(swap)
            used_add.add(swap.add)
            used_out[swap.out] = used_out.get(swap.out, 0) + 1
            if len(chosen) == args.max_swaps:
                break
        # Drop any swap the rest of the package is better without
        result = run(swapped(deck, chosen)) if chosen else base
        kept = []
        for swap in chosen:
            if len(chosen) == 1:
                kept.append(swap)
                continue
            without = run(swapped(deck, [s for s in chosen if s is not swap]))
            if compare(without, result)[2] != "slower":
                kept.append(swap)
        if len(kept) != len(chosen):
            result = run(swapped(deck, kept)) if kept else base
        final = swapped(deck, kept)
        after = before
        if kept:
            after_spell = spellbook_fetch.estimate_bracket(final.commanders, final.main, args.refresh)
            after = bracket_checks(rules, gc_list, {name for _, name in final.entries}, after_spell)
        return {
            "kept": kept,
            "dropped": [s for s in chosen if all(s is not k for k in kept)],
            "result": result,
            "change": compare(base, result),
            "final": final,
            "after": after,
            "cost": sum(price(s) for s in kept),
        }

    print("Building the binder-only package...")
    packages = {"Binder only": build([s for s in pairs if not is_bought(s.source)])}
    if args.source == "any":
        print("Building the package with singles to buy...")
        packages["With buying"] = build(pairs)
    binder_pkg = packages["Binder only"]
    buy_pkg = packages.get("With buying")

    # Each bought card against the best binder card tested for the same slot and not already in the package
    versus = {}
    if buy_pkg:
        in_package = {s.add for s in buy_pkg["kept"]}
        for swap in buy_pkg["kept"]:
            if not is_bought(swap.source):
                continue
            alts = [s for s in pairs if s.out == swap.out and not is_bought(s.source) and s.verdict in order
                    and s.add not in in_package]
            if alts:
                alt = min(alts, key=lambda s: s.delta)
                versus[id(swap)] = (alt, compare(alt.result, swap.result))

    # Why text
    for swap in {id(s): s for p in packages.values() for s in p["kept"]}.values():
        dead_out = base["dead_counts"].get(swap.out, 0) / base["games"]
        dead_in = swap.result["dead_counts"].get(swap.add, 0) / swap.result["games"]
        mana4 = round(swap.result["mana"][4] - base["mana"][4], 1) + 0.0  # no "-0.0"
        bracket_note = (
            "Bracket unchanged." if add_bracket[swap.add] == before["bracket"]["bracket"]
            else f"Bracket {before['bracket']['bracket']} → {add_bracket[swap.add]}."
        )
        swap.notes = [
            f"{swap.reason}.",
            f"Win turn {swap.delta:+.2f} ({swap.verdict}), mana by turn 4 {mana4:+.1f}, "
            f"dead in hand {pct(dead_out)} → {pct(dead_in)}.",
            f"In: {edh_text(swap.add_stats)}. Out: {'basic land' if swap.out in BASICS else edh_text(swap.out_stats)}. "
            + bracket_note,
        ]
        if id(swap) in versus:
            alt, (delta, se, verdict) = versus[id(swap)]
            swap.notes.append(f"Against the best binder card for this slot ({alt.add}): {delta:+.2f} ({verdict}).")

    # Report
    today = date.today().isoformat()
    version = re.search(r"-v(\d+)$", folder.name)
    out_path = folder / f"{folder.name}-proposal.md"

    def turns(stat):
        return f"{fmt_turn(stat[1])} ({pct(stat[0])})"

    def change_text(pkg):
        delta, se, verdict = pkg["change"]
        return f"{delta:+.2f} turns (standard error {se:.2f}, {verdict})"

    def swap_table(pkg):
        if not pkg["kept"]:
            return ["No swap passed: every tested swap made the goldfish slower, or there were no candidates."]
        lines = ["| Out | In | Source | Why |", "| --- | --- | --- | --- |"]
        lines += [f"| {s.out} | {s.add} | {s.source} | {' '.join(s.notes)} |" for s in pkg["kept"]]
        if pkg["dropped"]:
            lines += ["", "Dropped after the package test (the rest of the package was faster without them): "
                      + ", ".join(f"{s.out} → {s.add}" for s in pkg["dropped"]) + "."]
        return lines

    lines = [
        f"# Swap proposal: {deck.title}",
        "",
        f"Generated {today} by `scripts/propose_swaps.py` from [{args.deck.name}]({args.deck.name})"
        + (f" with plan [{plan_path.name}]({plan_path.name})." if plan else " (no plan file)."),
        f"Source: {'binder cards only' if args.source == 'binder' else f'binder cards, and singles up to ${args.max_price:.0f} compared separately'}. "
        f"Goldfish: seed {args.seed}, {args.runs:,} normal games, {args.stress_runs:,} per stress mode, "
        f"interaction `{plan.get('interaction', 'hold')}`. EDHREC: {', '.join(pages)} pages ({edh_decks:,} decks).",
        "",
        "A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same "
        "shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, "
        "so those swaps rest on EDHREC alone. This tool never edits deck files.",
        "",
    ]
    if buy_pkg:
        delta, se, verdict = compare(binder_pkg["result"], buy_pkg["result"])
        bought = [s for s in buy_pkg["kept"] if is_bought(s.source)]
        lines += ["## Is buying worth it?", ""]
        if not bought:
            lines.append("No. The best package uses only binder cards, so buying adds nothing.")
        else:
            lines += [
                f"The package with buying against the binder-only package, on the same shuffles: win turn "
                f"{delta:+.2f} (standard error {se:.2f}, {verdict}), for ${buy_pkg['cost']:.2f} "
                f"({len(bought)} {'card' if len(bought) == 1 else 'cards'}). "
                f"Against the current deck: binder only {change_text(binder_pkg)}; with buying {change_text(buy_pkg)}.",
                "",
                "The binder-only package is the default. Buying is worth it only when its line says faster, "
                "or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.",
            ]
        lines += ["", "## Binder-only swaps", ""] + swap_table(binder_pkg)
        lines += ["", "## Swaps with buying", ""] + swap_table(buy_pkg)
    else:
        lines += ["## Swaps", ""] + swap_table(binder_pkg)

    goal_names = base["goal_names"]
    rows = [
        ("Opening 7 is a keep", lambda m: pct(m["keep_rate"])),
        ("Land drop hit on turn 4", lambda m: pct(m["land_drops"][4])),
        ("Missing a color, turn 3", lambda m: pct(m["missing_color"][3])),
        ("Mana available, turn 4 / turn 6", lambda m: f"{m['mana'][4]:.1f} / {m['mana'][6]:.1f}"),
        ("Commander cast (median)", lambda m: fmt_turn(m["commander"][1])),
        ("Dead cards in hand at turn 6", lambda m: f"{m['dead_avg']:.2f}"),
    ]
    rows += [(f"{g} online (median, reached)", lambda m, g=g: turns(m["goals"][g])) for g in goal_names]
    rows += [
        ("Win (median, reached by turn 12)", lambda m: turns(m["win"])),
        ("Average win turn (no win counts as 13)", lambda m: f"{m['win_mean']:.2f}"),
    ]
    rows += [
        (f"Win, {mode.replace('_', ' ')} (median, reached)", lambda m, mode=mode: turns(m["modes"][mode]["win"]))
        for mode in MODES[1:]
    ]
    names = list(packages) if buy_pkg else ["Proposed"]
    pkgs = list(packages.values())
    lines += [
        "",
        "## Before and after",
        "",
        "Each package against the current deck. Average win turn change: "
        + "; ".join(f"{n.lower()} {change_text(p)}" for n, p in zip(names, pkgs)) + ".",
        "",
        "| Metric | Current | " + " | ".join(names) + " |",
        "| --- | --- |" + " --- |" * len(names),
    ]
    lines += [f"| {label} | {fn(base)} | " + " | ".join(fn(p["result"]) for p in pkgs) + " |" for label, fn in rows]

    def bracket_text(checks):
        return (f"{checks['bracket']['bracket']} ({len(checks['gc'])} Game Changers, "
                f"{len(checks['two_card'])} two-card combos)")

    lines.append(f"| Rules bracket | {bracket_text(before)} | " + " | ".join(bracket_text(p["after"]) for p in pkgs) + " |")
    if buy_pkg:
        lines.append(f"| Cost | $0 | " + " | ".join(f"${p['cost']:.2f}" for p in pkgs) + " |")
    after_roles = [role_counts(p["final"].main, oracle, tagger) for p in pkgs]
    lines += [
        "",
        "**Roles** (EDHREC average in parentheses):",
        "",
        "| Role | Current | " + " | ".join(names) + " |",
        "| --- | --- |" + " --- |" * len(names),
    ]
    lines += [
        f"| {role} ({avg_role[role]:.0f}) | {roles[role][0]} | " + " | ".join(str(a[role][0]) for a in after_roles) + " |"
        for role in roles if any(roles[role][0] != a[role][0] for a in after_roles) or role in short
    ]

    lines += [
        "",
        "## Every swap tested",
        "",
        "Each swap alone against the current deck, on the same shuffles. Win turn change is the average change "
        "in the turn the deck wins (negative is faster).",
        "",
        "| Out | In | Source | Win turn change | Result | Chosen |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    def mark(swap):
        tags = []
        for n, p in zip(names, pkgs):
            label = n.lower() if buy_pkg else "yes"
            if any(swap is k for k in p["kept"]):
                tags.append(label)
            elif any(swap is d for d in p["dropped"]):
                tags.append(f"dropped ({label})" if buy_pkg else "dropped")
        return ", ".join(tags)

    for s in sorted(pairs, key=lambda s: s.delta):
        lines.append(f"| {s.out} | {s.add} | {s.source} | {s.delta:+.2f} ± {2 * s.se:.2f} | {s.verdict} | {mark(s)} |")

    paired = {s.out for s in pairs}
    lines += [
        "",
        "## Cut candidates",
        "",
        f"Inclusion under {pct(cut_inclusion)} and synergy at or below {cut_synergy:+.2f}, or not on EDHREC's page. "
        f"Cards the plan file protects or names as goal pieces are never cut ({len(protected & deck_names)} in this deck).",
        "",
    ]
    cuts.sort(key=lambda c: (-base["dead_counts"].get(c[0], 0), c[1]["inclusion"] if c[1] else -1))
    for name, stats, cut_roles in cuts:
        dead = base["dead_counts"].get(name, 0) / base["games"]
        note = "" if name in paired else " (no available card fills its role or a short role)"
        lines.append(
            f"- {name}: {edh_text(stats)}; role {', '.join(sorted(cut_roles)) or 'none'}; dead in hand {pct(dead)}{note}"
        )
    if not cuts:
        lines.append("- none")
    if short:
        lines += ["", "Short roles (below the EDHREC average): " + ", ".join(role_text(r) for r in sorted(short)) + "."]

    for n, p in zip(names, pkgs):
        heading = "Proposed import list" if not buy_pkg else f"Import list: {n.lower()}"
        lines += [
            "",
            f"## {heading}",
            "",
            f"{sum(q for q, _ in p['final'].entries)} cards including the commander. Paste into Archidekt or Moxfield.",
            "",
            "```",
        ]
        lines += [f"{qty} {name}" for qty, name in p["final"].entries]
        lines.append("```")
    lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")

    metrics = {
        "deck": folder.parent.name,
        "version": int(version.group(1)) if version else None,
        "date": today,
        "layer": "proposal",
        "seed": args.seed,
        "runs": args.runs,
        "source": args.source,
        "swaps": [[s.out, s.add, s.source] for s in binder_pkg["kept"]],
        "tested": len(pairs),
        "win_mean": {"before": round(base["win_mean"], 3), "after": round(binder_pkg["result"]["win_mean"], 3)},
        "win_median": {"before": base["win"][1], "after": binder_pkg["result"]["win"][1]},
        "rules_bracket": {"before": before["bracket"]["bracket"], "after": binder_pkg["after"]["bracket"]["bracket"]},
    }
    if buy_pkg:
        metrics["with_buying"] = {
            "swaps": [[s.out, s.add, s.source] for s in buy_pkg["kept"]],
            "cost": round(buy_pkg["cost"], 2),
            "win_mean": round(buy_pkg["result"]["win_mean"], 3),
            "win_median": buy_pkg["result"]["win"][1],
            "rules_bracket": buy_pkg["after"]["bracket"]["bracket"],
        }
    with METRICS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(metrics) + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
