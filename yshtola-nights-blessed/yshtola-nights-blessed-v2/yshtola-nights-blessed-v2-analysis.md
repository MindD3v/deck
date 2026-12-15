# Y'shtola, Night's Blessed v2 — Spell-slinger Deck Analysis

This document applies the **Spell-slinger Archetype** analysis criteria from `deck-analysis-spell-slinger.md` to the Y'shtola Night's Blessed v2 deck list.

---

## 1. Executive Summary

**Overall viability: Good (6.5/10).** The v2 list is a clear upgrade over the original precon-style build. It is an Esper control/spell-value deck built around Y'shtola’s MV 3+ noncreature triggers (drain + gain) and end-step draw on life loss. The deck now meets or approaches spell-slinger benchmarks in several areas: **counterspells are in range (6 vs. 6–10)**, **card draw is strong (14+ sources)**, **ramp is solid (9 sources)**, and **creature count is on target (17 vs. 5–18)**. Remaining gaps: **instant + sorcery count is still below target (29 vs. 35–50+)**, **land count is slightly high (38 vs. 34–37)**, and **average CMC is above ideal (≈3.2 vs. 2.0–2.8)**. With a few more cheap instants/sorceries and optional land trim, the list could sit comfortably at **7/10** as a focused budget spell-slinger.

**Key strengths:** Strong interaction suite (6 counters, targeted removal, board wipes); excellent draw (cantrips, burst, engines); commander synergy with MV 3+ spells; recursion (Emet-Selch, Torrential Gearhulk); Lyse cost reduction and payoff density.

**Key weaknesses:** Still 6+ spells short of 35+ instant/sorcery target; curve a bit high for optimal chaining; one land over typical; Cut a Deal and Coveted Jewel moved to sideboard but remain available—consider keeping them out of main.

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Y'shtola, Night's Blessed (4 CMC, WUB). Vigilance. (1) At each end step, if a player lost 4+ life this turn, you draw. (2) Whenever you cast a noncreature spell with MV ≥ 3, Y'shtola deals 2 to each opponent and you gain 2 life. Plan: cast MV 3+ noncreature spells to drain and enable end-step draws.
- **Deck identity:** Esper (WUB). Control/value spell-slinger. Payoffs: Archmage Emeritus (draw per spell), G'raha Tia (Hero tokens + counters), Emet-Selch (cast from graveyard), Estinien (counters + draw on combat), Papalymo (ping + gain), Circle of Power (Wizard token + buffs), Transpose (Wizard token on cast from hand), Lyse (cost reduction + double strike).
- **Spell packages:** Cantrips (Consider, Opt, Preordain); draw (Dig Through Time, Into the Story, Treasure Cruise, Frantic Search, Lock and Load, Inspiring Refrain, Phyrexian Arena, Tome of Legends); removal (Swords to Plowshares, Snuff Out, Lethal Scheme, Dismember, Vindicate, Void Rend, Ravenform, Suspended Sentence, Cleansing Nova, Final Judgment); counters (Remove Soul, Counterspell, Negate, Rewind, Unwind, Sublime Epiphany); recursion (Emet-Selch, Torrential Gearhulk).
- **Archetype:** Spell-slinger **hybrid** — reactive (counters, removal) with value engines and incremental damage; improved spell density over v1 but not yet at 35+ instant/sorcery target.

---

### 1. Mana Base Analysis

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Land count | **38** | 34–37 | 1 over; consider cutting one for a spell or utility. |
| Basics | 12 (4 Island, 4 Plains, 4 Swamp) | Enough for fetches/tutors | Solid. |
| Dual/fixing | 26 nonbasic | — | Arcane Sanctum, Command Tower, Path of Ancestry, duals (Choked Estuary, Drowned Catacomb, Glacial Fortress, Isolated Chapel, Port Town, Prairie Stream, Sunken Hollow, etc.), Evolving Wilds, Ash Barrens, Exotic Orchard, pain/slow duals. |
| Utility lands | 3 | — | Demolition Field, Scavenger Grounds. (Temple of the False God in sideboard.) |

**Verdict:** Mana base is **good**. Slightly high land count for the archetype; trimming one land (e.g. a slow dual) would align with 34–37.

---

