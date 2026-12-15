"""Derive Functional_Tags from oracle text, type line, and keywords.

Library module used by enrich_collection.py. The tag vocabulary and wording
conventions come from Collection-enriched.csv; calibrate_tags.py scores any
change here against those hand-tagged cards.

Usage:
    from tagging_rules import derive_tags, format_tags
    tags = derive_tags(effect, type_line, keywords)
"""

import re

VOCABULARY = [
    "artifact-removal",
    "blink",
    "board-wipe",
    "combat-trick",
    "counterspell",
    "discard",
    "draw",
    "enchantment-removal",
    "extra-combat",
    "fog",
    "graveyard-hate",
    "group-slug",
    "land-ramp",
    "lifegain",
    "mana-dork",
    "mana-rock",
    "mass-reanimation",
    "mill",
    "protection",
    "ramp",
    "reanimation",
    "recursion",
    "removal",
    "sacrifice-outlet",
    "token-generator",
    "tutor",
    "wheel",
]

# Emitted in the order the source file used: alphabetical.
_ORDER = {tag: i for i, tag in enumerate(VOCABULARY)}


REMINDER_TEXT = re.compile(r"\([^)]*\)")


def _compile(patterns):
    return [re.compile(p) for p in patterns]


REMOVAL = _compile([
    r"\b(destroy|exile)\b[^.]{0,60}?\btarget\b[^.]{0,60}?"
    r"\b(creature|permanent|planeswalker|battle|token|vehicle|artifact or creature|creature or planeswalker)s?\b",
    r"\b(destroy|exile)\b[^.]{0,40}?\b(each|another target|up to \w+ target)\b[^.]{0,40}?\b(creature|permanent)s?\b",
    r"deals? (\d+|x) damage to (target|any target|any other target|up to \w+ target|each target)",
    r"deals? damage (equal to[^.]{0,60})? ?to (target|any target|any other target|each other creature)",
    r"deals? (\d+|x) damage to each (other )?creature",
    r"target creature (gets|gains) -[\dx]+/-[\dx]+",
    r"\bdestroy target land\b",
    r"(destroy|exile) target (artifact|enchantment|nonland permanent)",
    r"\btarget (player|opponent) sacrifices\b",
    r"\bfights? (target|another target|up to)\b",
    r"\bfight target\b",
    r"put target (creature|permanent|nonland permanent)[^.]{0,50}(on top|into (its|their) owner)",
    r"return target (creature|nonland permanent|artifact|enchantment)[^.]{0,40}to (its|their) owner",
    r"target (creature|player) loses all abilities",
    r"exile target (attacking|blocking|tapped|nonland)",
    r"target (player|opponent) sacrifices (a|an|another|two) creature",
])

BOARD_WIPE = _compile([
    r"\b(destroy|exile) all\b",
    r"\bdestroy each\b",
    r"\ball (other )?creatures? (get|gets) -[\dx]+/-[\dx]+",
    r"deals? (\d+|x) damage to each (other )?creature",
    r"each player sacrifices (all|[^.]{0,30}creature)",
    r"\bdestroy the rest\b",
    r"all creatures? (are|get) destroyed",
    r"each creature[^.]{0,30}(destroy|sacrifice)",
    r"\bexile each\b",
])

DRAW = _compile([
    r"\bdraws? (a|one|two|three|four|five|six|seven|x|that many|\w+) cards?\b",
    r"\bdraws? cards? equal\b",
    r"\bdraw a card\b",
])

TOKEN = _compile([
    r"\bcreates?\b[^.]{0,120}?\btokens?\b",
    r"\bcreate that many\b",
    r"\bputs? [^.]{0,40}token[^.]{0,40}onto the battlefield",
])

LIFEGAIN = _compile([
    r"\bgains? \d+ life\b",
    r"\bgains? life equal\b",
    r"\bgain (that much|x) life\b",
    r"\byou gain \w+ life\b",
    r"\bgains? \d+ life for each\b",
])

