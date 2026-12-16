# Aang, Master of Elements v3 — Deck Analysis

> **Note:** links to earlier versions in this file point to files that were removed from the working tree. They exist in the repo history (commit `31b3077`).

Full analysis per [deck-analysis.md](../../deck-analysis/deck-analysis.md). Deck list: [aang-master-of-elements-v3.md](aang-master-of-elements-v3.md). Transform probability: [aang-master-of-elements-v3-transform-probability.md](aang-master-of-elements-v3-transform-probability.md). Purchased-card rationale: [aang-master-of-elements-v2-purchased-cards-swap-analysis.md](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md). Prior version: [v2-analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-analysis.md).

---

## Phase 0: Card Set Familiarization

### Step 1: Card Inventory

**Commander:** Avatar Aang // Aang, Master of Elements (TLA, Mythic Rare)

- **Front face** — Avatar Aang: {R}{G}{W}{U}, 4/4, Flying, firebending 2. Whenever you waterbend, earthbend, firebend, or airbend, draw a card. Then if you've done all four this turn, transform Avatar Aang.
- **Back face** — Aang, Master of Elements: 6/6, Flying. Spells you cast cost {W}{U}{B}{R}{G} less. At the beginning of each upkeep, you may transform — if you do, gain 4 life, draw 4 cards, put 4 +1/+1 counters on Aang, deal 4 damage to each opponent.

**Deck composition:** 100 cards — 1 commander, 24 creatures, 7 artifacts, 14 instants, 11 sorceries, 6 enchantments, 37 lands. **11 Lessons** (7 instant, 4 sorcery) — down from 12 in v2 after cutting **Octopus Form**; **Spirit Water Revival** is in the deck but is not a Lesson.

**Key v3 swap:** **Octopus Form** out, **Spirit Water Revival** in. **Generous Gift** replaces Octopus Form's slot from v2 without cutting Spirit Water Revival. Waterbend K=**7**; Lesson count=**11**. See [transform probability analysis](aang-master-of-elements-v3-transform-probability.md).

### Step 2: Card Behavior Understanding

**Bending mechanic rules (critical):**
- **Firebend draw** triggers only when a **firebending N** keyword ability resolves during combat (attacking creature). Direct damage spells do NOT trigger it.
- **Waterbend** triggers whenever you pay a waterbend cost (tap artifacts/creatures to help, each paying {1}).
- **Earthbend** triggers immediately after the earthbend action is complete.
- **Airbend** triggers after the airbend process is complete (exile target, may recast for {2}).
- **Transform condition:** All four bending types must be done in the same turn — each triggers independently.

**Key v3 card behaviors:**
- **Sokka, Tenacious Tactician (3 CMC):** Menace, prowess. Other Allies have menace and prowess. Each noncreature spell (Lessons!) creates a 1/1 white Ally — chains into Haru/Earth King's Lieutenant earthbends, doubled by Katara, the Fearless. Indirect earthbend engine on transform turns.
- **Appa, Steadfast Guardian (5 CMC):** Flash, flying Ally. ETB airbends any number of your nonland permanents (flexible vs. Airbending Lesson). Casting from exile (airbend recasts) creates Ally tokens — pairs with airbend strategy and Sokka/Haru chains.
- **Toph, the First Metalbender (3 CMC):** End-step earthbend 2 every turn once in play. Artifact clause is low value here; the passive earthbend is the reason to run her.
- **Generous Gift (3 CMC):** Destroy any permanent; opponent gets a 3/3 Beast. Answers stax (Propaganda, Ghostly Prison) that block firebend attacks, plus Rhystic Study, Smothering Tithe, etc.
- **Return to Nature (3 CMC):** Modal artifact and/or enchantment destruction. Redundant with Gift for enchantments but efficient when both types need answering in one spell.
- **Spirit Water Revival (3 CMC):** Optional waterbend {6}; look at top 6, keep 1. Retained over Octopus Form for transform reliability. Not a Lesson — does not count toward Gran-Gran/Lion-Turtle thresholds.

- **Hallowed Fountain / Watery Grave:** Final gate replacements — zero always-tapped gates remain.

**Retained v2 engines:** Mystic Remora, Iroh Grand Lotus flashback, Waterbender Ascension, Aang Swift Savior, Spirit Water Revival, Gran-Gran/Uncle Iroh/Momo cost reduction, Katara the Fearless doubling.

### Step 3: Card Relationship Mapping

