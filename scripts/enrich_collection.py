#!/usr/bin/env python3
"""Enrich a ManaBox collection CSV with Scryfall data and functional tags.

Objective columns (Effect, Type_Line, Card_Type, Card_Subtypes, CMC, Mana_Cost,
Color_Identity, Keywords) are re-derived from Scryfall. Functional_Tags prefers
the curated value already recorded for that card name in the archived enriched
file, then a hand-assigned override in manual_tags.json, then the oracle-text
rules in tagging_rules.py.

Writes in place (keeping a .bak on first run) and a markdown diff report.

Usage (from the repo root):
    python3 scripts/enrich_collection.py
    python3 scripts/enrich_collection.py --dry-run
    python3 scripts/enrich_collection.py --collection path/to/export.csv
"""

import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

from card_fields import objective_fields
from scryfall_fetch import fetch_cards
from tagging_rules import VOCABULARY, derive_tags, format_tags

ROOT = Path(__file__).resolve().parent.parent
COLLECTION = ROOT / "ManaBox_Collection.csv"
CURATED = ROOT / "archive" / "Collection-enriched.csv"
MANUAL_TAGS = ROOT / "manual_tags.json"
DIFF_REPORT = ROOT / "enrichment-diff.md"

BASE_COLUMNS = [
    "Binder Name", "Binder Type", "Name", "Set code", "Set name",
    "Collector number", "Foil", "Rarity", "Quantity", "ManaBox ID",
    "Scryfall ID", "Purchase price", "Misprint", "Altered", "Signed",
    "Condition", "Language", "Proxy", "Purchase price currency", "Added",
]
ENRICHED_COLUMNS = [
    "Effect", "Type_Line", "Card_Type", "Card_Subtypes", "Functional_Tags",
    "CMC", "Mana_Cost", "Color_Identity", "Keywords",
]
OUTPUT_COLUMNS = BASE_COLUMNS + ENRICHED_COLUMNS

_ORDER = {tag: i for i, tag in enumerate(VOCABULARY)}


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load_curated_tags(path=CURATED):
    """Map card name -> curated Functional_Tags string."""
    if not Path(path).exists():
        return {}
    tags = {}
    for row in read_csv(path):
        tags.setdefault(row["Name"], row.get("Functional_Tags", ""))
    return tags


def load_manual_tags(path=MANUAL_TAGS):
    path = Path(path)
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    return {
        name: format_tags(sorted(tags, key=lambda t: _ORDER.get(t, 99)))
        for name, tags in data.items()
        if not name.startswith("_")
    }


def build_rows(collection, cards, curated, manual):
    rows = []
    sources = {"curated": 0, "manual": 0, "rules": 0, "none": 0}
    for row in collection:
        card = cards[row["Scryfall ID"]]
        enriched = dict(row)
        fields = objective_fields(card)
        enriched.update(fields)

        name = row["Name"]
        if name in curated:
            enriched["Functional_Tags"] = curated[name]
            sources["curated"] += 1
        elif name in manual:
            enriched["Functional_Tags"] = manual[name]
            sources["manual"] += 1
        else:
            tags = derive_tags(
                fields["Effect"], fields["Type_Line"], fields["Keywords"]
            )
            enriched["Functional_Tags"] = format_tags(tags)
            sources["rules" if tags else "none"] += 1
        rows.append(enriched)
    return rows, sources


def verify(original, rows):
    """Fail loudly rather than write a corrupted collection."""
    assert len(rows) == len(original), (
        f"row count changed: {len(original)} -> {len(rows)}"
    )
    for before, after in zip(original, rows):
        for column in BASE_COLUMNS:
            assert before[column] == after[column], (
                f"base column {column!r} changed for {before['Name']!r}"
            )
    for row in rows:
        assert set(row) == set(OUTPUT_COLUMNS), "unexpected column set"

    by_name = {}
    for row in rows:
        previous = by_name.setdefault(row["Name"], row["Functional_Tags"])
        assert previous == row["Functional_Tags"], (
            f"conflicting tags for {row['Name']!r}"
        )

    known = set(VOCABULARY)
    for row in rows:
        for tag in (t.strip() for t in row["Functional_Tags"].split(";")):
            assert not tag or tag in known, f"unknown tag {tag!r}"