# Cost reduction is deliberately absent: the source file does not treat
# "costs {1} less to cast" as ramp.
RAMP_MANA = _compile([
    r"\badd \{[wubrgc]",
    r"\{t\}[^:.]{0,40}: add \{",
    r"\{t\}[^:.]{0,40}: add (one|two|three|that much|\w+) mana",
    r"\badd (one|two|three|four|x) mana\b",
    r"\btreasure tokens?\b",
    r"\blands? you control[^.]{0,40}add an additional\b",
    r"\bwhenever you tap[^.]{0,40}for mana[^.]{0,40}add\b",
    r"\bdouble the (amount|mana)\b",
])

LAND_RAMP = _compile([
    r"search your library for (a|an|up to \w+|two|three)[^.]{0,60}land[^.]{0,80}battlefield",
    r"search your library for (a|an|up to \w+|two|three)[^.]{0,40}land card",
    r"search your library for (a|an|up to \w+|two|three)[^.]{0,30}"
    r"(forest|island|swamp|mountain|plains)[^.]{0,80}battlefield",
    r"put (a|an|up to \w+|two|three)[^.]{0,40}land[^.]{0,40}onto the battlefield",
    r"you may put a land card from your hand onto the battlefield",
    r"play an additional land",
])

SAC_OUTLET = _compile([
    r"sacrifice (a|an|another|one or more|x|two|this|that)\b[^.:]{0,50}:",
    r"sacrifice (a|an|another) (creature|permanent|artifact|enchantment|land|token)\b",
    r"you may sacrifice\b",
    r"\bsacrifice another\b",
    r"whenever you sacrifice\b",
    r"sacrifice (a|an|another)[^.]{0,30}(creature|artifact|permanent)[^.]{0,30},",
    r"as an additional cost to cast this spell, sacrifice\b",
])

MILL = _compile([
    r"\bmills? (a|one|two|three|four|five|six|seven|x|that many|\w+) cards?\b",
    r"\bmills? that many\b",
    r"puts? the top \w+ cards? of [^.]{0,40}library into [^.]{0,40}graveyard",
    r"\beach opponent mills\b",
    r"\bmill \w+\b",
    r"\bsurveil \w+\b",
    r"exile the top (card|\w+ cards) of [^.]{0,40}library",
    r"look at the top \w+ cards? of your library[^.]{0,90}(rest|others?) into your graveyard",
    r"put (the rest|them) into your graveyard",
])

TUTOR = _compile([
    r"search your library for (a|an|up to \w+|two|three|four)\b[^.]{0,80}card",
    r"search your library for [^.]{0,40}card[^.]{0,40}(hand|battlefield|top)",
])

REANIMATION = _compile([
    r"return[^.]{0,80}(creature|permanent|artifact|enchantment|planeswalker)[^.]{0,40}card[^.]{0,60}"
    r"from[^.]{0,40}graveyard[^.]{0,40}to the battlefield",
    r"put[^.]{0,60}card[^.]{0,40}from[^.]{0,30}graveyard onto the battlefield",
    r"return target[^.]{0,40}card from your graveyard to the battlefield",
])

MASS_REANIMATION = _compile([
    r"return (all|each)[^.]{0,60}cards?[^.]{0,40}from[^.]{0,40}graveyard[^.]{0,40}to the battlefield",
    r"put all[^.]{0,50}cards[^.]{0,40}graveyard[^.]{0,30}onto the battlefield",
])

RECURSION = _compile([
    r"return[^.]{0,80}card[^.]{0,40}from your graveyard to your hand",
    r"return target[^.]{0,50}card from (a|your|target player's) graveyard",
    r"return[^.]{0,40}from your graveyard to your hand",
    r"put[^.]{0,40}from your graveyard[^.]{0,30}(into|on top of) your (hand|library)",
    r"(you may )?cast[^.]{0,70}from (a|your|target player's|their) graveyard",
    r"return this card from your graveyard",
    r"shuffle[^.]{0,50}from your graveyard into your library",
    r"search your library and/or graveyard",
])

ARTIFACT_REMOVAL = _compile([
    r"(destroy|exile) (target|all|each|up to \w+ target)[^.]{0,60}artifact",
    r"(destroy|exile)[^.]{0,40}artifact (or|and) enchantment",
    r"\bartifacts? and enchantments?\b[^.]{0,30}(destroy|exile|sacrifice)",
])

