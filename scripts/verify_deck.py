#!/usr/bin/env python3
"""Validate a Boros Hobbit EDH decklist markdown against the ManaBox collection.

Checks 100-card size, Boros color identity, singleton (except basics),
Bracket 3 Game Changer and mass-land-denial limits, ownership vs buy list,
and that the import-list blocks match the written decklist.

Ownership is binder-only: cards that exist only in Binder Type = deck count as
unowned and must appear on the buy list.

Usage (from the repo root):
    python3 scripts/verify_deck.py
    python3 scripts/verify_deck.py path/to/deck.md
"""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DECK_PATH = ROOT / "hobbit-edh" / "giott-king-of-the-dwarves.md"
DECK_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DECK_PATH
COLLECTION_PATH = ROOT / "ManaBox_Collection.csv"
# Annotations like *(buy)*, *(new)*, or *(Game Changer)* follow the card name.
ANNOTATION = r"\s*\*\([^)]*\)\*\s*"
BOROS = {"R", "W"}
BASICS = {"Mountain", "Plains", "Island", "Swamp", "Forest"}

# https://mtgcommander.net/index.php/game-changers/ plus the Feb 9 2026 update.
GAME_CHANGERS = {
    "Ancient Tomb", "Aura Shards", "Bolas's Citadel", "Chrome Mox", "Coalition Victory",
    "Crop Rotation", "Cyclonic Rift", "Deflecting Swat", "Demonic Tutor", "Drannith Magistrate",
    "Enlightened Tutor", "Expropriate", "Farewell", "Fierce Guardianship", "Force of Will",
    "Gaea's Cradle", "Gamble", "Gifts Ungiven", "Glacial Chasm", "Grand Arbiter Augustin IV",
    "Grim Monolith", "Humility", "Imperial Seal", "Intuition", "Jeska's Will", "Jin-Gitaxias, Core Augur",
    "Kinnan, Bonder Prodigy", "Lion's Eye Diamond", "Mana Vault", "Mishra's Workshop", "Mox Diamond",
    "Mystical Tutor", "Narset, Parter of Veils", "Natural Order", "Necropotence", "Notion Thief",
    "Opposition Agent", "Orcish Bowmasters", "Panoptic Mirror", "Rhystic Study", "Serra's Sanctum",
    "Seedborn Muse", "Smothering Tithe", "Sneak Attack", "Survival of the Fittest", "Sway of the Stars",
    "Tergrid, God of Fright", "Thassa's Oracle", "The One Ring", "The Tabernacle at Pendrell Vale",
    "Trouble in Pairs", "Underworld Breach", "Urza, Lord High Artificer", "Vampiric Tutor",
    "Vorinclex, Voice of Hunger", "Winota, Joiner of Forces", "Yuriko, the Tiger's Shadow",
}

# Mass land denial is banned in Bracket 3.
MASS_LAND_DENIAL = {"Armageddon", "Ravages of War", "Jokulhaups", "Obliterate", "Catastrophe"}


