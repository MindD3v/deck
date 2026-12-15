# Aang, Master of Elements v2 — Deck Analysis

Full analysis per [deck-analysis.md](../../deck-analysis/deck-analysis.md). Deck list: [aang-master-of-elements-v2.md](aang-master-of-elements-v2.md). Transform probability: [aang-master-of-elements-v2-transform-probability.md](aang-master-of-elements-v2-transform-probability.md). Prior version: [v1-analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-analysis.md).

---

## Phase 0: Card Set Familiarization

### Step 1: Card Inventory

**Commander:** Avatar Aang // Aang, Master of Elements (TLA, Mythic Rare)

- **Front face** — Avatar Aang: {R}{G}{W}{U}, 4/4, Flying, firebending 2. Whenever you waterbend, earthbend, firebend, or airbend, draw a card. Then if you've done all four this turn, transform Avatar Aang.
- **Back face** — Aang, Master of Elements: 6/6, Flying. Spells you cast cost {W}{U}{B}{R}{G} less. At the beginning of each upkeep, you may transform — if you do, gain 4 life, draw 4 cards, put 4 +1/+1 counters on Aang, deal 4 damage to each opponent.

**Deck composition:** 100 cards — 1 commander, 23 creatures, 8 artifacts, 13 instants, 12 sorceries, 6 enchantments, 37 lands.

### Step 2: Card Behavior Understanding

**Bending mechanic rules (critical):**
- **Firebend draw** triggers only when a **firebending N** keyword ability resolves during combat (attacking creature). Direct damage spells do NOT trigger it.
- **Waterbend** triggers whenever you pay a waterbend cost (tap artifacts/creatures to help, each paying {1}).
- **Earthbend** triggers immediately after the earthbend action is complete.
- **Airbend** triggers after the airbend process is complete (exile target, may recast for {2}).
- **Transform condition:** All four bending types must be done in the same turn — each triggers independently.

**Key v2 card behaviors:**
- **Aang, Swift Savior (2 CMC):** Flash, flying Ally. ETB airbends up to one other target **creature or spell** — unique instant-speed interaction and airbend enabler for transform lines. Waterbend {8} transforms to back face (finisher mode; optional for commander-Aang plan).
- **Iroh, Grand Lotus (6 CMC):** Firebending 2. During your turn, Lessons in graveyard have flashback {1}; non-Lesson instants/sorceries flash back at mana cost. Converts Lesson graveyard from passive fuel into active recursion.
- **Mystic Remora (1 CMC):** Cumulative upkeep {1}. Opponents' noncreature spells let you draw unless they pay {1}. Fixes v1's turns 1–3 draw gap.
- **Waterbender Ascension (3 CMC):** Quest counters on combat damage to players; at 4+ counters, draw on each damage. Waterbend {4} for unblockable team — finisher and waterbend trigger.
- **Avatar's Wrath (4 CMC):** Choose up to one creature to keep, airbend all others (one-sided wipe). Until your next turn, opponents cast only from hand. Exiles itself — no permanent answer to enchantments but excellent vs wide boards.
- **Gran-Gran / Uncle Iroh / Momo:** Same cost-reduction stack as v1; combined with Aang back face and Iroh Grand Lotus flashback, Lessons often cost {0} from hand and yard.
- **Katara, the Fearless:** Doubles all Ally triggered abilities — still the deck's primary force multiplier.
- **Chromatic Lantern / Arcane Signet / Cascading Cataracts:** Layered five-color fixing; Cataracts with 14 basics enables {W}{U}{B}{R}{G} on demand for post-flip turns.
- **Lightning Greaves + Swiftfoot Boots:** Commander protection redundancy (shroud + hexproof).

### Step 3: Card Relationship Mapping

**Core transform line (most reliable):**
1. Attack with Uncle Iroh, Iroh Grand Lotus, or another firebender → **firebend** draw
2. Main phase: cast Earthbending Lesson → **earthbend** draw
3. Main phase: tap Katara, Water Tribe's Hope with the team → **waterbend** draw
4. End of opponent's turn: flash **Airbending Lesson** or **Aang, Swift Savior** → **airbend** draw
→ Four draws, Aang transforms

