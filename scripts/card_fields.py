"""Derive objective enrichment columns from a Scryfall card payload.

Library module used by enrich_collection.py. Formatting was reverse-engineered
from Collection-enriched.csv so that re-deriving an already-enriched row
reproduces its existing values.

Columns: Effect, Type_Line, Card_Type, Card_Subtypes, CMC, Mana_Cost,
Color_Identity, Keywords.
"""

SUPERTYPES = {"Legendary", "Basic", "Snow", "World", "Ongoing", "Elite", "Host"}

# Reproduces 1498/1501 of the Card_Type values in Collection-enriched.csv.
TYPE_PRIORITY = [
    "Planeswalker",
    "Instant",
    "Sorcery",
    "Battle",
    "Artifact",
    "Creature",
    "Enchantment",
    "Land",
    "Kindred",
    "Token",
]

EM_DASH = "\u2014"


def _faces(card):
    return card.get("card_faces") or [card]


def _front_type_line(card):
    return (card.get("type_line") or "").split("//")[0]


def effect(card):
    faces = card.get("card_faces")
    if faces and any(f.get("oracle_text") for f in faces):
        return "\n".join(f.get("oracle_text", "") for f in faces)
    return card.get("oracle_text", "") or ""


def type_line(card):
    return card.get("type_line") or ""


def card_type(card):
    left = _front_type_line(card).split(EM_DASH)[0]
    words = [w for w in left.split() if w not in SUPERTYPES]
    for candidate in TYPE_PRIORITY:
        if candidate in words:
            return candidate
    return words[0] if words else ""


def card_subtypes(card):
    front = _front_type_line(card)
    if EM_DASH not in front:
        return ""
    return " ".join(front.split(EM_DASH)[1].split())


def cmc(card):
    value = card.get("cmc")
    return "" if value is None else str(value)


def mana_cost(card):
    cost = card.get("mana_cost")
    if cost:
        return cost
    costs = [f.get("mana_cost", "") for f in _faces(card)]
    present = [c for c in costs if c]
    return " // ".join(present) if present else ""


def color_identity(card):
    return ", ".join(card.get("color_identity") or [])


def keywords(card):
    return ", ".join(card.get("keywords") or [])


def objective_fields(card):
    """The eight columns that come straight from Scryfall."""
    return {
        "Effect": effect(card),
        "Type_Line": type_line(card),
        "Card_Type": card_type(card),
        "Card_Subtypes": card_subtypes(card),
        "CMC": cmc(card),
        "Mana_Cost": mana_cost(card),
        "Color_Identity": color_identity(card),
        "Keywords": keywords(card),
    }
