#!/usr/bin/env python3
"""Score tagging_rules.derive_tags against the hand-tagged archive CSV.

Prints precision, recall, and F1 for the whole vocabulary, or misses and
false hits for a single tag. Ground truth is archive/Collection-enriched.csv.

Usage (from the repo root):
    python3 scripts/calibrate_tags.py
    python3 scripts/calibrate_tags.py removal
"""

import collections
import csv
import sys
from pathlib import Path

from tagging_rules import derive_tags

ROOT = Path(__file__).resolve().parent.parent
GROUND_TRUTH = ROOT / "archive" / "Collection-enriched.csv"


def load_ground_truth(path=GROUND_TRUTH):
    seen = set()
    cards = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["Name"] in seen:
                continue
            seen.add(row["Name"])
            cards.append(row)
    return cards


def score(cards):
    per_tag = collections.defaultdict(lambda: [0, 0, 0])
    misses = collections.defaultdict(list)
    false_hits = collections.defaultdict(list)
    for row in cards:
        expected = {t.strip() for t in (row["Functional_Tags"] or "").split(";") if t.strip()}
        got = set(derive_tags(row["Effect"], row["Type_Line"], row["Keywords"]))
        for tag in got & expected:
            per_tag[tag][0] += 1
        for tag in got - expected:
            per_tag[tag][1] += 1
            false_hits[tag].append(row)
        for tag in expected - got:
            per_tag[tag][2] += 1
            misses[tag].append(row)
    return per_tag, misses, false_hits


def main():
    cards = load_ground_truth()
    per_tag, misses, false_hits = score(cards)
    tp = sum(v[0] for v in per_tag.values())
    fp = sum(v[1] for v in per_tag.values())
    fn = sum(v[2] for v in per_tag.values())
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

    if len(sys.argv) > 1:
        tag = sys.argv[1]
        print(f"=== {tag}: {len(misses[tag])} misses ===")
        for row in misses[tag][:25]:
            print(f"  {row['Name'][:40]:42} | {row['Type_Line'][:30]:32} | "
                  f"{(row['Effect'] or '')[:110]!r}")
        print(f"\n=== {tag}: {len(false_hits[tag])} false hits ===")
        for row in false_hits[tag][:25]:
            print(f"  {row['Name'][:40]:42} | want {row['Functional_Tags'][:34]:36} | "
                  f"{(row['Effect'] or '')[:90]!r}")
        return

    print(f"cards {len(cards)}  precision {precision:.3f}  recall {recall:.3f}  "
          f"F1 {f1:.3f}  (tp {tp} fp {fp} fn {fn})")
    print(f"{'tag':22}{'tp':>5}{'fp':>5}{'fn':>5}{'prec':>7}{'rec':>7}")
    for tag, (a, b, c) in sorted(per_tag.items(), key=lambda x: -(x[1][1] + x[1][2])):
        p = a / (a + b) if a + b else 0
        r = a / (a + c) if a + c else 0
        print(f"{tag:22}{a:5}{b:5}{c:5}{p:7.2f}{r:7.2f}")


if __name__ == "__main__":
    main()