def load_collection():
    """Map card name -> row using binder copies only (deck binders do not count)."""
    by_name = {}
    with open(COLLECTION_PATH, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row.get("Binder Type", "").lower() != "binder":
                continue
            by_name.setdefault(row["Name"], row)
    return by_name


def parse_deck():
    """Pull bullet entries from the Decklist section, with quantities for basics."""
    text = open(DECK_PATH, encoding="utf-8").read()
    body = text.split("## Decklist (100)")[1].split("## Buy list")[0]

    entries = []
    for line in body.splitlines():
        match = re.match(r"^- (.+)$", line.strip())
        if not match:
            continue
        name = match.group(1)
        name = re.sub(ANNOTATION, "", name).strip()
        name = re.split(r"\s*—\s*", name, maxsplit=1)[0].strip()
        qty_match = re.match(r"^(\d+) (.+)$", name)
        if qty_match:
            entries.append((int(qty_match.group(1)), qty_match.group(2)))
        else:
            entries.append((1, name))
    return entries


def parse_lands_section():
    """The heading carries its own count, so locate it by pattern."""
    text = open(DECK_PATH, encoding="utf-8").read()
    heading = re.search(r"^### Lands \(\d+\)$", text, re.M)
    if heading is None:
        raise SystemExit("could not find a '### Lands (N)' heading")
    body = text[heading.end() :].split("## Buy list")[0]
    entries = []
    for line in body.splitlines():
        match = re.match(r"^- (.+)$", line.strip())
        if not match:
            continue
        name = match.group(1)
        name = re.sub(ANNOTATION, "", name).strip()
        name = re.split(r"\s*—\s*", name, maxsplit=1)[0].strip()
        qty_match = re.match(r"^(\d+) (.+)$", name)
        entries.append(
            (qty_match.group(2), int(qty_match.group(1))) if qty_match else (name, 1)
        )
    return entries


def parse_import_block(heading):
    text = open(DECK_PATH, encoding="utf-8").read()
    block = text.split(heading)[1].split("```")[1]
    entries = []
    for line in block.strip().splitlines():
        qty, name = line.split(" ", 1)
        entries.append((int(qty), name.strip()))
    return entries


def parse_buy_list():
    text = open(DECK_PATH, encoding="utf-8").read()
    match = re.search(r"^## Buy list \(\d+ cards\)$", text, re.M)
    if match is None:
        raise SystemExit("could not find a '## Buy list (N cards)' heading")
    rest = text[match.end() :]
    end = re.search(r"^## Upgrade", rest, re.M)
    if end is None:
        raise SystemExit("could not find a '## Upgrade' section after the buy list")
    body = rest[: end.start()]
    return {
        row.split("|")[1].strip()
        for row in body.splitlines()
        if row.startswith("|") and "---" not in row and "Why" not in row
    }


def main():
    collection = load_collection()
    deck = parse_deck()
    buy_list = parse_buy_list()
    problems = []

    total = sum(qty for qty, _ in deck)
    if total != 100:
        problems.append(f"deck size is {total}, expected 100")

    seen = {}
    for qty, name in deck:
        seen[name] = seen.get(name, 0) + qty

    for name, qty in seen.items():
        if qty > 1 and name not in BASICS:
            problems.append(f"illegal duplicate: {name} x{qty}")

    not_owned = []
    for name in seen:
        if name in BASICS:
            continue
        row = collection.get(name)
        if row is None:
            not_owned.append(name)
            continue
        identity = {c.strip() for c in (row["Color_Identity"] or "").split(",") if c.strip()}
        if not identity <= BOROS:
            problems.append(f"color identity violation: {name} ({sorted(identity)})")

    unowned_not_on_buy_list = sorted(set(not_owned) - buy_list)
    if unowned_not_on_buy_list:
        problems.append(f"not owned and not on buy list: {unowned_not_on_buy_list}")

    unused_buys = sorted(buy_list - set(seen))
    if unused_buys:
        problems.append(f"on buy list but not in the deck: {unused_buys}")

    imported = parse_import_block("## Import list")
    import_counts = {}
    for qty, name in imported:
        import_counts[name] = import_counts.get(name, 0) + qty
    if import_counts != seen:
        missing = sorted(set(seen) - set(import_counts))
        extra = sorted(set(import_counts) - set(seen))
        if missing:
            problems.append(f"in decklist but missing from import list: {missing}")
        if extra:
            problems.append(f"in import list but not in the decklist: {extra}")
        for name in sorted(set(seen) & set(import_counts)):
            if seen[name] != import_counts[name]:
                problems.append(
                    f"quantity mismatch for {name}: decklist {seen[name]}, import {import_counts[name]}"
                )

    import_buys = {name for _, name in parse_import_block("### Buy list only")}
    if import_buys != buy_list:
        problems.append(
            f"buy-list import block does not match the buy list table: "
            f"{sorted(import_buys ^ buy_list)}"
        )

    changers = sorted(set(seen) & GAME_CHANGERS)
    if len(changers) > 3:
        problems.append(f"{len(changers)} Game Changers, Bracket 3 allows 3: {changers}")

    banned = sorted(set(seen) & MASS_LAND_DENIAL)
    if banned:
        problems.append(f"mass land denial not allowed in Bracket 3: {banned}")

    lands = sum(qty for _, qty in parse_lands_section())

    print(f"Deck size:        {total}")
    print(f"Unique cards:     {len(seen)}")
    print(f"Lands:            {lands}")
    print(f"Owned (binder):   {total - len(not_owned)}")
    print(f"To buy:           {len(not_owned)} -> {sorted(not_owned)}")
    print(f"Game Changers:    {len(changers)} of 3 -> {changers}")
    matches = "matches decklist" if import_counts == seen else "DOES NOT match decklist"
    print(f"Import list:      {sum(q for q, _ in imported)} cards, {matches}")

    if problems:
        print("\nFAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("\nPASS: 100 cards, Boros-legal, singleton, Bracket 3 compliant.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
