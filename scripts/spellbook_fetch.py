"""Commander Spellbook combo search and bracket flags, cached in spellbook_cache.json.

Data from Commander Spellbook (https://commanderspellbook.com). Its API drops
unknown card names silently, so callers must validate names first.
"""

import hashlib
import json
from pathlib import Path

from web import cached, request_json

BASE = "https://backend.commanderspellbook.com"
CACHE_PATH = Path(__file__).resolve().parent.parent / "spellbook_cache.json"
MAX_AGE_DAYS = 30
SECTIONS = ("included", "almostIncluded")


def _body(commanders, main):
    return {
        "commanders": [{"card": name} for name in commanders],
        "main": [{"card": name, "quantity": qty} for qty, name in main],
    }


def _key(kind, commanders, main):
    text = json.dumps([kind, sorted(commanders), sorted(main)])
    return f"{kind}:{hashlib.sha1(text.encode()).hexdigest()}"


def _variant(variant):
    return {
        "id": variant["id"],
        "cards": [use["card"]["name"] for use in variant["uses"]],
        "templates": [req["template"]["name"] for req in variant.get("requires", [])],
        "produces": [item["feature"]["name"] for item in variant["produces"]],
        "description": variant.get("description", ""),
        "mana_value_needed": variant.get("manaValueNeeded"),
    }


def find_combos(commanders, main, refresh=False):
    """{"included": [...], "almostIncluded": [...]} of trimmed combo variants."""

    def fetch():
        result = {section: [] for section in SECTIONS}
        url = f"{BASE}/find-my-combos"
        body = _body(commanders, main)
        while url:
            page = request_json(url, body)
            for section in SECTIONS:
                result[section].extend(_variant(v) for v in page["results"][section])
            url = page.get("next")
        return result

    return cached(CACHE_PATH, _key("combos", commanders, main), MAX_AGE_DAYS, fetch, refresh)


def estimate_bracket(commanders, main, refresh=False):
    """Spellbook's bracket letter plus the per-card and per-combo flags."""

    def fetch():
        data = request_json(f"{BASE}/estimate-bracket", _body(commanders, main))
        cards = [
            {
                "name": item["card"]["name"],
                "game_changer": item["gameChanger"],
                "mass_land_denial": item["massLandDenial"],
                "extra_turn": item["extraTurn"],
            }
            for item in data["cards"]
            if item["gameChanger"] or item["massLandDenial"] or item["extraTurn"]
        ]
        combos = [
            {
                **_variant(item["combo"]),
                "relevant": item["relevant"],
                "definitely_two_card": item["definitelyTwoCard"],
                "arguably_two_card": item["arguablyTwoCard"],
                "speed": item["speed"],
                "extra_turn": item["extraTurn"],
                "mass_land_denial": item["massLandDenial"],
                "lock": item["lock"],
            }
            for item in data["combos"]
        ]
        return {"letter": data["bracketTag"], "cards": cards, "combos": combos}

    return cached(CACHE_PATH, _key("bracket", commanders, main), MAX_AGE_DAYS, fetch, refresh)