See [transform probability analysis](aang-master-of-elements-v2-transform-probability.md) for bending source counts, hypergeometric tables, and cumulative flip odds.

**v2 additions to the line:**
- **Aang, Swift Savior** can airbend an opponent's spell on the stack OR a creature — more flexible than Airbending Lesson alone
- **Iroh Grand Lotus** allows second-pass Lesson flashbacks in the same turn once the yard is stocked

**Package overview:**
| Package | Key Cards | Purpose |
|---------|-----------|---------|
| Transform engine | Aang, four Ascensions, Lessons, Aang Swift Savior | Generate all 4 bends in one turn |
| Cost-reduction + recursion | Gran-Gran, Uncle Iroh, Iroh Grand Lotus, Momo, Aang back | Near-free spells; Lesson flashback |
| Ally tribal | Katara Fearless, Haru, Earth King's Lt., North Pole Patrol, Waterbender Ascension | Double triggers, combat draw |
| Firebend coverage | Aang, Uncle Iroh, Iroh GL, Zuko line, Sun Warriors, Firebender Ascension token, Fire Nation Palace | Combat-locked firebend draws |
| Mana | Sol Ring, Signet, Lantern, Birds, Herbalist, Lion-Turtle, Orchard, Path, Cataracts, shocks, check lands | WUBRG at all stages |
| Interaction + protection | Swords, Avatar's Wrath, Day of Black Sun, 5 counters, Greaves, Boots, Heroic Intervention | Removal, wipes, save Aang |

### Step 4: Archetype Recognition

**Primary:** Tribal-Midrange (Avatar Ally tribal with transform combo-value payoff)
**Secondary:** Light spellslinger (Lessons), cost-reduction storm (mid-to-late), upkeep damage win

v2 retains the midrange value identity but adds Bracket 3 staples (Remora, Swords, Swift Savior, land upgrades) without becoming combo or stax.

### Step 5: Strategic Context

**Critical turns:**
- **Turns 1–3:** Mystic Remora, Sol Ring, Signet, Birds — ramp and draw before Aang
- **Turn 3–4:** Cast Avatar Aang; deploy Allies; accumulate Lessons in graveyard
- **Turns 5–7:** First four-bend turn; Swift Savior improves reliability of instant-speed airbend
- **Turn 7+:** Aang back face + Iroh Grand Lotus flashback loop; upkeep damage closes games

**Resilience mechanisms:**
- Greaves + Boots on Aang
- Heroic Intervention, Enter the Avatar State, Octopus Form
- Iroh Grand Lotus Lesson/spell flashback
- Avatar's Wrath + Day of Black Sun recover from wide boards
- TLA duals sacrifice to draw

---

## v1 → v2 Delta

| Area | v1 | v2 |
|------|----|----|
| Overall rating | ~6.7/10 | **~7.3/10** |
| Bracket | 2–3 straddling | **Solid Bracket 3** (0 Game Changers) |
| Early draw | Gap turns 1–3 | **Mystic Remora** |
| Recursion | None | **Iroh Grand Lotus** flashback |
| Removal | Thin; 1 wipe | **Swords** + **Avatar's Wrath** + Day of Black Sun |
| Commander protection | Greaves only | **Greaves + Swiftfoot Boots** |
| Mana | 15 ETB tapped | **~12 ETB tapped**; Orchard, Path, Cataracts, Lantern |
| Filler slots | Fire Sages, Warden, Bitter Work, etc. | **Swift Savior, Waterbender Ascension** |
| Remaining gaps | — | No enchant/artifact removal; no gy hate; no tutors |

**12-card changelog:** Fire Sages → Iroh Grand Lotus; Waterbending Scroll → Arcane Signet; Bender's Waterskin → Chromatic Lantern; Honest Work → Swiftfoot Boots; Vindictive Warden → Swords to Plowshares; Fated Firepower → Aang Swift Savior; Watery Grasp → Avatar's Wrath; Badgermole → Waterbender Ascension; Bitter Work → Mystic Remora; Jasmine Dragon Tea Shop → Exotic Orchard; Omashu City → Path of Ancestry; Serpent's Pass → Cascading Cataracts.