### 2. Mana Ramp Assessment

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Ramp sources | **9** | 8–11 | In range. |
| At 2 CMC | 7 of 9 | Majority at 2 | Arcane Signet, Talisman ×3, Thought Vessel, Tome of Legends, Relic of Legends, Mind Stone. |
| At 1 CMC | 1 | — | Sol Ring. |
| At 3 CMC | 1 | — | White Auracite adds W but is primarily removal; Relic of Legends (3) taps legends for mana. |

**Breakdown:**
- **Artifact (9):** Sol Ring, Arcane Signet, Talisman of Dominance, Talisman of Hierarchy, Talisman of Progress, Thought Vessel, Tome of Legends, Relic of Legends, Mind Stone.

**Verdict:** Ramp is **solid**. Nine sources, mostly at 2 CMC; Relic of Legends fits the many legends. No change required.

---

### 3. Card Draw & Card Advantage

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Draw/advantage sources | **~14+** | 10–14 | In range. |

**Repeatable / engine:**
- Y'shtola (draw at each end step if 4+ life lost).
- Archmage Emeritus (magecraft: draw per instant/sorcery cast or copy).
- Alphinaud Leveilleur (draw on second spell each turn).
- Tome of Legends (page counters when commander enters/attacks; pay 1 to draw).
- Phyrexian Arena (extra card per draw step, lose 1 life).

**Burst / one-shot:**
- Consider, Opt, Preordain (cantrips).
- Frantic Search (draw 2, discard 2, untap up to 3 lands).
- Treasure Cruise (delve, draw 3).
- Dig Through Time (delve; look at 7, put 2 in hand).
- Into the Story (draw 4 if an opponent has 7+ cards in graveyard).
- Lock and Load (draw 1 + 1 per other instant/sorcery this turn; Plot).
- Inspiring Refrain (draw 2; Suspend 3—2U).
- Transpose (draw 1, discard 1; creates Wizard if cast from hand).
- Circle of Power (draw 2, lose 2 life; Wizard token; Wizards get +1/+0 lifelink).

**Other:**
- Krile Baldesion (return creature from graveyard to hand, once per turn, MV match).
- Urianger Augurelt (life gain; arcanum exile/play from exile).
- Mind Stone (sac to draw).

**Verdict:** Draw is **strong**. Cantrips, burst, and engines all present; no mainboard Cut a Deal or Coveted Jewel, which avoids antisynergy.

---

### 4. Interaction & Removal

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Counterspells | **6** | 6–10 | In range. Remove Soul, Counterspell, Negate, Rewind, Unwind, Sublime Epiphany. |
| Targeted removal | **10+** | — | Swords to Plowshares, Dismember, Snuff Out, Lethal Scheme, Murderous Rider // Swift End, Vindicate, Void Rend, White Auracite, Suspended Sentence, Ravenform. |
| Board wipes | **2** | 2–4 | Cleansing Nova, Final Judgment. (Crux of Fate in sideboard.) |
| Artifact/enchantment | 2+ | — | Cleansing Nova (mode), Vindicate, Void Rend, White Auracite, Ravenform. |

**Verdict:** **Major improvement over v1.** Six counterspells meet the 6–10 band; targeted removal and flexibility are good. Optional: add one more board wipe from sideboard (e.g. Crux of Fate) if meta demands it.

---

### 5. Win Conditions & Game Plan Coherence

| Element | Result |
|---------|--------|
| Primary win | **Incremental damage + value** — Y'shtola pings (2 per MV 3+ noncreature spell), Papalymo pings, Circle of Power token pings, Exsanguinate (X drain), G'raha Tia/Summon tokens. |
| Backup | Combat (Estinien, Hraesvelgr, tokens); Entreat the Angels (X 4/4 Angels, Miracle); Torrential Gearhulk + instant from graveyard; Rite of Replication (sideboard, kicked). |
| Plan A vs B | Plan A: cast MV 3+ noncreature spells to drain and draw at end step; control with counters and removal. Plan B: grind with recursion (Emet-Selch, Torrential Gearhulk) and value creatures; finish with Exsanguinate or Entreat the Angels. |
| Combat | Relevant (legendary beaters, tokens, Estinien draw). |