**Core transform line (most reliable):**
1. Attack with Uncle Iroh, Iroh Grand Lotus, or another firebender → **firebend** draw
2. Main phase: cast Earthbending Lesson → **earthbend** draw
3. Main phase: tap Katara, Water Tribe's Hope, cast **Spirit Water Revival**, or activate Waterbender Ascension → **waterbend** draw
4. End of opponent's turn: flash **Airbending Lesson**, **Aang, Swift Savior**, or **Appa, Steadfast Guardian** → **airbend** draw
→ Four draws, Aang transforms

**v3 additions to the line:**
- **Appa, Steadfast Guardian** — second flash airbend alongside Swift Savior; can airbend only the permanents you need on transform turn
- **Sokka** — casting Lessons on transform turn creates Allies → Haru earthbend bonus draws (partial waterbend/earthbend offset)
- **Toph FM** — passive end-step earthbend from turn 6+ reduces hand dependency for earthbend

**Sokka → Ally → earthbend chain:**
```
Cast Lesson (noncreature)
  → Sokka creates 1/1 Ally
    → Haru earthbend 1 (×2 with Katara, the Fearless)
      → Avatar Aang draws 1–2 extra cards
```

**Package overview:**
| Package | Key Cards | Purpose |
|---------|-----------|---------|
| Transform engine | Aang, four Ascensions, Lessons, Spirit Water Revival, Swift Savior, Steadfast Appa | Generate all 4 bends in one turn |
| Cost-reduction + recursion | Gran-Gran, Uncle Iroh, Iroh Grand Lotus, Momo, Aang back | Near-free spells; Lesson flashback |
| Ally tribal | Katara Fearless, Haru, Sokka, Earth King's Lt., North Pole Patrol, Waterbender Ascension | Double triggers, combat draw, token storm |
| Firebend coverage | Aang, Uncle Iroh, Iroh GL, Zuko line, Sun Warriors, Firebender Ascension token, Fire Nation Palace | Combat-locked firebend draws |
| Mana | Sol Ring, Signet, Lantern, Birds, Herbalist, Lion-Turtle, Orchard, Path, Cataracts, 5 shocks, check lands | WUBRG at all stages |
| Interaction + protection | Swords, Gift, Return to Nature, Avatar's Wrath, 5 counters, Greaves, Boots, Heroic Intervention | Removal, wipes, save Aang |

### Step 4: Archetype Recognition

**Primary:** Tribal-Midrange (Avatar Ally tribal with transform combo-value payoff)
**Secondary:** Light spellslinger (Lessons), cost-reduction storm (mid-to-late), upkeep damage win

v3 retains the midrange value identity and completes the Bracket 3 upgrade path with EDHRec Avatar staples and full shock-land mana.

### Step 5: Strategic Context

**Critical turns:**
- **Turns 1–3:** Mystic Remora, Sol Ring, Signet, Birds — ramp and draw before Aang
- **Turn 3–4:** Cast Avatar Aang; deploy Allies including Sokka; accumulate Lessons in graveyard
- **Turns 5–7:** First four-bend turn; Steadfast Appa + Swift Savior redundancy for instant-speed airbend
- **Turn 7+:** Aang back face + Iroh Grand Lotus flashback loop; Toph FM passive earthbend; upkeep damage closes games

**Resilience mechanisms:**
- Greaves + Boots on Aang
- Heroic Intervention, Enter the Avatar State
- Iroh Grand Lotus Lesson/spell flashback
- Avatar's Wrath + Day of Black Sun recover from wide boards
- Generous Gift + Return to Nature answer problematic permanents
- TLA duals sacrifice to draw

---

## v2 → v3 Delta

| Area | v2 | v3 |
|------|----|----|
| Overall rating | ~7.3/10 | **~7.7/10** |
| Bracket | Solid Bracket 3 | **Bracket 3+** (0 Game Changers) |
| Gate lands | 2 (Scoured Barrens, Dismal Backwater) | **0** — Hallowed Fountain, Watery Grave |
| Artifact/enchantment removal | None permanent | **Generous Gift** + **Return to Nature** |
| EDHRec Avatar staples | Missing Sokka, Steadfast Appa, Toph FM | **All three in** |
| Waterbend K (raw sources) | 8 | **7** — Katara Prodigy cut; Spirit Water Revival retained (Octopus Form cut) |
| Lesson count | 12 | **11** — Octopus Form cut; Spirit Water Revival not a Lesson |
| Earthbend K | 9 | **10** — Toph FM end-step; Sokka indirect |
| Airbend K | 10 | **9** — Steadfast Appa in; Glider Staff out |
| Draw sorceries | Spirit Water Revival, Shamanic Revelation | **Spirit Water Revival** retained; Shamanic Revelation cut |
| Creatures | 23 | **24** |
| Artifacts | 8 | **7** (Glider Staff out) |

