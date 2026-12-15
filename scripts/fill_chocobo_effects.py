#!/usr/bin/env python3
"""Add an Effect column of Scryfall oracle text to chocobo/chocobo-top-cards.csv.

One-off helper. Looks up cards by name via POST /cards/collection, then falls
back to GET /cards/named for misses. Writes in place.

Usage (from the repo root):
    python3 scripts/fill_chocobo_effects.py
"""

from __future__ import annotations

import csv
import io
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

SCRYFALL_COLLECTION = "https://api.scryfall.com/cards/collection"
USER_AGENT = "ChocoboDeckOracleFiller/1.0 (local; edh deck tooling)"
INPUT = Path(__file__).resolve().parent.parent / "chocobo" / "chocobo-top-cards.csv"


def oracle_from_card(card: dict) -> str:
    t = (card.get("oracle_text") or "").strip()
    if t:
        return t
    faces = card.get("card_faces") or []
    parts = []
    for f in faces:
        ft = (f.get("oracle_text") or "").strip()
        if ft:
            parts.append(ft)
    return "\n".join(parts)


def post_collection(identifiers: list[dict]) -> dict:
    body = json.dumps({"identifiers": identifiers}).encode("utf-8")
    req = urllib.request.Request(
        SCRYFALL_COLLECTION,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_named_exact(name: str) -> dict | None:
    from urllib.parse import quote

    url = "https://api.scryfall.com/cards/named?exact=" + quote(name)
    req = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError:
        return None


def main() -> None:
    rows: list[dict[str, str]] = []
    fieldnames: list[str] = []
    names: set[str] = set()

    with INPUT.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        for row in reader:
            rows.append(row)
            n = (row.get("Name") or "").strip()
            if n and n != "undefined":
                names.add(n)

    name_to_oracle: dict[str, str] = {}
    name_list = sorted(names)
    batch_size = 75

    for i in range(0, len(name_list), batch_size):
        chunk = name_list[i : i + batch_size]
        identifiers = [{"name": n} for n in chunk]
        data = post_collection(identifiers)
        time.sleep(0.12)
        for card in data.get("data") or []:
            cname = card.get("name") or ""
            name_to_oracle[cname] = oracle_from_card(card)

    missing = [n for n in name_list if n not in name_to_oracle]
    for n in missing:
        card = get_named_exact(n)
        time.sleep(0.1)
        if card:
            name_to_oracle[n] = oracle_from_card(card)
        else:
            name_to_oracle[n] = ""

    still_missing = [n for n in name_list if not name_to_oracle.get(n)]
    if still_missing:
        print("WARN: no oracle text for:", still_missing[:20], "...", len(still_missing))

    out_fields = fieldnames + ["Effect"]
    if "Effect" in fieldnames:
        out_fields = fieldnames

    buf = io.StringIO()
    writer = csv.DictWriter(
        buf,
        fieldnames=out_fields,
        quoting=csv.QUOTE_ALL,
        lineterminator="\n",
    )
    writer.writeheader()
    for row in rows:
        n = (row.get("Name") or "").strip()
        if not n or n == "undefined":
            eff = ""
        else:
            eff = name_to_oracle.get(n, "")
        out_row = {k: row.get(k, "") for k in fieldnames}
        out_row["Effect"] = eff
        writer.writerow({k: out_row.get(k, "") for k in out_fields})

    INPUT.write_text(buf.getvalue(), encoding="utf-8")
    print(f"Wrote {INPUT} with Effect column ({len(rows)} data rows).")


if __name__ == "__main__":
    main()