def write_diff_report(rows, sources, path=DIFF_REPORT):
    curated_rows = {}
    if CURATED.exists():
        for row in read_csv(CURATED):
            curated_rows.setdefault(row["Scryfall ID"], row)

    changes = {column: [] for column in ENRICHED_COLUMNS if column != "Functional_Tags"}
    for row in rows:
        before = curated_rows.get(row["Scryfall ID"])
        if not before:
            continue
        for column in changes:
            old = (before.get(column) or "").strip()
            new = (row[column] or "").strip()
            if old != new:
                changes[column].append((row["Name"], old, new))

    tagged = sum(1 for r in rows if r["Functional_Tags"])
    lines = [
        "# Enrichment report",
        "",
        f"- Rows written: {len(rows)}",
        f"- Rows with at least one functional tag: {tagged} "
        f"({tagged / len(rows):.0%})",
        "",
        "## Functional_Tags source",
        "",
        "| Source | Rows |",
        "| --- | --- |",
        f"| Carried over from {CURATED.name} | {sources['curated']} |",
        f"| Hand-assigned in {MANUAL_TAGS.name} | {sources['manual']} |",
        f"| Derived by oracle-text rules | {sources['rules']} |",
        f"| No tags (lands, vanilla creatures) | {sources['none']} |",
        "",
        "## Objective columns re-derived from Scryfall",
        "",
        "Values below differ from the previous enriched file. Scryfall is the "
        "source of truth, so these are corrections and additions.",
        "",
    ]
    for column, entries in changes.items():
        seen = set()
        unique = []
        for name, old, new in entries:
            key = (name, old, new)
            if key in seen:
                continue
            seen.add(key)
            unique.append(key)
        lines.append(f"### {column} ({len(unique)} changed)")
        lines.append("")
        if not unique:
            lines.append("No changes.")
            lines.append("")
            continue
        lines.append("| Card | Was | Now |")
        lines.append("| --- | --- | --- |")
        for name, old, new in unique[:60]:
            fmt = lambda s: (s.replace("|", "\\|").replace("\n", " / ")[:110]
                             or "(empty)")
            lines.append(f"| {name} | {fmt(old)} | {fmt(new)} |")
        if len(unique) > 60:
            lines.append(f"| ... | {len(unique) - 60} more | |")
        lines.append("")

    Path(path).write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collection", type=Path, default=COLLECTION)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    collection = read_csv(args.collection)
    ids = [row["Scryfall ID"] for row in collection]
    cards, not_found = fetch_cards(ids)
    if not_found:
        print(f"ERROR: Scryfall could not resolve {len(not_found)} ids:",
              file=sys.stderr)
        for card_id in not_found[:10]:
            print(f"  {card_id}", file=sys.stderr)
        return 1

    curated = load_curated_tags()
    manual = load_manual_tags()
    rows, sources = build_rows(collection, cards, curated, manual)
    verify(collection, rows)

    print(f"rows {len(rows)}  cards {len(cards)}")
    print(f"tags: {sources['curated']} carried over, {sources['manual']} manual, "
          f"{sources['rules']} by rules, {sources['none']} untagged")

    if args.dry_run:
        print("dry run: nothing written")
        return 0

    backup = Path(str(args.collection) + ".bak")
    if not backup.exists():
        shutil.copy2(args.collection, backup)
        print(f"backed up original to {backup}")

    with args.collection.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {args.collection}")

    write_diff_report(rows, sources)
    print(f"wrote {DIFF_REPORT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