**Verdict:** **Coherent.** Clear plan (cast spells → drain → draw) with backup finishers (Exsanguinate, Entreat the Angels) and recursion. Entreat the Angels is a strong addition over v1.

---

### 6. Synergy & Card Quality

| Element | Result |
|---------|--------|
| Commander synergy | **Strong.** Most noncreature spells are MV 3+ or support casting them: Dig Through Time, Into the Story, Treasure Cruise, Sublime Epiphany, Cleansing Nova, Final Judgment, Exsanguinate, Lethal Scheme, Void Rend, Vindicate, Inspiring Refrain, Lock and Load, Circle of Power, Transpose, etc. Cantrips (Consider, Opt, Preordain) don’t trigger Y'shtola’s drain but enable Archmage Emeritus and second-spell payoffs. Equipment (Astrologian's Planisphere, Blue Mage's Cane, Reaper's Scythe) don’t trigger Y'shtola but support Wizard/Job themes. |
| Internal synergy | Spell payoffs (Archmage Emeritus, G'raha, Emet-Selch, Papalymo, Estinien, Lyse) + spell density; recursion (Emet-Selch, Torrential Gearhulk) + instants/sorceries in graveyard; Lyse cost reduction + multiple spells per turn. |
| Dead/slow cards | Few. Lock and Load and Inspiring Refrain are situational (turn/build-up). Temple of the False God in sideboard. Overall list is focused. |

**Verdict:** **Good synergy and quality.** High percentage of deck supports commander and spell-based plan.

---

### 7. Mana Curve Distribution

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Avg CMC (nonlands) | **~3.2** | 2.0–2.8 | Above target; several 4–8 CMC spells (Treasure Cruise, Dig Through Time, Into the Story, Sublime Epiphany, Cleansing Nova, Final Judgment, Entreat the Angels, Torrential Gearhulk). Delve/conditional cost reduce effective cost. |
| Curve shape | Many at 1–3 CMC | Majority 1–3 | Cantrips and counters at 1–2; creatures and key spells at 2–4; finishers at 5–8. |
| Cantrip density | Good | — | Consider, Opt, Preordain at 1 CMC; Frantic Search at 3. |

**Verdict:** Curve is **acceptable but high**. Adding a few more 1–2 CMC instants/sorceries (e.g. Ponder, Brainstorm, or another cheap counter) would lower average CMC and improve chain potential.

---

### 8. Card Type Balance (Spell-slinger Specific)

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Creature count | **17** | 5–18 | In range. |
| Instant count | **19** | 15–25+ | In range. |
| Sorcery count | **10** | 15–25+ | Low; sorceries are the main gap. |
| **Instant + Sorcery** | **29** | **35–50+** | **Below target** (≈45–55% of nonland). Need ~6+ more spells. |
| Artifacts | 13 | 8–15 | In range (rocks + equipment + White Auracite). |
| Enchantments | 3 | 3–8 | In range (Phyrexian Arena, Eye of Nidhogg, Ophidian Eye). |
| Lands | 38 | 34–37 | 1 over. |

**Verdict:** **Largest gap remains instant + sorcery count (29 vs. 35–50+).** Adding 6+ instants/sorceries (e.g. Ponder, Brainstorm, Fact or Fiction, another removal or counter) would bring the list in line with the archetype and improve triggers for Y'shtola and Archmage Emeritus.

---

### 9. Resilience & Protection

- **Commander protection:** Counterspells (6) protect key turns; Thancred Waters (indestructible for another legendary); no Boots/Greaves in main—could add from sideboard or consider for meta.
- **Graveyard interaction:** Emet-Selch (cast instants/sorceries from graveyard); Torrential Gearhulk (flashback instant); Delve (Treasure Cruise, Dig Through Time) uses graveyard as resource. Scavenger Grounds (mainboard) for opponent graveyard hate.
- **Recursion:** Emet-Selch and Torrential Gearhulk provide strong spell recursion; Krile returns creatures.
- **Backup payoffs:** Multiple draw and damage payoffs (Archmage Emeritus, Alphinaud, Papalymo, Circle of Power, Transpose) so deck can still advance if one is removed.

**Verdict:** **Adequate to good.** Recursion and redundancy are present; optional: add Lightning Greaves or Swiftfoot Boots if commander is frequently removed.

---

### 10. Power Level Assessment

- **Budget:** List uses accessible staples (Counterspell, Negate, Swords to Plowshares, Talismans, Phyrexian Arena, etc.) and FFXIV/Commander cards; no high-cost reserve-list or cEDH-only pieces.
- **Competitive viability:** Suited for **focused (5–6)** to **optimized casual (6–7)** tables. Not cEDH; can hold its own in spell-slinger–friendly metas.
- **Meta:** Strong vs. creature-heavy and midrange; can struggle vs. very fast combo without more early interaction or speed.
- **Salt score:** Low to moderate. No extra turns or heavy stax; Exsanguinate and incremental drain are fair; counters and removal are standard.

**Verdict:** **Power level ~6–6.5/10.** Focused budget spell-slinger; can reach ~7/10 with more spells and optional land trim.

---

## 3. Recommendations

### Add (priority order)

1. **6+ more instants and/or sorceries** to reach 35+ total (target 35–50+):
   - **Ponder** — 1 CMC, dig + trigger.
   - **Brainstorm** — 1 CMC, instant, synergy with shuffle (e.g. fetch lands).
   - **Fact or Fiction** — 5 CMC instant, strong draw and graveyard fill for Emet-Selch/Torrential Gearhulk.
   - **One more counter** — e.g. **Mana Leak**, **Dispel**, or **Swan Song** (keeps counter count in 6–10 while adding a spell).
   - **One more removal or bounce** — e.g. **Cyclonic Rift** (if budget allows), **Resculpt**, or **Infernal Grasp**.

2. **Consider trimming one land** (38 → 37) to align with 34–37:
   - Cut a slow or redundant dual (e.g. **Contaminated Aquifer**, **Idyllic Beachfront**, or **Sunlit Marsh**) for one of the spells above.

3. **Optional:** **Lightning Greaves** or **Swiftfoot Boots** — protect Y'shtola and key creatures; can replace a lower-impact slot or come from sideboard.

### Cut / Sideboard (optional)

- **Temple of the False God** — already in sideboard; keep out of main unless meta is very slow.
- **Cut a Deal** / **Coveted Jewel** — in sideboard; avoid mainboard if you want to minimize giving opponents cards.
- No mandatory cuts; if adding 6+ spells and 1 protection piece, consider cutting **one** of: **Suspended Sentence** (narrow), **Ravenform** (artifact/creature only), or **Inspiring Refrain** (slow without suspend) for a more versatile or lower-CMC spell.

### Sideboard usage

- **Crux of Fate** — bring in vs. Dragon-heavy or when a third board wipe is needed.
- **Rite of Replication** — strong clone finisher; consider mainboard if you want a second big spell payoff.
- **Propaganda** / **Authority of the Consuls** — vs. go-wide or aggressive metas.
- **Archaeomancer's Map** — when you need more land drops and have basics.

---

## 4. Power Level

**Estimated: 6–6.5/10 (focused budget spell-slinger).**

- **Justification:** Meets or nears targets for ramp (9), draw (14+), counters (6), and creatures (17). Falls short on instant+sorcery count (29 vs. 35+) and average CMC (~3.2 vs. 2.0–2.8). Strong game plan, good interaction, and recursion; with 6+ more spells and optional land/protection tweaks, can reach **7/10**.

---

## 5. Red Flags

1. **Instant + sorcery count (29)** — Below 35–50+ target; limits trigger density for Y'shtola and Archmage Emeritus. **Mitigation:** Add 6+ instants/sorceries as in Recommendations.
2. **Land count (38)** — One above 34–37. **Mitigation:** Cut one land for a spell or utility.
3. **No dedicated commander protection** — Y'shtola can be removed before generating value. **Mitigation:** Counterspells help; optional Greaves/Boots if meta is removal-heavy.
4. **High-CMC finishers** — Treasure Cruise, Dig Through Time, Into the Story, Final Judgment, Entreat the Angels rely on Delve, conditions, or late game. **Mitigation:** Acceptable for current power level; Delve and Miracle reduce effective cost.

No critical “deck fails” issues; list is playable and coherent. Addressing spell count and land count will align the deck with spell-slinger benchmarks and improve consistency.
