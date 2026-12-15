# Y'shtola, Night's Blessed v3 — Spell-slinger Deck Analysis

This document applies the **Spell-slinger Archetype** analysis criteria from `deck-analysis-spell-slinger.md` (updated) to the Y'shtola Night's Blessed v3 deck list.

---

## 1. Executive Summary

**Overall viability: 6.5/10 (focused hybrid spell-slinger, approaching archetype targets).**

The v3 list combines the SLD power upgrades (Demonic Tutor, Cyclonic Rift, Toxic Deluge, Anguished Unmaking) with **6 analysis-driven swaps** that addressed the core structural gap: 6 underperforming permanents were replaced with instants/sorceries, raising the I+S count from 29 → **34** (now within the 32–40 hybrid target). Counterspells rose from 4 → **5** (at hybrid minimum). Creatures dropped from 17 → **16** (closer to the 15 max). Ophidian Eye was re-added, providing a massive draw engine on Y'shtola (~3 draws per qualifying spell).

The deck now meets hybrid spellslinger benchmarks for spell density, counterspells, ramp, and removal. The total card advantage package jumps to **~20+** thanks to Ophidian Eye, Lock and Load, and Inspiring Refrain. Remaining gaps: **cantrips still at 3** (below 6–10 target — no cantrips available in card pool), **zero copy effects** (none available), and **creatures still 1 above** the hybrid max.

**Key strengths:** Premium removal suite (Cyclonic Rift, Toxic Deluge, Anguished Unmaking, Void Rend, Swords to Plowshares); I+S count now in hybrid range (34); Ophidian Eye + Y'shtola draw engine; Demonic Tutor adds consistency; Suspended Sentence provides recurring free removal + Y'shtola triggers; good color fixing.