ENCHANTMENT_REMOVAL = _compile([
    r"(destroy|exile) (target|all|each|up to \w+ target)[^.]{0,60}enchantment",
    r"(destroy|exile)[^.]{0,40}artifact (or|and) enchantment",
    r"\bartifacts? and enchantments?\b[^.]{0,30}(destroy|exile|sacrifice)",
])

# Answers that hit any nonland permanent cover artifacts and enchantments too.
CATCH_ALL_REMOVAL = _compile([
    r"(destroy|exile) (target|all|each|up to \w+ target)[^.]{0,40}"
    r"(nonland permanent|permanent|\w+ permanent)",
    r"return target nonland permanent to (its|their) owner",
])

GROUP_SLUG = _compile([
    r"each opponent (loses|sacrifices)",
    r"deals \d+ damage to each (opponent|player)",
    r"each player (loses|sacrifices)",
    r"each opponent[^.]{0,40}loses \d+ life",
    r"deals damage to each opponent",
])

# Granting protection to something else. A creature merely having ward,
# menace or indestructible itself is not tagged protection in the source file.
PROTECTION = _compile([
    r"\b(target|another target|each|up to \w+ target)\b[^.]{0,60}?"
    r"\b(creature|permanent|vehicle)s?\b[^.]{0,70}?"
    r"\b(gains?|have|has)\b[^.]{0,50}?\b(hexproof|indestructible|shroud|protection from)\b",
    r"\b(equipped|enchanted) (creature|permanent)\b[^.]{0,60}?"
    r"\b(gains?|has|have)\b[^.]{0,40}?\b(hexproof|indestructible|shroud|protection from)\b",
    r"\b(creatures|permanents|artifacts) you control\b[^.]{0,60}?"
    r"\b(gain|have)\b[^.]{0,40}?\b(hexproof|indestructible|shroud|protection from)\b",
    r"prevent all (combat )?damage that would be dealt to (target|each|creatures)",
    r"\bregenerate target\b",
    r"\bit gains\b[^.]{0,50}(hexproof|indestructible|shroud|protection from)",
])

PROTECTION_SELF_ONLY = re.compile(r"^(this|it) (creature |permanent )?gains?")

COUNTERSPELL = _compile([
    r"counter target",
    r"counter that spell",
    r"counter it unless",
])

DISCARD = _compile([
    r"(each opponent|target player|target opponent|each player)[^.]{0,40}discards?",
    r"\bopponent discards\b",
    r"discards? (a|two|three|\w+) cards? at random",
    r"that player discards",
])

# Only hosing someone else's graveyard counts. Self-exile costs such as
# "exile this card from your graveyard", forage and surveil do not.
GRAVEYARD_HATE = _compile([
    r"exile[^.]{0,60}from (an|target|each) opponent's graveyard",
    r"exile[^.]{0,60}from (target player's|each player's|all) graveyards?",
    r"exile (all|each) (card|graveyard)",
    r"graveyards? are exiled",
    r"if a card would be put into[^.]{0,60}graveyard[^.]{0,40}exile it (instead)?",
    r"exile all graveyards",
    r"players can't cast spells from graveyards",
    r"cards? in (your opponents'|opponents') graveyards?[^.]{0,40}exile",
    r"exile up to \w+ target cards? from a( single)? graveyard",
    r"exile[^.]{0,40}target card from a graveyard",
    r"put target card from a graveyard on the bottom",
])

WHEEL = _compile([
    r"each player draws seven",
    r"discards? (their|his or her|your) hand[^.]{0,70}draws?",
    r"draws seven cards",
    r"each player[^.]{0,30}discards their hand",
    r"discards any number of cards, then draws that many",
    r"shuffles all cards from their hand[^.]{0,80}draws",
])

FOG = _compile([
    r"prevent all combat damage that would be dealt this turn",
    r"prevent all damage that would be dealt this turn",
])

BLINK = _compile([
    r"exile[^.]{0,60}(you control|target creature)[^.]{0,80}return (it|them|that card|those cards) to the battlefield",
    r"exile it, then return it to the battlefield",
    r"flicker",
])

EXTRA_COMBAT = _compile([
    r"additional combat phase",
    r"untap all creatures[^.]{0,60}additional combat",
])

