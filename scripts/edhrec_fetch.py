"""EDHREC commander data from its unofficial JSON pages, cached in edhrec_cache.json.

json.edhrec.com is what edhrec.com's own pages read. It is undocumented and may
change. Bracket pages still use the pre-December-2026 brackets: upgraded (old 3)
and optimized (old 4).
"""

import re
import unicodedata
import urllib.error
from pathlib import Path

from web import cached, request_json

BASE = "https://json.edhrec.com/pages"
CACHE_PATH = Path(__file__).resolve().parent.parent / "edhrec_cache.json"
MAX_AGE_DAYS = 30


def slug(name):
    """EDHREC page slug; a list of partner commanders joins their slugs."""
    if isinstance(name, list):
        return "-".join(slug(n) for n in name)
    front = name.split(" // ")[0]
    text = unicodedata.normalize("NFKD", front).encode("ascii", "ignore").decode().lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    return re.sub(r"[\s-]+", "-", text).strip("-")


def _page(path):
    data = request_json(f"{BASE}/{path}.json")
    if "redirect" in data:
        data = request_json(f"{BASE}{data['redirect']}.json")
    return data


def _suffix(bracket):
    return f"/{bracket}" if bracket else ""


def commander_cards(commander, bracket=None, refresh=False):
    """{"num_decks": N, "cards": {front name: {num_decks, potential_decks, synergy, lift}}}."""
    path = f"commanders/{slug(commander)}{_suffix(bracket)}"

    def fetch():
        page = _page(path)
        data = page["container"]["json_dict"]
        cards = {}
        for cardlist in data["cardlists"]:
            for view in cardlist["cardviews"]:
                cards[view["name"]] = {
                    "num_decks": view.get("num_decks") or 0,
                    "potential_decks": view.get("potential_decks") or 0,
                    "synergy": view.get("synergy") or 0.0,
                    "lift": view.get("lift"),
                }
        return {"num_decks": data["card"].get("num_decks"), "cards": cards}

    return cached(CACHE_PATH, path, MAX_AGE_DAYS, fetch, refresh)


def average_deck(commander, bracket=None, refresh=False):
    """[[name, quantity], ...] for EDHREC's average deck, commander excluded."""
    path = f"average-decks/{slug(commander)}{_suffix(bracket)}"

    def fetch():
        page = _page(path)
        return [entry for group in page["deck"]["cards"].values() for entry in group]

    return cached(CACHE_PATH, path, MAX_AGE_DAYS, fetch, refresh)


def combined_cards(commander, brackets, refresh=False):
    """Pool several bracket pages into one card table.

    Returns (pages used, decks counted, {front name: {inclusion, synergy, lift}}).
    Inclusion is pooled num_decks / potential_decks; synergy and lift are
    averaged weighted by potential_decks. Falls back to the all-brackets page
    when a bracket page is missing.
    """
    pages = []
    for bracket in brackets:
        try:
            pages.append((bracket, commander_cards(commander, bracket, refresh)))
        except urllib.error.HTTPError:
            pass
    if not pages:
        pages = [("all brackets", commander_cards(commander, None, refresh))]

    pooled = {}
    for _, page in pages:
        for name, stats in page["cards"].items():
            row = pooled.setdefault(name, {"num": 0, "potential": 0, "synergy": 0.0, "lift": 0.0})
            weight = stats["potential_decks"]
            row["num"] += stats["num_decks"]
            row["potential"] += weight
            row["synergy"] += stats["synergy"] * weight
            row["lift"] += (stats["lift"] or 0.0) * weight

    cards = {}
    for name, row in pooled.items():
        if not row["potential"]:
            continue
        cards[name] = {
            "inclusion": row["num"] / row["potential"],
            "synergy": row["synergy"] / row["potential"],
            "lift": row["lift"] / row["potential"],
        }
    decks = sum(page["num_decks"] or 0 for _, page in pages)
    return [label for label, _ in pages], decks, cards