**14-card changelog:**

| Add | Cut |
|-----|-----|
| Watery Grave | Scoured Barrens |
| Hallowed Fountain | Dismal Backwater |
| Generous Gift | Octopus Form |
| Return to Nature | Glider Staff |
| Toph, the First Metalbender | Shamanic Revelation |
| Sokka, Tenacious Tactician | Katara, Bending Prodigy |
| Appa, Steadfast Guardian | Appa, Loyal Sky Bison |

*Spirit Water Revival retained from v2 — not cut for Generous Gift.*

---

## Analysis Criteria

### 1. Mana Base Analysis

**Land count:** 37 ✓

**Color pip demand:** Unchanged — blue (interaction) and green (ramp) highest; black lowest.

**Land color production (post-upgrade):**
| Color | Key sources | Count |
|-------|-------------|-------|
| Green | Check lands, Overgrown Tomb, Meditation Pools, Kyoshi Village, Ba Sing Se, Forest ×4, Command Tower, Orchard, Path, Cataracts, Chromatic Lantern | 14+ |
| Blue | Spirebluff, Dreamroot, Hallowed Fountain, Watery Grave, Airship Engine Room, North Pole Gates, Meditation Pools, Island ×4, Command Tower, Orchard, Path, Cataracts | 15+ |
| White | Sunpetal Grove, Sacred Foundry, Hallowed Fountain, Misty Palms, North Pole Gates, Kyoshi Village, Sun-Blessed Peak, Plains ×2, Command Tower, Orchard, Path, Cataracts | 13+ |
| Red | Rootbound Crag, Spirebluff, Sacred Foundry, Blood Crypt, Airship Engine Room, Boiling Rock Prison, Sun-Blessed Peak, Mountain ×2, Fire Nation Palace, Command Tower, Orchard, Path, Cataracts | 13+ |
| Black | Overgrown Tomb, Blood Crypt, Watery Grave, Misty Palms, Boiling Rock Prison, Swamp ×2, Command Tower, Orchard, Path, Cataracts | 12+ |

**Mana fixing quality:**
- **Tier 1:** Spirebluff Canal, Rootbound Crag, Sunpetal Grove, Dreamroot Cascade, Sacred Foundry, Blood Crypt, Overgrown Tomb, **Hallowed Fountain**, **Watery Grave**, Exotic Orchard, Path of Ancestry, Cascading Cataracts, Chromatic Lantern
- **Tier 2:** 7 TLA sac duals
- **Tier 3:** None (gates eliminated)
- **Emergency:** Energybending, Barrels, Lantern, Fabled Passage

**ETB tapped count:** ~10 of 37 — 7 always-tapped TLA duals + 3 conditional (checks/shocks/Fabled Passage). **Zero gates.**

**Utility lands:** Ba Sing Se (earthbend draw), Fire Nation Palace (firebending 4), Cascading Cataracts (five-color burst), Path of Ancestry (scry on creature casts).

**Basic land ratio:** 14 basics — supports Farseek, Nature's Lore, Rampant Growth, and Cascading Cataracts.

**Score: 9/10** — Full shock suite for on-color pairs; gates removed. Remaining clunk is 7 always-tapped TLA duals (acceptable for draw late).

---

### 2. Mana Ramp Assessment

**Total ramp sources: 17** (unchanged from v2)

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

**Commander-specific:** Turn-3 Aang highly consistent. Untapped shocks improve early colored mana for Lessons and interaction.

**Score: 9/10** — Unchanged ramp count; mana base upgrade improves reliability.

---

### 3. Card Draw & Card Advantage

**Repeatable draw engines:**
1. Avatar Aang — up to 4 cards per four-bend turn
2. Gran-Gran — loot once per turn
3. Mystic Remora — sustained early draw
4. Waterbender Ascension — draw at 4+ quest counters
5. Iroh, Grand Lotus — Lesson/spell flashback from graveyard
6. **Sokka + Haru chain** — indirect draws via Ally earthbend triggers (NEW)
7. **Appa, Steadfast Guardian** — Ally tokens on cast-from-exile (NEW)

**Burst draw:** Waterbending Lesson, Spirit Water Revival, Lesson cantrips, Arcane Denial, bending triggers, TLA land sac