# Only consulted for instant-speed cards.
COMBAT_TRICK = _compile([
    r"\b(target|each|attacking|enchanted|equipped)\b[^.]{0,60}creatures?\b[^.]{0,60}"
    r"gets? \+[\dx]+/\+[\dx]+",
    r"\bcreatures you control get \+[\dx]+/\+[\dx]+",
    r"\b(target|each)\b[^.]{0,60}(creature|permanent)s?\b[^.]{0,70}"
    r"gains?\b[^.]{0,50}(hexproof|indestructible|first strike|double strike|trample|"
    r"deathtouch|lifelink|menace|flying|protection)",
    r"\bpermanents you control gain\b[^.]{0,50}(hexproof|indestructible)",
    r"\buntil end of turn[^.]{0,40}gets? \+[\dx]+/\+[\dx]+",
])


def _any(patterns, text):
    return any(p.search(text) for p in patterns)


def derive_tags(effect, type_line, keywords=""):
    """Return the sorted tag list for a card."""
    text = (effect or "").lower()
    tline = type_line or ""
    front_types = tline.split("\u2014")[0]
    kw = {k.strip() for k in (keywords or "").split(",") if k.strip()}
    is_land = "Land" in front_types
    is_creature = "Creature" in tline
    is_artifact = "Artifact" in tline
    tags = set()

    if not text:
        return []

    # Reminder text describes token abilities and keyword definitions rather
    # than what the card itself does, so cost-shaped rules ignore it.
    plain = REMINDER_TEXT.sub("", text)

    if _any(REMOVAL, text):
        tags.add("removal")
    if _any(BOARD_WIPE, text):
        tags.add("board-wipe")
        tags.add("removal")
    if _any(DRAW, text):
        tags.add("draw")
    if _any(TOKEN, text):
        tags.add("token-generator")
    if _any(LIFEGAIN, text) or "Lifelink" in kw:
        tags.add("lifegain")

    if _any(LAND_RAMP, text):
        tags.add("land-ramp")
        tags.add("ramp")
    # A plain land tapping for mana isn't "ramp"; a spell or nonland permanent is.
    if not is_land and _any(RAMP_MANA, text):
        tags.add("ramp")
    if is_creature and not is_land and re.search(r"\{t\}: add", text):
        tags.add("mana-dork")
        tags.add("ramp")
    if is_artifact and not is_creature and re.search(r"\{t\}: add", text):
        tags.add("mana-rock")
        tags.add("ramp")

    if _any(SAC_OUTLET, plain):
        tags.add("sacrifice-outlet")
    if _any(MILL, text):
        tags.add("mill")
    if _any(TUTOR, text):
        tags.add("tutor")
    if _any(REANIMATION, text):
        tags.add("reanimation")
    if _any(MASS_REANIMATION, text):
        tags.add("mass-reanimation")
        tags.add("reanimation")
    if _any(RECURSION, plain):
        tags.add("recursion")
    if _any(ARTIFACT_REMOVAL, text) or _any(CATCH_ALL_REMOVAL, text):
        tags.add("artifact-removal")
    if _any(ENCHANTMENT_REMOVAL, text) or _any(CATCH_ALL_REMOVAL, text):
        tags.add("enchantment-removal")
    if _any(GROUP_SLUG, text):
        tags.add("group-slug")
    if _any(PROTECTION, text) and not PROTECTION_SELF_ONLY.match(text):
        tags.add("protection")
    if _any(COUNTERSPELL, text):
        tags.add("counterspell")
    if _any(DISCARD, text):
        tags.add("discard")
    if _any(GRAVEYARD_HATE, text):
        tags.add("graveyard-hate")
    if _any(WHEEL, text):
        tags.add("wheel")
        tags.add("draw")
    if _any(FOG, text):
        tags.add("fog")
    if _any(BLINK, text):
        tags.add("blink")
    if _any(EXTRA_COMBAT, text):
        tags.add("extra-combat")

    if ("Instant" in tline or "Flash" in kw) and _any(COMBAT_TRICK, text):
        tags.add("combat-trick")

    return sorted(tags, key=lambda t: _ORDER.get(t, 99))


def format_tags(tags):
    return "; ".join(tags)