---

## Analysis Criteria

### 1. Mana Base Analysis

**Land count:** 37 ✓

**Color pip demand:** Unchanged from v1 — blue (interaction) and green (ramp) highest; black lowest.

**Land color production (post-upgrade):**
| Color | Key sources | Count |
|-------|-------------|-------|
| Green | Check lands, Overgrown Tomb, Meditation Pools, Kyoshi Village, Ba Sing Se, Forest ×4, Command Tower, Orchard, Path, Cataracts, Chromatic Lantern | 14+ |
| Blue | Spirebluff, Dreamroot, Dismal Backwater, Airship Engine Room, North Pole Gates, Meditation Pools, Island ×4, Command Tower, Orchard, Path, Cataracts | 14+ |
| White | Sunpetal Grove, Scoured Barrens, Sacred Foundry, Misty Palms, North Pole Gates, Kyoshi Village, Sun-Blessed Peak, Plains ×2, Command Tower, Orchard, Path, Cataracts | 12+ |
| Red | Rootbound Crag, Spirebluff, Sacred Foundry, Blood Crypt, Airship Engine Room, Boiling Rock Prison, Sun-Blessed Peak, Mountain ×2, Fire Nation Palace, Command Tower, Orchard, Path, Cataracts | 13+ |
| Black | Scoured Barrens, Dismal Backwater, Overgrown Tomb, Blood Crypt, Misty Palms, Boiling Rock Prison, Swamp ×2, Command Tower, Orchard, Path, Cataracts | 12+ |

**Mana fixing quality:**
- **Tier 1:** Spirebluff Canal, Rootbound Crag, Sunpetal Grove, Dreamroot Cascade, Sacred Foundry, Blood Crypt, Overgrown Tomb, Exotic Orchard, Path of Ancestry, Cascading Cataracts, Chromatic Lantern
- **Tier 2:** 7 TLA sac duals (down from 10 in v1)
- **Tier 3:** Scoured Barrens, Dismal Backwater (remaining gates — upgrade targets)
- **Emergency:** Energybending, Barrels, Lantern, Fabled Passage

**ETB tapped count:** ~12 of 37 (down from 15 in v1) — 9 always-tapped (2 gates + 7 TLA duals) + 7 conditional (checks/shocks/Fabled Passage).

**Utility lands:** Ba Sing Se (earthbend draw), Fire Nation Palace (firebending 4), Cascading Cataracts (five-color burst), Path of Ancestry (scry on creature casts).

**Basic land ratio:** 14 basics — supports Farseek, Nature's Lore, Rampant Growth, and Cascading Cataracts (needs 5+ basics).

**Score: 8/10** — Meaningful upgrade from v1; remaining gates are the main clunk.

---

### 2. Mana Ramp Assessment

**Total ramp sources: 17**

| Card | CMC | Type |
|------|-----|------|
| Sol Ring | 1 | Artifact |
| Barrels of Blasting Jelly | 1 | Artifact |
| Wayfarer's Bauble | 1 | Artifact |
| Birds of Paradise | 1 | Creature |
| Arcane Signet | 2 | Artifact |
| Great Divide Guide | 2 | Creature |
| Hermitic Herbalist | 2 | Creature |
| Farseek | 2 | Sorcery |
| Nature's Lore | 2 | Sorcery |
| Rampant Growth | 2 | Sorcery |
| Aang's Journey | 2 | Lesson sorcery |
| Shared Roots | 2 | Lesson sorcery |
| Chromatic Lantern | 3 | Artifact |
| Cycle of Renewal | 3 | Lesson instant |
| The Lion-Turtle | 3 | Creature |
| Earthbender Ascension | 3 | Enchantment |

**CMC distribution:** 4 at 1 CMC, 8 at 2 CMC, 5 at 3 CMC — excellent curve.