**Removed burst draw:** Shamanic Revelation — win-more at 5 CMC

**Retained waterbend source:** Spirit Water Revival — K=7 (−1 vs v2 from Katara cut); see transform doc Section 10

**Total draw sources: 15+** (above 8–12 target; net −1 vs v2 raw count, +engine quality)

**Draw curve:**
- Turns 1–3: Mystic Remora, Sol Ring acceleration
- Turn 4+: Aang bending draws, Gran-Gran, Waterbender Ascension, Sokka chains, Iroh flashback

**Score: 8/10** — Slightly lower burst draw ceiling; improved engine quality and transform-turn card flow via Sokka.

---

### 4. Interaction & Removal

**Counterspells (5):** Counterspell, Arcane Denial, An Offer You Can't Refuse, It'll Quench Ya!, Airbender's Reversal (conditional)

**Targeted removal (6):**
- **Swords to Plowshares** — premium creature exile
- **Generous Gift** — any permanent (NEW)
- **Return to Nature** — artifact and/or enchantment (NEW)
- Airbending Lesson — temporary airbend + draw
- Aang, the Last Airbender ETB — airbend
- Origin of Metalbending — earthbend/indestructible

**Board wipes (2):** Avatar's Wrath, Day of Black Sun

**Protection (4):** Heroic Intervention, Enter the Avatar State, Lightning Greaves, Swiftfoot Boots

**Total interaction: 17 pieces** (up from 16 in v2)

**Weaknesses:** No dedicated graveyard hate. Gift gives opponents a 3/3 Beast (acceptable trade).

**Score: 8.5/10** — Major v2 red flag resolved; dual permanent removal for artifacts/enchantments.

---

### 5. Win Conditions & Game Plan Coherence

**Primary:** Aang upkeep flip loop — 4 damage per opponent per flip; 5 flips = 20 damage in 3-player.

**Backup:**
1. Wide Ally combat — Katara + Sokka prowess + Firebender Ascension + Fire Lord Zuko
2. Cost-reduction / Lesson storm — Aang back + Gran-Gran + Uncle Iroh + Iroh GL flashback
3. Waterbender Ascension unblockable + large Aang

**Game plan coherence:** Very high — ~92% of nonlands support bending, Lessons, or Allies. v3 staples are on-theme Avatar includes.

**Goldfish speed:** First flip ~T6–8; win ~T9–12 (marginally faster combat via Sokka prowess).

**Score: 8/10**

---

### 6. Synergy & Card Quality

**Commander synergy:** ~92% of nonlands directly support Avatar Aang's plan (up from ~90% in v2).

**High-synergy v3 standouts:**
- Sokka, Tenacious Tactician — Lesson → Ally → earthbend engine
- Appa, Steadfast Guardian — flash airbend + exile-cast Ally tokens
- Toph, the First Metalbender — passive end-step earthbend
- Generous Gift — unblocks firebend vs stax

**Remaining lower-impact cards:**
- **Return to Nature** — partially redundant with Generous Gift; still worth the slot for efficient double-type answers
- **Spirit Water Revival** — waterbend {6} is expensive on transform turns but improves seen probability vs cutting it entirely

**Tutors:** 0 — unchanged; relies on draw density.

**Score: 8.5/10** — EDHRec Avatar gap closed; minimal filler.

---

### 7. Mana Curve Distribution

**Non-land CMC breakdown (63 non-commander cards):**

| CMC | Count | Notable |
|-----|-------|---------|
| 1 | 10 | Gran-Gran, Momo, Birds, Sol Ring, Barrels, Bauble, Remora, Enter the Avatar State, Offer, Swords |
| 2 | 22 | Swift Savior, Haru, Signet, Boots, Greaves, most interaction and ramp |
| 3 | 18 | Katara Fearless, Uncle Iroh, Sokka, Toph FM, Airbending Lesson, Chromatic Lantern, Waterbender Ascension, Gift, Return to Nature |
| 4 | 7 | Zuko Prince, Yue, Avatar's Wrath, Waterbending Lesson, Earthbending Lesson, Roku |
| 5 | 3 | Katara Hope, Aang Crossroads, Steadfast Appa |
| 6 | 1 | Iroh Grand Lotus |
| X | 1 | Day of Black Sun |

**Average CMC (non-land):** ~2.74

**Score: 8/10** — Low and aggressive; one 6-drop acceptable with 17 ramp sources.

---

### 8. Card Type Balance