**Key weaknesses:** Only 3 cantrips (below 6–10 target; no candidates available in card pool); zero copy effects (no Narset's Reversal / Twincast available); 16 creatures (1 above hybrid max); no combo finish; spell recursion at 2 sources (below 3–5 target; Suspended Sentence adds pseudo-recursion via self-suspend).

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Y'shtola, Night's Blessed (4 CMC, WUB Esper). Vigilance. (1) At each end step, if a player lost 4+ life this turn, draw a card. (2) Whenever you cast a noncreature spell with MV ≥ 3, deal 2 damage to each opponent and gain 2 life.
- **Game plan:** Cast MV 3+ noncreature spells to trigger Y'shtola's drain (2 × 3 opponents = 6 life swing per trigger), which also satisfies the 4+ life loss condition for end-step card draw. Control the board with removal and counters, win through accumulated drain, Exsanguinate, or token armies.
- **Archetype:** Spell-slinger **hybrid** (creature-supported) — reactive elements (counters, removal) plus proactive value engines (creature payoffs, incremental damage). The 16-creature package leans this toward the creature-supported end of the spectrum.
- **Substyle identification:** Hybrid, leaning creature-supported. Compares against hybrid targets: Creatures 8–15, Instants 15–22, Sorceries 12–20, Combined I+S 32–40, Counterspells 5–8, Copy effects 2–4, Cantrips 6–10, Spell recursion 3–5.

**Commander trigger audit — MV 3+ noncreature spells (trigger Y'shtola's 2-damage drain):**

| Triggers Y'shtola (MV 3+) | Does NOT trigger (MV < 3) |
|---|---|
| Frantic Search, Transpose, Void Rend, Anguished Unmaking, Snuff Out, Rewind, Into the Story, Sublime Epiphany, Treasure Cruise (MV 8), Dig Through Time (MV 8), Painful Truths, Toxic Deluge, Vindicate, Circle of Power, Final Judgment, Entreat the Angels, Exsanguinate (MV 2+X, triggers at X≥1), **Suspended Sentence**, **Dismember**, **Lock and Load**, **Inspiring Refrain** | Consider, Opt, Swords to Plowshares, Silence, Counterspell, Cyclonic Rift (MV 2), Feed the Swarm, Unwind, Preordain, Damn, Prismatic Ending, Demonic Tutor, **Negate** |

**~21 of 34 I+S trigger Y'shtola (62%)**, while 13 do not. The analysis-driven swaps improved this ratio slightly (up from 59%). All 4 new instants/sorceries that replaced permanents have MV 3+, directly feeding Y'shtola's drain trigger. The cheap spells still trigger other payoffs (Archmage Emeritus, Papalymo, Estinien, etc.).

---

### 1. Mana Base Analysis

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Land count | **36** | 34–37 | In range. Description says 37 but actual count is 36 (Contaminated Aquifer removed from v2's 38, plus one additional land appears to have been cut). |
| Basics | 12 (4 Island, 4 Plains, 4 Swamp) | Adequate for tutors/fetches | Balanced across all three colors. |
| Dual/fixing | 24 nonbasic | — | Arcane Sanctum, Command Tower, Path of Ancestry, check lands (Drowned Catacomb, Glacial Fortress, Isolated Chapel), reveal lands (Choked Estuary, Port Town, Shineshadow Snarl), battle lands (Prairie Stream, Sunken Hollow), filter lands (Fetid Heath, Sunken Ruins), slow duals (Darkwater Catacombs, Desolate Mire, Skycloud Expanse), typed duals (Idyllic Beachfront, Sunlit Marsh), Exotic Orchard, Underground River, Evolving Wilds, Ash Barrens. |
| Utility lands | 2 | — | Demolition Field (land destruction), Scavenger Grounds (graveyard hate). |
| MDFCs | **0** | 2–4 recommended | Missed opportunity to increase effective spell density. |
| ETB tapped | **8–10** | Minimize | Arcane Sanctum, Idyllic Beachfront, Sunlit Marsh, Path of Ancestry, Evolving Wilds always tapped; Prairie Stream, Sunken Hollow conditional. This is a significant tempo cost for a deck that wants to curve out. |

**Verdict: 6/10 — Adequate.** Land count is in range (36). Color balance is good with production across all three colors. The lack of MDFCs and the high count of ETB-tapped lands (8–10) are the main weaknesses; spellslinger wants all its mana available on curve to deploy ramp turn 2, commander turn 4, and start chaining spells immediately.

---

### 2. Mana Ramp Assessment

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Ramp sources (total) | **10** | 10–13 | At the floor of the target. |
| At 1 CMC | 1 | — | Sol Ring. |
| At 2 CMC | 8 | Majority at 2 ✓ | Arcane Signet, Talisman ×3, Thought Vessel, Fellwar Stone, Mind Stone, Tome of Legends (draws, also ramp via page counters — borderline). |
| At 3 CMC | 1 | — | Relic of Legends (taps legendary creatures for mana). |

**Breakdown:**
- **Artifact ramp (10):** Sol Ring, Arcane Signet, Talisman of Dominance, Talisman of Hierarchy, Talisman of Progress, Thought Vessel, Fellwar Stone, Mind Stone, Relic of Legends, (White Auracite produces W but is primarily removal — not counted).
- **Spell-based ramp:** 0 (Esper has limited options; understandable).
- **Rituals:** 0 (not typical for Esper hybrid).
- **Cost reducers (3 creature-based):** Lyse Hext (noncreature spells cost {1} less), Alisaie Leveilleur (second spell costs {2} less), Emet-Selch (graveyard spells cost {2} less). These are above the 0–2 recommended count, but all three also serve as payoff creatures, so they earn their slots on their own merits.

**v3 improvement:** Fellwar Stone added (replacing Contaminated Aquifer land slot in effect), bringing ramp from 9 to 10.

**Verdict: 7/10 — Good.** 10 sources hits the floor of the 10–13 target. Excellent ramp curve (90% at 1–2 CMC). Relic of Legends synergizes well with the 13+ legendary creatures. Adding 1–2 more rocks (e.g., Dimir Signet or Orzhov Signet) or a virtual ramp spell would provide more cushion.

---

### 3. Card Draw & Card Advantage

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Draw engines (repeatable) | **7–9** | 3–6 | Y'shtola (end step draw), Archmage Emeritus (magecraft), Alphinaud (2nd spell draw), Phyrexian Arena, Tome of Legends, Urianger (play from exile), **Ophidian Eye** (~3 draws per qualifying spell on Y'shtola), **Inspiring Refrain** (recurring draw 2 every 3 turns from suspend). **Above target.** |
| Burst draw | **7** | 3–5 | Frantic Search, Treasure Cruise, Dig Through Time, Into the Story, Painful Truths, Circle of Power, **Lock and Load** (draw 1 + 1 per other I+S cast this turn). |
| Cantrips | **3** | **6–12** | Consider, Opt, Preordain. **Still below minimum** (no cantrips available in card pool to add). |
| Total card advantage package | **~20+** | **16–24+** | **Now in range**, driven primarily by Ophidian Eye + Y'shtola synergy. |

**Draw engines detail:**
- **Ophidian Eye** — the standout addition. Enchant Y'shtola: each MV 3+ spell triggers Y'shtola dealing 2 damage to each of 3 opponents = 3 separate damage events = **3 card draws per qualifying spell**. Flash deployment. This single card transforms the deck's card advantage position.
- **Y'shtola** — conditional (needs 4+ life lost by any player); reliable once she's triggering drain.
- **Archmage Emeritus** — excellent; draws on every instant/sorcery cast or copy (magecraft).
- **Alphinaud Leveilleur** — draws on 2nd spell each turn; depends on casting multiple spells.
- **Phyrexian Arena** — reliable 1 card/turn.
- **Tome of Legends** — requires commander entering/attacking; then pay 1 + tap to draw.
- **Inspiring Refrain** — draws 2 and self-suspends; comes back every 3 turns for free. When cast from suspend, MV is still 5 — triggers Y'shtola's drain for free. Persistent recurring value.
- **Urianger Augurelt** — virtual draw (play from exile); requires tapping each turn to build up exiled cards.

**Burst draw detail:**
- **Frantic Search** (3 CMC) — draw 2, discard 2, untap 3 lands; triggers Y'shtola. Excellent.
- **Treasure Cruise** (1 effective CMC) — draw 3 with Delve; MV 8 triggers Y'shtola.
- **Dig Through Time** (2 effective CMC) — look 7 keep 2; MV 8 triggers Y'shtola.
- **Into the Story** (4 effective CMC) — draw 4; MV 7 triggers Y'shtola.
- **Painful Truths** (3 CMC) — converge draw 3 in Esper; triggers Y'shtola. Strong v3 addition.
- **Circle of Power** (4 CMC) — draw 2 + Wizard token; triggers Y'shtola.

**Cantrips (critical gap):**
Only Consider, Opt, and Preordain at 3 total. The hybrid target is 6–10. Missing staples: **Ponder, Brainstorm, Serum Visions, Thought Scour, Gitaxian Probe, Impulse**. With only 3 cantrips, the deck cannot reliably smooth early draws, trigger payoffs cheaply, or chain spells together. This is the single biggest structural weakness.

**Verdict: 7/10 — Strong draw, weak cantrips.** Ophidian Eye on Y'shtola is a powerhouse draw engine (~3 cards per qualifying spell). Lock and Load rewards spell chaining, and Inspiring Refrain recurs for free every 3 turns. Total card advantage package of ~20+ now meets the 16–24+ target. The remaining weakness is cantrips at 3 (below 6–10 minimum), which limits early-game consistency and cheap spell triggers — but the available card pool had no cantrips to add.

---

### 4. Interaction & Removal

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Counterspells | **5** | 5–8 (hybrid) | Counterspell, Negate, Rewind, Unwind, Sublime Epiphany (modal). **At hybrid minimum.** Negate re-added in analysis-driven swaps. |
| Targeted removal | **11** | — | Swords to Plowshares, Snuff Out, Dismember, Suspended Sentence, Feed the Swarm, Void Rend, Anguished Unmaking, Vindicate, Prismatic Ending, Murderous Rider (Swift End), Cyclonic Rift (single-target mode). |
| Board wipes | **4** | 2–3 (hybrid) | Damn (overload), Toxic Deluge, Final Judgment, Cyclonic Rift (overload). Above target. |
| Artifact/enchantment answers | **5** | 2–3+ | Feed the Swarm (enchantment), Void Rend, Anguished Unmaking, Vindicate, Prismatic Ending — all hit artifacts and/or enchantments. Excellent coverage. |
| Total interaction | **~15** | 10–14 | At or slightly above the ceiling. |

**v3 changes to interaction:**
- **Gained:** Cyclonic Rift (premium board wipe + targeted bounce), Anguished Unmaking (exile any nonland), Toxic Deluge (flexible wipe), Damn (targeted or mass), Prismatic Ending (efficient exile), Feed the Swarm (enchantment removal in black!), Silence (proactive protection).
- **Lost:** Remove Soul, Negate (counters), Dismember (removal), Lethal Scheme (removal), Ravenform (removal), Suspended Sentence, Cleansing Nova (board wipe).

**Analysis-driven swap additions:** Negate re-added (counter count 4 → 5), Dismember (efficient removal, Phyrexian mana synergy with Y'shtola's life-loss draw), Suspended Sentence (recurring removal + 3 life loss to opponent + self-suspend for free future triggers).

**Verdict: 8/10 — Strong across the board.** The removal package is premium quality. The board wipes are excellent (Toxic Deluge, Cyclonic Rift, Final Judgment). Counterspells at 5 now meet the hybrid minimum. Dismember provides efficient instant-speed removal (and paying 4 life can trigger your own end-step draw). Suspended Sentence recurs every 3 turns for free removal + Y'shtola triggers. Silence protects critical turns proactively.

---

### 5. Win Conditions & Game Plan Coherence

| Element | Result |
|---------|--------|
| Primary win | **Incremental drain** — Y'shtola deals 2 to each opponent per MV 3+ noncreature spell. Over 5 qualifying spells: 30 total life drained (10 per opponent). Papalymo adds 1 per noncreature spell. Wizard tokens from Transpose/Circle of Power add 1 per noncreature spell each. |
| Backup win | **Exsanguinate** (X-spell drain finisher); **Entreat the Angels** (Miracle for 4/4 flying tokens); combat via Estinien (growing voltron), Lyse (prowess double-strike), Hraesvelgr (makes creatures unblockable), G'raha Tia tokens. |
| Plan A vs B | Plan A: cast MV 3+ spells → drain → draw at end step → repeat. Plan B: grind with recursion (Emet-Selch, Torrential Gearhulk) and win via Exsanguinate or token swarm. |
| Combo | **None.** No infinite combos or deterministic kills. |
| Copy effects | **None.** No Fork/Twincast/Doublecast to amplify spells or scale wins. |

**Analysis:**
The deck's win plan is coherent but slow. Y'shtola's 2-damage trigger means you need to cast ~5 qualifying spells to deal 10 to each opponent (before accounting for their life gain or your other damage). That's achievable over several turns, but against focused decks that threaten wins by turns 6–8, the pace may be too slow without a combo finish.

Exsanguinate is the cleanest finisher — at X=10 with 3 opponents, it drains 30 and gains 30. With Lyse's cost reduction and Alisaie's discount, big X values are achievable. But there's only 1 tutor (Demonic Tutor) to find it.

**The absence of copy effects is notable.** A single Fork copying an Exsanguinate for X=10 would double the kill potential. Copy effects also serve as pseudo-counterspells (Narset's Reversal) and value amplifiers on draw spells. This is a significant gap for the archetype.

**Verdict: 5/10 — Coherent but lacks a decisive closer.** The incremental plan works but is slow. Exsanguinate is the best finisher but with only 1 tutor and no copy effects to double it, the deck relies on grinding. Falls into the "no closer" pitfall from the analysis criteria.

---

### 6. Synergy & Card Quality

| Element | Result |
|---------|--------|
| Commander synergy | **Good.** ~59% of I+S trigger Y'shtola's MV 3+ drain. The remaining 41% still trigger other payoffs (Archmage Emeritus, Papalymo, Estinien, G'raha Tia, etc.). |
| Internal synergy | **Strong among creatures.** 12 of 16 creatures care about noncreature spells: Archmage Emeritus, Alphinaud, Alisaie, Estinien, G'raha Tia, Hraesvelgr, Krile, Lyse, Papalymo, Thancred, Good King Mog. Ophidian Eye on Y'shtola creates a powerful draw loop with MV 3+ spells. Suspended Sentence self-recurs for free triggers. |
| Dead/underperforming cards | **Fewer after swaps.** The 4 worst offenders (Reaper's Scythe, Blue Mage's Cane, Ardbert, Eye of Nidhogg) have been cut. Remaining borderline cards: some 5-CMC creatures (Hraesvelgr, Thancred) are expensive but provide meaningful utility (unblockable, indestructible). |
| Card efficiency | Several high-CMC creatures (Hraesvelgr 5, Thancred 5, Good King Mog 5, Torrential Gearhulk 6) compete for the same mana as the commander and key spells. |
| Tutors | **1** (Demonic Tutor). Low for consistency. |

**v3 card quality improvements:**
- Demonic Tutor replaces a weaker spell — massive consistency upgrade.
- Cyclonic Rift, Toxic Deluge, Anguished Unmaking are premium-tier interaction.
- Painful Truths is excellent in 3-color (draw 3 for 3 mana + 3 life).
- Silence enables protected combo turns.

**Verdict: 7/10 — Good card quality, dead weight removed.** The analysis-driven swaps cut the 4 worst offenders and replaced them with synergistic spells. Ophidian Eye is one of the highest-synergy cards possible with Y'shtola. The FFXIV creature package retains strong internal synergy with fewer dilution cards.

---

### 7. Mana Curve Distribution

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Avg CMC (nonlands, raw) | **~3.06** | 2.0–2.8 | Above target. |
| Avg CMC (effective, with Delve) | **~2.75** | 2.0–2.8 | At the ceiling of the target. |
| 1 CMC | 7 (11%) | — | Consider, Opt, Swords to Plowshares, Silence, Preordain, Prismatic Ending, Sol Ring. |
| 2 CMC | 21 (33%) | — | Bulk of the deck: 10 artifacts, 4 creatures, 4 instants, 3 sorceries. |
| 3 CMC | 17 (27%) | — | 4 instants, 3 sorceries, 3 artifacts, 2 enchantments, 5 creatures. |
| 4 CMC | 8 (13%) | — | 2 instants, 1 sorcery, 1 artifact, 4 creatures. |
| 5+ CMC | 10 (16%) | Few finishers | 3 instants (7–8 CMC raw), 2 sorceries, 5 creatures. |
| 1–3 CMC % | **71%** | Majority | Good. |

**Breakdown:**
The curve is acceptable but top-heavy compared to spellslinger ideals. The creature package pulls the average up (avg creature CMC = 3.53). The spell package alone has a lower effective average thanks to Delve on Treasure Cruise and Dig Through Time.

**Verdict: 6/10 — Acceptable but high.** Raw CMC 3.06 is above the 2.0–2.8 target; effective CMC ~2.75 just barely fits. Adding more 1-CMC cantrips (Ponder, Brainstorm) would lower the average and improve spell chain potential significantly.

---

### 8. Card Type Balance (Spell-slinger Specific)

| Metric | Result | Target (Hybrid) | Status |
|--------|--------|-----------------|--------|
| Creatures | **16** | 8–15 | Above by 1 (improved from 17) |
| Instants | **21** | 15–22 | ✓ In range (+3: Negate, Dismember, Suspended Sentence) |
| Sorceries | **13** | 12–20 | ✓ **Now in range** (+2: Lock and Load, Inspiring Refrain) |
| Combined I+S | **34** | **32–40** | ✓ **Now in range** (up from 29) |
| Artifacts | **11** | 8–15 | ✓ In range (down from 15) |
| Enchantments | **2** | 3–8 | Below (minor; Ophidian Eye replaced Eye of Nidhogg) |
| Copy effects | **0** | **2–4** | Still absent (none available in card pool) |
| Counterspells | **5** | 5–8 | ✓ **At minimum** (Negate re-added) |
| Cantrips | **3** | **6–10** | Still below (none available in card pool) |
| Spell recursion | **2+** | 3–5 | Below (Emet-Selch, Torrential Gearhulk; Suspended Sentence self-recurs) |
| Board wipes | **4** | 2–3 | Above (minor) |
| Lands | **36** | 34–37 | ✓ In range |

**Resolved gaps (via analysis-driven swaps):**

1. **Combined I+S (29 → 34):** Now within the 32–40 hybrid target. The 6 swaps replaced permanents with 5 instants/sorceries plus 1 enchantment (Ophidian Eye), netting +5 to I+S count. Sorceries also entered the 12–20 range (11 → 13).
2. **Counterspells (4 → 5):** Negate re-added, meeting the hybrid minimum.
3. **Creatures (17 → 16):** Ardbert cut. Still 1 above the 15 max but improved.
4. **Artifacts (15 → 11):** Four equipment/artifacts cut, bringing the count comfortably within range.

**Remaining gaps (limited by available card pool):**

1. **Cantrips (3 vs. 6–10):** No cantrips beyond Consider/Opt/Preordain were available to add. Future purchases (Ponder, Brainstorm, Impulse) would address this.
2. **Copy effects (0 vs. 2–4):** No copy spells in available pool. Future purchases (Narset's Reversal, Twincast) would address this.

**Verdict: 6/10 — Significantly improved, key gaps remaining.** I+S count of 34 (53% of nonland cards) now sits within the hybrid target. The biggest structural issue from v2/pre-swap v3 is resolved. The remaining gaps (cantrips, copy effects) require new card acquisitions.

---

### 9. Resilience & Protection

| Element | Result | Target | Notes |
|---------|--------|--------|-------|
| Commander protection | Thancred Waters (indestructible), 5 counterspells, Silence | — | No boots/greaves. |
| Spell recursion | **2 + pseudo** (Emet-Selch, Torrential Gearhulk; Suspended Sentence self-recurs) | 3–6 | Below minimum, but Suspended Sentence adds recurring value. |
| Graveyard hate (for opponents) | Scavenger Grounds | — | Single source. |
| Backup win conditions | 4+ (Exsanguinate, Entreat the Angels, token army, Estinien/Lyse combat) | 2–4 | In range. |

**Spell recursion detail:**
- **Emet-Selch** — cast I+S from graveyard when opponents lose life; spells cost {2} less from graveyard. Excellent but requires opponents to have lost life that turn.
- **Torrential Gearhulk** — flash, cast instant from graveyard for free on ETB. One-shot recursion.
- **Missing:** Snapcaster Mage, Mission Briefing, Past in Flames, Underworld Breach, Mizzix's Mastery, or flashback spells. With only 2 recursion sources, a failed Exsanguinate or countered critical spell has limited recovery options.

**Additionally:**
- **Krile Baldesion** returns creatures (not spells) from graveyard.
- **Suspended Sentence** self-exiles with suspend counters after each cast, coming back every 3 turns for free removal + Y'shtola trigger. Not traditional spell recursion but provides recurring spell casts from exile.
- **Inspiring Refrain** similarly self-suspends, providing recurring free draw + Y'shtola trigger.

**Verdict: 6/10 — Improved resilience.** Spell recursion is still technically at 2 dedicated sources (below 3–6), but Suspended Sentence and Inspiring Refrain self-recur from exile, providing persistent value that resembles recursion functionally. 5 counterspells (up from 4) improve protection of critical turns.

---

### 10. Power Level Assessment

| Metric | Assessment |
|--------|------------|
| Budget | Mid-range. Includes Demonic Tutor (~$35), Cyclonic Rift (~$25), Toxic Deluge (~$15) alongside FFXIV precon cards. |
| Competitive viability | **6–7 (focused to optimized casual).** Holds its own at casual and focused tables. |
| Meta matchups | Strong vs. creature-heavy midrange (excellent removal, Suspended Sentence recurring). Improved vs. fast combo (5 counters + Silence). Weak vs. stax (limited answers for enchantments like Rule of Law) and graveyard-heavy strategies (only 1 graveyard hate source). |
| Salt score | Low. No extra turns, no storm kills, no stax. Cyclonic Rift and Toxic Deluge may cause mild frustration. |

**Verdict: Power level 6.5/10.** With the analysis-driven swaps, the deck now functions as a legitimate hybrid spellslinger. I+S density is within target, card advantage is strong (especially with Ophidian Eye), and interaction is premium. The remaining gaps (cantrips, copy effects) limit the ceiling but don't prevent the deck from executing its game plan.

---

## 3. Recommendations

### Completed Swaps (analysis-driven)

The following 6 swaps were applied to address the structural gaps identified in the initial analysis:

| OUT | IN | Impact |
|-----|----|--------|
| Reaper's Scythe (artifact) | **Negate** (instant) | +1 I+S, +1 counter (4→5) |
| Blue Mage's Cane (artifact) | **Suspended Sentence** (instant) | +1 I+S, recurring removal + Y'shtola trigger |
| Ardbert (creature) | **Dismember** (instant) | +1 I+S, -1 creature (17→16), efficient removal |
| Eye of Nidhogg (enchantment) | **Ophidian Eye** (enchantment) | Massive draw engine on Y'shtola (~3 draws/spell) |
| Astrologian's Planisphere (artifact) | **Lock and Load** (sorcery) | +1 I+S, burst draw scaling with spell chains |
| Staff of the Storyteller (artifact) | **Inspiring Refrain** (sorcery) | +1 I+S, recurring draw 2 + free Y'shtola trigger |

**Net result:** I+S 29→34, Counters 4→5, Creatures 17→16, Artifacts 15→11.

### Remaining Upgrades (future purchases)

These address the gaps that couldn't be fixed with the available card pool:

**Priority 1 — Cantrips (3 → 6+):**

| Card | CMC | Type | Why |
|------|-----|------|-----|
| **Ponder** | 1 | Sorcery | Premium 1-CMC cantrip; look 3, shuffle option. |
| **Brainstorm** | 1 | Instant | 1-CMC instant cantrip; draw 3, put 2 back. |
| **Impulse** | 2 | Instant | Look 4, keep 1; instant speed. |

**Priority 2 — Copy effects (0 → 2+):**

| Card | CMC | Type | Why |
|------|-----|------|-----|
| **Narset's Reversal** | 2 | Instant | Copies a spell AND bounces the original. Doubles as pseudo-counter. Doubles Exsanguinate for lethal. |
| **Twincast** | 2 | Instant | Copy any instant or sorcery. |

**Priority 3 — High-synergy additions:**

| Card | CMC | Type | Why |
|------|-----|------|-----|
| **Curiosity** | 1 | Enchantment | 67% inclusion in Y'shtola decks on EDHREC. Second copy of the Ophidian Eye effect at 1 CMC. Redundancy for the best synergy in the deck. |
| **Snapcaster Mage** | 2 | Creature (Flash) | Gives flashback to any I+S in graveyard. Raises spell recursion from 2 to 3 (at minimum). |
| **Underworld Breach** | 2 | Enchantment | Recursion engine; replay spells from graveyard. Enables explosive turns. |

---

## 4. Power Level

**Estimated: 6.5/10 (focused hybrid spell-slinger).**

**Justification:** The analysis-driven swaps resolved the core structural gap: I+S count 29→34 (now within 32–40 hybrid target), counters 4→5 (at hybrid minimum), card advantage package ~20+ (above 16–24+ target via Ophidian Eye). Premium card quality (Demonic Tutor, Cyclonic Rift, Toxic Deluge) combined with improved spell density means the deck now functions as a legitimate spellslinger.

**With future purchases (cantrips + copy effects):** The deck could reach **7.5/10** — adding Ponder, Brainstorm, and Narset's Reversal would bring cantrips to 5–6, add copy effect scaling, and further lower the average CMC.

---

## 5. Red Flags

1. **~~Instant + sorcery count 29~~ RESOLVED (now 34).** Analysis-driven swaps brought I+S into the 32–40 hybrid target.

2. **Only 3 cantrips** — Still below the 6–10 minimum. No cantrips were available in the card pool to add. The deck will still feel inconsistent in early turns without cheap spell-cycling. **Mitigation:** Purchase Ponder, Brainstorm, and/or Impulse.

3. **Zero copy effects** — Still absent. No copy spells were available in the card pool. **Mitigation:** Purchase Narset's Reversal and/or Twincast.

4. **~~Counterspells at 4~~ RESOLVED (now 5).** Negate re-added, meeting hybrid minimum.

5. **Commander tension (MV 3+ vs. cheap spells)** — Y'shtola only triggers her damage ability on MV 3+ noncreature spells. ~38% of I+S don't trigger the commander, but they still trigger Archmage Emeritus, Papalymo, and other payoffs. Inherent to the commander design, not a deckbuilding error. The analysis-driven swaps added 4 spells at MV 3+ (Suspended Sentence, Dismember, Lock and Load, Inspiring Refrain), improving the trigger ratio from 59% → 62%.

6. **Ophidian Eye is a high-value target** — The deck is now significantly stronger with Ophidian Eye on Y'shtola, but this creates a vulnerability: opponents who remove the enchantment cut off the primary draw engine. Counterspells and Silence should be held to protect the Ophidian Eye turn when possible.

No critical "deck fails" issues. The deck is now a functioning hybrid spellslinger with a clear game plan and adequate spell density.