**Commander-specific:** Two 1–2 CMC rocks (Sol Ring, Signet) plus Birds makes turn-3 Aang highly consistent. Chromatic Lantern ensures WUBRG for post-flip turns.

**Score: 9/10** — Signet + Lantern over Scroll + Waterskin is a clear upgrade.

---

### 3. Card Draw & Card Advantage

**Repeatable draw engines:**
1. Avatar Aang — up to 4 cards per four-bend turn
2. Gran-Gran — loot once per turn
3. **Mystic Remora** — sustained early draw (NEW)
4. **Waterbender Ascension** — draw at 4+ quest counters (NEW)
5. **Iroh, Grand Lotus** — Lesson/spell flashback from graveyard (NEW)
6. Bitter Work removed — replaced by Remora

**Burst draw:** Waterbending Lesson, Shamanic Revelation, Spirit Water Revival, Lesson cantrips, Arcane Denial, bending triggers, TLA land sac

**Total draw sources: 16+** (above 8–12 target)

**Draw curve:**
- Turns 1–3: **Mystic Remora**, Sol Ring acceleration
- Turn 4+: Aang bending draws, Gran-Gran, Waterbender Ascension, Iroh flashback chains

**Score: 8.5/10** — Early gap closed; post-flip engine unchanged and enhanced by recursion.

---

### 4. Interaction & Removal

**Counterspells (5):** Counterspell, Arcane Denial, An Offer You Can't Refuse, It'll Quench Ya!, Airbender's Reversal (conditional)

**Targeted removal (4):**
- **Swords to Plowshares** — premium exile removal (NEW)
- Airbending Lesson — temporary airbend + draw
- Aang, the Last Airbender ETB — airbend
- Origin of Metalbending — earthbend/indestructible

**Board wipes (2):**
- **Avatar's Wrath** — one-sided airbend mass exile (NEW)
- Day of Black Sun — X-based destroy

**Protection (5):** Heroic Intervention, Enter the Avatar State, Octopus Form, Lightning Greaves, Swiftfoot Boots

**Total interaction: 16 pieces**

**Instant-speed:** 11/16 — strong reactive suite.

**Weaknesses:** Still no dedicated **artifact/enchantment** removal (Airbending Lesson is temporary). No graveyard hate.

**Score: 7.5/10** — Major upgrade from v1 (6.5); dual wipes and Swords address prior red flags.

---

### 5. Win Conditions & Game Plan Coherence

**Primary:** Aang upkeep flip loop — 4 damage per opponent per flip; 5 flips = 20 damage in 3-player.

**Backup:**
1. Wide Ally combat — Katara + Firebender Ascension + Fire Lord Zuko
2. Cost-reduction / Lesson storm — Aang back + Gran-Gran + Uncle Iroh + Iroh GL flashback
3. Waterbender Ascension unblockable + large Aang

**Game plan coherence:** Very high — ~90% of nonlands support bending, Lessons, or Allies. v2 staples (Remora, Swords, Swift Savior) are on-theme or format-efficient.