| Type | Count | Notes |
|------|-------|-------|
| Creatures | 24 | Strong Ally density; +1 vs v2 |
| Instants | 14 | 7 Lessons; reactive suite + removal |
| Sorceries | 11 | 4 Lesson sorceries + Spirit Water Revival (non-Lesson); 2 wipes |
| Enchantments | 6 | 4 Ascensions + Remora + Roku saga |
| Artifacts | 7 | 3 rocks, 2 equipment, fixing |
| Lands | 37 | Full shock suite; zero gates |

**Lesson count:** **11** (was 12 in v2 — Octopus Form cut; Spirit Water Revival is not a Lesson)

**Lesson package impact (11 vs 12):** Gran-Gran and Lion-Turtle still reach the 3-Lesson graveyard threshold reliably — you cast Lessons, not just draw them. P(≥1 Lesson seen) turn 5 drops ~3 pp (77.8% → 74.6%). **Enter the Avatar State** and **Heroic Intervention** cover protection formerly from Octopus Form.

**Score: 8/10** — Improved creature density; one fewer Lesson is acceptable.

---

### 9. Resilience & Protection

**Commander protection (5):** Lightning Greaves, Swiftfoot Boots, Enter the Avatar State, Heroic Intervention, counterspell suite

**Recursion:** Iroh Grand Lotus flashback

**Permanent answers:** Generous Gift, Return to Nature — can answer stax and hate pieces (NEW)

**Graveyard interaction:** Still none vs opponents

**Score: 7.5/10** — Up from 7/10; permanent removal answers more board states. Commander tax still hurts after 3+ kills.

---

### 10. Power Level Assessment

