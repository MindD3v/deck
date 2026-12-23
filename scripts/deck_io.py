"""Deck markdown parsing, Scryfall oracle lookup by name, per-name tags, ownership.

Tags follow the same order as enrich_collection.py: curated tags in
archive/Collection-enriched.csv, then manual_tags.json, then tagging_rules.py.
They are computed per card name, so cards that aren't owned get tags too.
"""

import csv
import json
import re
from dataclasses import dataclass
from pathlib import Path

from card_fields import objective_fields
from enrich_collection import load_curated_tags, load_manual_tags
from tagging_rules import derive_tags

ROOT = Path(__file__).resolve().parent.parent
SCRYFALL_CACHE = ROOT / "scryfall_cache.json"
COLLECTION = ROOT / "ManaBox_Collection.csv"


def front_name(name):
    return name.split(" // ")[0]


def load_oracle():
    """{name: newest Scryfall card}, also keyed by front face name."""
    cache = json.loads(SCRYFALL_CACHE.read_text(encoding="utf-8"))
    by_name = {}
    for card in cache.values():
        current = by_name.get(card["name"])
        if current is None or card.get("released_at", "") > current.get("released_at", ""):
            by_name[card["name"]] = card
    for name, card in list(by_name.items()):
        by_name.setdefault(front_name(name), card)
    return by_name


@dataclass
class Deck:
    title: str
    path: Path
    commanders: list  # one, or two partners
    entries: list  # [(quantity, name)], commanders included

    @property
    def commander(self):
        return self.commanders[0]

    @property
    def main(self):
        """The deck without its commanders, as [(quantity, name)]."""
        rows = []
        for qty, name in self.entries:
            if name in self.commanders:
                qty -= 1
            if qty:
                rows.append((qty, name))
        return rows


def parse_deck(path: Path, oracle):
    text = path.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    section = re.search(r"## Commander\s+(.*?)(?=\n## |\Z)", text, re.S)
    if not section or "**" not in section.group(1):
        raise SystemExit(f"{path} has no ## Commander **Name** line")
    block = re.search(r"## Import list.*?```(.*?)```", text, re.S)
    if not block:
        raise SystemExit(f"{path} has no ## Import list code block")
    entries = []
    for line in block.group(1).splitlines():
        match = re.match(r"^\s*(\d+)\s+(.+?)\s*$", line)
        if match:
            entries.append((int(match.group(1)), match.group(2)))

    names = {name for _, name in entries}
    bold = [name.strip() for name in re.findall(r"\*\*(.+?)\*\*", section.group(1).split("\n\n")[0])]
    commanders = [name for name in bold if name in names] or bold[:1]
    deck = Deck(title, path, commanders, entries)
    missing = [name for _, name in entries if name not in oracle]
    if missing:
        raise SystemExit("Missing from scryfall_cache.json: " + ", ".join(missing))
    if deck.commander not in names:
        raise SystemExit(f"{deck.commander} is not in the import list")
    total = sum(qty for qty, _ in entries)
    if total != 100:
        raise SystemExit(f"Import list totals {total}, expected 100")
    return deck


class Tagger:
    def __init__(self, oracle):
        self.oracle = oracle
        self.curated = load_curated_tags()
        self.manual = load_manual_tags()

    def tags(self, name):
        for source in (self.curated, self.manual):
            if name in source:
                return [t for t in source[name].split("; ") if t]
        fields = objective_fields(self.oracle[name])
        return derive_tags(fields["Effect"], fields["Type_Line"], fields["Keywords"])


def binder_copies():
    """{name: copies} of cards in binder rows (free to use)."""
    copies = {}
    with COLLECTION.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["Binder Type"] == "binder":
                copies[row["Name"]] = copies.get(row["Name"], 0) + int(row["Quantity"] or 1)
    return copies
