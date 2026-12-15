#!/usr/bin/env python3
"""Add an Effect column of Scryfall oracle text to Iroh storm v4 top-cards.csv.

One-off helper for iroh-grand-lotus/iroh-grand-lotus-storm-v4/top-cards.csv.
Card rows get oracle text; blank or "undefined" name rows get an empty Effect.

Usage (from the repo root):
    python3 scripts/add_effect_column.py
"""

import csv
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "iroh-grand-lotus" / "iroh-grand-lotus-storm-v4" / "top-cards.csv"
DELAY_SEC = 0.12  # ~8 req/s to stay under Scryfall's rate limit
USER_AGENT = "IrohDeckDoc/1.0 (local; edh deck tooling)"


def fetch_oracle_text(card_name):
    """Fetch oracle_text from Scryfall. Try exact then fuzzy. Returns a single line."""

    def get(url):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode())

    name_encoded = urllib.parse.quote(card_name)
    try:
        data = get(f"https://api.scryfall.com/cards/named?exact={name_encoded}")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            try:
                data = get(f"https://api.scryfall.com/cards/named?fuzzy={name_encoded}")
            except Exception:
                return ""
        else:
            return ""
    except Exception:
        return ""

    text = data.get("oracle_text")
    if text:
        return " ".join(text.split())
    return data.get("type_line", "")


def main():
    rows = []
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        if "Effect" not in fieldnames:
            fieldnames.append("Effect")
        for row in reader:
            rows.append(row)

    effect_cache = {}
    for row in rows:
        name = (row.get("Name") or "").strip()
        if name == "undefined" or not name:
            row["Effect"] = ""
            continue
        if name not in effect_cache:
            effect_cache[name] = fetch_oracle_text(name)
            time.sleep(DELAY_SEC)
        row["Effect"] = effect_cache[name]

    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Updated {CSV_PATH}: added Effect column, fetched {len(effect_cache)} unique cards.")
    missing = [n for n, e in effect_cache.items() if not e]
    if missing:
        print(f"Missing effect for: {missing[:10]}{'...' if len(missing) > 10 else ''}")


if __name__ == "__main__":
    main()
