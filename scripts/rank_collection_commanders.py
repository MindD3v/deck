#!/usr/bin/env python3
"""Rank legendary creature commanders in a collection CSV by EDHREC deck count.

Reads ManaBox_Collection.csv (or --input), keeps rows whose type line includes
"Legendary Creature", looks up each name on json.edhrec.com, and writes
commander-edhrec-rankings.csv sorted by num_decks.

Usage (from the repo root):
    python3 scripts/rank_collection_commanders.py
    python3 scripts/rank_collection_commanders.py --input ManaBox_Collection.csv
"""

from __future__ import annotations

import csv
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT / "ManaBox_Collection.csv"
DEFAULT_OUTPUT = ROOT / "commander-edhrec-rankings.csv"
USER_AGENT = "DeckCollectionCommanderRanker/1.0 (local; edh deck tooling)"
EDHREC_DELAY_SEC = 0.35
SCRYFALL_DELAY_SEC = 0.1

OUTPUT_COLUMNS = [
    "rank",
    "name",
    "num_decks",
    "edhrec_rank",
    "color_identity",
    "quantity_owned",
    "type_line",
    "edhrec_url",
    "edhrec_status",
]


def slugify(name: str) -> str:
    """Build an EDHREC URL slug from a card name."""
    s = name.split(" // ")[0].strip()
    s = unicodedata.normalize("NFKD", s)
    s = s.encode("ascii", "ignore").decode("ascii")
    s = s.lower()
    s = re.sub(r"[''.]", "", s)
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s.strip())
    return s


def slug_variants(name: str) -> list[str]:
    """Return slug candidates for EDHREC lookup."""
    slugs = [slugify(name)]
    if " // " in name:
        slugs.append(slugify(name.split(" // ", 1)[1]))
        full = name.replace(" // ", "-")
        slugs.append(slugify(full))
    seen: set[str] = set()
    out: list[str] = []
    for slug in slugs:
        if slug and slug not in seen:
            seen.add(slug)
            out.append(slug)
    return out


def is_potential_commander(row: dict[str, str]) -> bool:
    type_line = row.get("Type_Line") or ""
    return "Legendary Creature" in type_line


def load_commanders(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    candidates: dict[str, dict] = {}
    for row in rows:
        if not is_potential_commander(row):
            continue
        name = row["Name"]
        qty = int(row.get("Quantity") or 0)
        if name not in candidates:
            candidates[name] = {
                "name": name,
                "color_identity": row.get("Color_Identity", ""),
                "type_line": row.get("Type_Line", ""),
                "scryfall_id": row.get("Scryfall ID", ""),
                "quantity_owned": qty,
            }
        else:
            candidates[name]["quantity_owned"] += qty

    return sorted(candidates.values(), key=lambda c: c["name"].lower())


def http_get_json(url: str) -> dict | None:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.load(resp)
    except urllib.error.HTTPError:
        return None
    except urllib.error.URLError:
        return None


def parse_edhrec(data: dict) -> tuple[int | None, int | None, str | None]:
    card = data.get("container", {}).get("json_dict", {}).get("card", {})
    num_decks = card.get("num_decks") or data.get("num_decks_avg")
    edhrec_rank = card.get("rank")
    slug = card.get("sanitized")
    return num_decks, edhrec_rank, slug


def fetch_edhrec(slugs: list[str]) -> tuple[int | None, int | None, str | None, str]:
    for slug in slugs:
        data = http_get_json(f"https://json.edhrec.com/pages/commanders/{slug}.json")
        time.sleep(EDHREC_DELAY_SEC)
        if not data:
            continue
        num_decks, edhrec_rank, resolved_slug = parse_edhrec(data)
        if num_decks is not None:
            return num_decks, edhrec_rank, resolved_slug or slug, "ok"
    return None, None, slugs[0] if slugs else "", "not_found"


def scryfall_name(scryfall_id: str) -> str | None:
    if not scryfall_id:
        return None
    data = http_get_json(f"https://api.scryfall.com/cards/{scryfall_id}")
    time.sleep(SCRYFALL_DELAY_SEC)
    if not data:
        return None
    return data.get("name")


def rank_commanders(commanders: list[dict]) -> list[dict]:
    results: list[dict] = []
    total = len(commanders)

    for i, cmd in enumerate(commanders, 1):
        name = cmd["name"]
        slugs = slug_variants(name)
        num_decks, edhrec_rank, slug, status = fetch_edhrec(slugs)

        if status != "ok" and cmd.get("scryfall_id"):
            scryfall_card_name = scryfall_name(cmd["scryfall_id"])
            if scryfall_card_name and scryfall_card_name != name:
                retry_slugs = slug_variants(scryfall_card_name)
                num_decks, edhrec_rank, slug, status = fetch_edhrec(retry_slugs)

        results.append(
            {
                "name": name,
                "num_decks": num_decks if num_decks is not None else "",
                "edhrec_rank": edhrec_rank if edhrec_rank is not None else "",
                "color_identity": cmd["color_identity"],
                "quantity_owned": cmd["quantity_owned"],
                "type_line": cmd["type_line"],
                "edhrec_url": f"https://edhrec.com/commanders/{slug}" if slug else "",
                "edhrec_status": status,
                "_sort_decks": num_decks if num_decks is not None else -1,
            }
        )
        if i % 20 == 0:
            print(f"Fetched {i}/{total}...", flush=True)

    results.sort(key=lambda r: (-r["_sort_decks"], r["name"].lower()))
    rank = 0
    for row in results:
        if row["_sort_decks"] >= 0:
            rank += 1
            row["rank"] = rank
        else:
            row["rank"] = ""
        del row["_sort_decks"]

    return results


def write_csv(rows: list[dict], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    commanders = load_commanders(args.input)
    print(f"Found {len(commanders)} unique legendary creature commanders")
    rows = rank_commanders(commanders)
    write_csv(rows, args.output)

    ok = sum(1 for r in rows if r["edhrec_status"] == "ok")
    print(f"EDHREC hits: {ok}/{len(rows)}")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