**Goldfish speed:** First flip ~T6–8 (improved from v1's T7–9); win ~T10–12 (from T12–14).

**Score: 8/10**

---

### 6. Synergy & Card Quality

**Commander synergy:** ~90% of nonlands directly support Avatar Aang's plan (up from ~85% in v1).

**High-synergy v2 standouts:**
- Aang, Swift Savior — flash airbend on creature or spell
- Iroh, Grand Lotus — Lesson recursion + firebending 2
- Waterbender Ascension — waterbend quest + draw
- Mystic Remora — enables reaching Aang consistently

**Remaining low-impact cards:**
- **Spirit Water Revival** — waterbend {6} for look-at-6; slow vs Waterbending Lesson
- **Shamanic Revelation** — win-more at 5 CMC unless wide board

**Tutors:** 0 — unchanged; relies on draw density.

**Score: 8/10**

---

### 7. Mana Curve Distribution

**Non-land CMC breakdown (62 non-commander cards):**

| CMC | Count | Notable |
|-----|-------|---------|
| 1 | 11 | Gran-Gran, Momo, Birds, Sol Ring, Barrels, Bauble, Remora, Enter the Avatar State, Octopus Form, Offer, Swords |
| 2 | 24 | Swift Savior, Haru, Signet, Boots, Greaves, most interaction and ramp |
| 3 | 15 | Katara Fearless, Uncle Iroh, Airbending Lesson, Chromatic Lantern, Waterbender Ascension |
| 4 | 7 | Zuko Prince, Yue, Avatar's Wrath, Waterbending Lesson, Earthbending Lesson, Roku |
| 5 | 3 | Katara Hope, Shamanic Revelation, Aang Crossroads |
| 6 | 2 | Appa, Iroh Grand Lotus |
| X | 1 | Day of Black Sun |

**Average CMC (non-land):** ~2.72

**Score: 8/10** — Still low and aggressive; two 6-drops acceptable with 17 ramp sources.

---

### 8. Card Type Balance

| Type | Count | Notes |
|------|-------|-------|
| Creatures | 23 | Strong Ally density |
| Instants | 13 | 8 Lessons; reactive suite |
| Sorceries | 12 | 4 Lesson sorceries; 2 wipes |
| Enchantments | 6 | 4 Ascensions + Remora + Roku saga |
| Artifacts | 8 | 3 rocks, 2 equipment, fixing |
| Lands | 37 | Layered fixing |

**Lesson count:** 12 (unchanged from v1)

**Ally count:** 19 of 23 creatures

**Score: 7.5/10** — Balanced; board-wipe vulnerability mitigated by Heroic Intervention and dual wipes.

---

### 9. Resilience & Protection

**Commander protection (6):** Lightning Greaves, Swiftfoot Boots, Enter the Avatar State, Octopus Form, Heroic Intervention, counterspell suite

**Recursion:** Iroh Grand Lotus flashback — Lesson and instant/sorcery replay (NEW in v2)

**Graveyard interaction:** Still none vs opponents

**Combo protection:** N/A — not combo-focused

**Score: 7/10** — Up from 6/10; Boots + Iroh address v1's biggest resilience gaps. Commander tax still hurts after 3+ kills.

---

### 10. Power Level Assessment

**Estimated deck value:** ~$130–160 (up from v1's ~$70–85)
- New staples: Mystic Remora (~$12), Chromatic Lantern (~$8), Heroic Intervention (~$8), shocks (~$36 combined), Swords (~$3), Swiftfoot Boots (~$3), Avatar's Wrath (~$5)

**Competitive viability:** Solid Bracket 3 — implements most Tier 0–1 recommendations from [bracket3-analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-bracket3-analysis.md) except Cyclonic Rift (unavailable) and remaining shock lands.

**Meta:**
- Strong vs midrange/tribal
- Improved vs go-wide (Avatar's Wrath + Day of Black Sun)
- Improved vs slow control (Remora, recursion)
- Still weak vs fast combo pre-T4 and dense stax without more answers

**EDH Bracket:** **Upgraded (3)**, 0 Game Changers

**Score: 7.5/10**

---

## Executive Summary

**Overall Rating: 7.3/10 — Solid Bracket 3 Focused Midrange**

**Key Strengths:**
- Complete transform engine with improved instant-speed airbend (Swift Savior) and Lesson recursion (Iroh Grand Lotus)
- Mystic Remora closes the early draw gap; 16+ draw sources total
- Dual board wipes (Avatar's Wrath + Day of Black Sun) and Swords to Plowshares
- 17 ramp sources including Signet and Chromatic Lantern; Cascading Cataracts + 14 basics for post-flip casting
- Greaves + Boots commander protection; ~90% commander synergy
- Implements Bracket 3 upgrade path from v1 analysis

**Key Weaknesses:**
- No artifact/enchantment permanent removal
- No graveyard hate
- No tutors; relies on draw and Remora
- 2 remaining gate lands (Scoured Barrens, Dismal Backwater) and 7 always-tapped TLA duals
- Spirit Water Revival and Shamanic Revelation are lowest-impact slots
- Commander tax spiral still possible after 3+ removals

---

## Detailed Breakdown

| Criterion | Score | Notes |
|-----------|-------|-------|
| Mana Base | 8/10 | Orchard, Path, Cataracts, shocks; gates remain |
| Ramp | 9/10 | 17 sources; Signet + Lantern |
| Card Draw | 8.5/10 | Remora + Iroh flashback; excellent density |
| Interaction | 7.5/10 | Swords + 2 wipes + 5 counters; no enchant/artifact answer |
| Win Conditions | 8/10 | Clear primary; faster goldfish |
| Synergy | 8/10 | Few filler slots; EDHREC staples on-theme |
| Curve | 8/10 | Low avg CMC; two 6-drops |
| Type Balance | 7.5/10 | 12 Lessons; 23 creatures |
| Resilience | 7/10 | Boots, Iroh recursion; no gy hate |
| Power Level | 7.5/10 | Solid Bracket 3 |
| **Total** | **7.3/10** | +0.6 vs v1 |

---

## Recommendations

### Medium Priority

| Add | Replace | Reason |
|-----|---------|--------|
| Teferi's Ageless Insight | Spirit Water Revival | In collection; doubles all draws including bending draws (Tier 0 from bracket3) |
| Generous Gift or Return to Nature | Shamanic Revelation | Permanent artifact/enchantment answer |
| Watery Grave or Hallowed Fountain | Scoured Barrens or Dismal Backwater | Cut remaining gates for untapped shocks |
| Firebending Lesson | Spirit Water Revival (if keeping Ageless Insight for different slot) | Lesson gy fuel; Gran-Gran threshold |
| Relic of Progenitus or Soul-Guide Lantern | Wayfarer's Bauble | Graveyard hate; Bauble is slowest ramp |

### Low Priority / Optional

| Add | Notes |
|-----|-------|
| Rhystic Study | Game Changer; only if table allows — further early draw |
| Teferi's Protection | Game Changer; commander tax insurance |
| Breeding Pool, Steam Vents, etc. | Remaining shocks for gate slots |

### No action needed

- Cyclonic Rift slot filled by Avatar's Wrath + Day of Black Sun (two-wipe plan)
- Tier 1 Avatar staples (Swift Savior, Waterbender Ascension, Avatar's Wrath) — in deck
- Land upgrades (Orchard, Path, Cataracts) — in deck

---

## Red Flags

1. **Commander tax vulnerability** — Mitigated by Boots + Greaves but not eliminated. Teferi's Protection is the premium fix if budget allows.

2. **No artifact/enchantment removal** — Opponent Rhystic Study, Smothering Tithe, or Propaganda still require Airbending Lesson (temporary) or combat. **Generous Gift** is the single best next add.

3. **No graveyard interaction** — Reanimator and dredge still have no answer. One Relic of Progenitus fixes this.

4. **Firebend still combat-locked** — Fire Nation Palace and Firebender Ascension token remain critical; unchanged from v1.

5. **Mystic Remora upkeep** — In long games, cumulative upkeep can become a liability; be ready to let it go or pay.

---

## Power Level: Bracket 3

**Estimated bracket: Upgraded (3) — 0 Game Changers**

**Pregame statement:** "Bracket 3, no Game Changers, upgraded Avatar Aang midrange with Mystic Remora and dual board wipes."

---

## Cross-Links

- [aang-master-of-elements-v2.md](aang-master-of-elements-v2.md) — deck list
- [v1-analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-analysis.md) — prior analysis
- [bracket3-analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-bracket3-analysis.md) — upgrade path (largely implemented)
- [iroh-grand-lotus-evaluation](../aang-master-of-elements-v1/aang-master-of-elements-v1-iroh-grand-lotus-evaluation.md) — Iroh inclusion rationale
- [deck-analysis.md](../../deck-analysis/deck-analysis.md) — methodology

---

*Analysis generated from v2 deck list and deck-analysis.md criteria. Compared against v1 baseline (~6.7/10).*