**Estimated deck value:** ~$175–210 (up from v2's ~$130–160)
- New adds: Hallowed Fountain (~$12), Watery Grave (~$12), Generous Gift (~$0.50), Return to Nature (~$0.25), Sokka (~$1.50), Toph FM (~$2), Steadfast Appa (~$2)

**Competitive viability:** Solid Bracket 3 — implements full bracket3 upgrade path except optional Game Changers and remaining fetch/shock pairs (Breeding Pool, etc.).

**Meta:**
- Strong vs midrange/tribal
- Improved vs go-wide (Avatar's Wrath + Day of Black Sun)
- Improved vs slow control (Remora, recursion, Gift vs Study/Tithe)
- Improved vs stax (Gift destroys Propaganda, Ghostly Prison, etc.)
- Still weak vs fast combo pre-T4 and dense gy strategies without hate

**EDH Bracket:** **Upgraded (3)**, 0 Game Changers

**Score: 8/10**

---

## Transform Probability Ledger (v3)

Reference: [v3 transform probability](aang-master-of-elements-v3-transform-probability.md) and [purchased-cards swap analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md).

### Bending source counts (K in 99-card main deck)

| Type | v2 K | v3 K | Δ | Assessment |
|------|------|--------|---|------------|
| **Firebend** | 8 | 8 | 0 | Unchanged; Gift indirectly helps vs attack prevention |
| **Earthbend** | 9 | 10 | +1 | Toph FM end-step; Sokka → Haru indirect on spell turns |
| **Waterbend** | 8 | **7** | −1 | Spirit Water Revival retained; only Katara Prodigy cut |
| **Airbend** | 10 | **9** | −1 | Steadfast Appa in; Glider Staff out |

### Hypergeometric impact (approximate)

| Type | Turn 5 (n=11) v2 | Turn 5 v3 | Turn 7 (n=13) v2 | Turn 7 v3 |
|------|------------------|-------------|------------------|-------------|
| Earthbend | 67% (K=9) | **71%** (K=10) | 73% | **77%** |
| Waterbend | 62% (K=8) | **57%** (K=7) | 69% | **64%** |
| Airbend | 71% (K=10) | **67%** (K=9) | 77% | **73%** |
| Firebend | 62% (K=8) | **62%** (K=8) | 69% | **69%** |

**Qualitative:** Cumulative transform by turn 7 in the **~66–72%** band (optimistic). Spirit Water Revival over Octopus Form avoids the K=6 dip (−5.8 pp at turn 5). See full tables in [transform probability doc](aang-master-of-elements-v3-transform-probability.md).

---

## Executive Summary

**Overall Rating: 7.7/10 — Polished Bracket 3 Focused Midrange**

**Key Strengths:**
- Complete transform engine with dual flash airbend (Swift Savior + Steadfast Appa) and Lesson recursion (Iroh Grand Lotus)
- Full shock-land mana base — zero gates; five shocks + three checks
- Artifact/enchantment removal via Generous Gift and Return to Nature — v2's biggest gap closed
- EDHRec Avatar staples in: Sokka, Steadfast Appa, Toph First Metalbender
- 17 ramp sources; Cascading Cataracts + 14 basics for post-flip casting
- Greaves + Boots commander protection; ~92% commander synergy

**Key Weaknesses:**
- Waterbend raw source count is lowest at K=7 (vs v2's K=8) — monitor in playtesting
- No graveyard hate
- No tutors; relies on draw and Remora
- Return to Nature partially redundant with Generous Gift
- 7 always-tapped TLA duals
- Commander tax spiral still possible after 3+ removals

---

## Detailed Breakdown

| Criterion | Score | Notes |
|-----------|-------|-------|
| Mana Base | 9/10 | Full shocks; zero gates |
| Ramp | 9/10 | 17 sources; unchanged |
| Card Draw | 8/10 | Sokka engine; −2 burst sorceries |
| Interaction | 8.5/10 | Gift + Return to Nature + Swords + 2 wipes |
| Win Conditions | 8/10 | Clear primary; Sokka combat boost |
| Synergy | 8.5/10 | EDHRec Avatar gap closed |
| Curve | 8/10 | Low avg CMC |
| Type Balance | 8/10 | 24 creatures; 11 Lessons |
| Resilience | 7.5/10 | Permanent removal; no gy hate |
| Power Level | 8/10 | Polished Bracket 3 |
| **Total** | **7.7/10** | +0.4 vs v2 |

---

## Recommendations

### Medium Priority

| Add | Replace | Reason |
|-----|---------|--------|
| Teferi's Ageless Insight | Return to Nature | Doubles all draws; Gift covers most permanent types |
| Relic of Progenitus or Soul-Guide Lantern | Wayfarer's Bauble | Graveyard hate; Bauble is slowest ramp |
| Katara, Bending Prodigy | Spirit Water Revival | Only if Ally density > transform probability; worse same-turn activation |
| Breeding Pool or Steam Vents | TLA sac dual (lowest impact) | Further untapped fixing |

### Low Priority / Optional

| Add | Notes |
|-----|-------|
| Rhystic Study | Game Changer; only if table allows |
| Teferi's Protection | Game Changer; commander tax insurance |
| Hakoda, Selfless Commander | ~56% EDHRec; Ally protection |

### No action needed

- Shock land upgrades — complete for gate slots
- EDHRec Avatar staples (Sokka, Steadfast Appa, Toph FM) — in deck
- Artifact/enchantment removal — addressed

---

## Red Flags

1. **Waterbend K = 7** — Lowest raw count. Spirit Water Revival keeps K at 7 (vs K=6 if it were cut for Generous Gift). Waterbender Ascension and Katara Hope remain primary activators.

2. **Commander tax vulnerability** — Mitigated by Boots + Greaves but not eliminated.

3. **No graveyard interaction** — One Relic of Progenitus fixes this.

4. **Firebend still combat-locked** — Fire Nation Palace and Firebender Ascension token remain critical; Generous Gift helps vs stax.

5. **Lesson count 11** — Gran-Gran/Lion-Turtle 3-Lesson threshold slightly slower; still reliable. **Firebending Lesson** is the best add if you want 12 Lessons back.

6. **Gift + Return to Nature overlap** — Both answer enchantments; acceptable redundancy for Bracket 3 tables running mixed permanent types.

---

## Power Level: Bracket 3

**Estimated bracket: Upgraded (3) — 0 Game Changers**

**Pregame statement:** "Bracket 3, no Game Changers, upgraded Avatar Aang midrange with Mystic Remora, dual board wipes, and full shock-land mana."

---

## Cross-Links

- [aang-master-of-elements-v3.md](aang-master-of-elements-v3.md) — deck list
- [v2-analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-analysis.md) — prior analysis
- [purchased-cards-swap-analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md) — swap rationale implemented in v3
- [aang-master-of-elements-v3-transform-probability.md](aang-master-of-elements-v3-transform-probability.md) — bending math and Lesson count analysis
- [bracket3-analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-bracket3-analysis.md) — upgrade path (largely implemented)
- [deck-analysis.md](../../deck-analysis/deck-analysis.md) — methodology

---

*Analysis generated from v3 deck list and deck-analysis.md criteria. Compared against v2 baseline (~7.3/10).*
