"""Batched Scryfall lookups for collection enrichment, cached to disk.

Used by enrich_collection.py. Cards are fetched via POST /cards/collection in
batches of 75 and stored in scryfall_cache.json at the repo root so later runs
only request missing IDs.

Scryfall asks for 50–100ms between requests; this module waits 100ms.
"""

import json
import os
import time
import urllib.request
from pathlib import Path

from web import cached, request_json

API_URL = "https://api.scryfall.com/cards/collection"
CACHE_PATH = Path(__file__).resolve().parent.parent / "scryfall_cache.json"
BATCH_SIZE = 75
REQUEST_DELAY = 0.1


def _post(identifiers):
    body = json.dumps({"identifiers": identifiers}).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "deck-collection-enrich/1.0",
        },
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)


def load_cache(path=CACHE_PATH):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    return {}


def save_cache(cache, path=CACHE_PATH):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(cache, handle)


def fetch_cards(scryfall_ids, path=CACHE_PATH, verbose=True):
    """Return {scryfall_id: card_json} for every id, fetching only what's missing.

    Also returns the list of ids Scryfall could not resolve.
    """
    cache = load_cache(path)
    wanted = list(dict.fromkeys(scryfall_ids))
    missing = [i for i in wanted if i not in cache]
    not_found = []

    if verbose and missing:
        batches = (len(missing) + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"Fetching {len(missing)} cards from Scryfall in {batches} batches...")

    for start in range(0, len(missing), BATCH_SIZE):
        batch = missing[start : start + BATCH_SIZE]
        payload = _post([{"id": card_id} for card_id in batch])
        for card in payload.get("data", []):
            cache[card["id"]] = card
        for entry in payload.get("not_found", []):
            not_found.append(entry.get("id"))
        if verbose:
            done = min(start + BATCH_SIZE, len(missing))
            print(f"  {done}/{len(missing)}")
        time.sleep(REQUEST_DELAY)

    if missing:
        save_cache(cache, path)

    # A cached id can still be absent if a previous run failed to resolve it.
    still_missing = [i for i in wanted if i not in cache and i not in not_found]
    not_found.extend(still_missing)

    return {i: cache[i] for i in wanted if i in cache}, not_found


NAMED_DELAY = 0.5
GAME_CHANGERS_PATH = CACHE_PATH.parent / "gamechangers.json"
GAME_CHANGERS_MAX_AGE_DAYS = 7


def fetch_by_names(names, path=CACHE_PATH):
    """Add cards to the cache by exact name (front face for double-faced cards).

    Returns the names Scryfall could not resolve.
    """
    cache = load_cache(path)
    known = set()
    for card in cache.values():
        known.add(card["name"])
        known.add(card["name"].split(" // ")[0])
    missing = [n for n in dict.fromkeys(names) if n not in known]
    not_found = []
    for start in range(0, len(missing), BATCH_SIZE):
        batch = missing[start : start + BATCH_SIZE]
        payload = _post([{"name": name.split(" // ")[0]} for name in batch])
        for card in payload.get("data", []):
            cache[card["id"]] = card
        not_found.extend(entry.get("name") for entry in payload.get("not_found", []))
        time.sleep(NAMED_DELAY)
    if missing:
        save_cache(cache, path)
    return not_found


def game_changers(refresh=False):
    """Current Game Changer names from Scryfall's is:gamechanger search, cached weekly."""

    def fetch():
        names = []
        url = "https://api.scryfall.com/cards/search?q=is%3Agamechanger&unique=cards"
        while url:
            page = request_json(url)
            names.extend(card["name"] for card in page["data"])
            url = page.get("next_page") if page.get("has_more") else None
            time.sleep(NAMED_DELAY)
        return sorted(names)

    return cached(GAME_CHANGERS_PATH, "is:gamechanger", GAME_CHANGERS_MAX_AGE_DAYS, fetch, refresh)
