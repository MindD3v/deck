# Y'shtola, Night's Blessed — Spell-slinger Deck Analysis

This document applies the **Spell-slinger Archetype** analysis criteria from `deck-analysis-spell-slinger.md` to the Scions & Spellcraft precon (Y'shtola, Night's Blessed). It also includes a **20-card budget swap** to improve consistency and win rate, informed by community upgrade guides (GatheringGames, Card Kingdom, EDHREC) and precon upgrade searches.

---

## 1. Executive Summary

**Overall viability: Moderate (5.5/10 out of the box).** The deck is an Esper control/spell-value shell that cares about noncreature spells with mana value 3+ (Y'shtola’s drain + gain) and life loss (end-step draw). It has strong commander synergy in places (Emet-Selch, G'raha Tia, Archmage Emeritus, Circle of Power, Transpose) and good removal, but it **underperforms as a spell-slinger list**: low instant+sorcery count (18 vs. 35–50+), very few counterspells (2 vs. 6–10), high creature count (22 vs. 5–18), and several cards that don’t trigger or support Y'shtola. Mana base and ramp are adequate; draw is decent but has some antisynergy (e.g. Cut a Deal giving opponents cards). With the suggested 20-card budget swap (more instants/sorceries, more counters, cuts to low-impact/off-theme cards), consistency and win rate can be raised to a **7/10** budget spell-slinger.

**Key strengths:** Commander payoff when casting MV 3+ noncreature spells; good targeted and mass removal; strong recursion (Emet-Selch, Torrential Gearhulk); several legends that synergize with spells (Lyse, Papalymo, Alphinaud, Alisaie).

**Key weaknesses:** Too few instants/sorceries and counterspells; creature-heavy for the archetype; several slots that don’t trigger Y'shtola or are risky/situational (Coveted Jewel, Cut a Deal, Temple of the False God).

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Y'shtola, Night's Blessed (4 CMC, WUB). Vigilance. (1) At each end step, if a player lost 4+ life this turn, you draw. (2) Whenever you cast a noncreature spell with MV ≥ 3, Y'shtola deals 2 to each opponent and you gain 2 life. Plan: cast MV 3+ noncreature spells to drain and enable end-step draws; life loss can come from you or opponents.
- **Deck identity:** Esper (WUB). Control/value with a spellslinger angle. Payoffs: Archmage Emeritus (draw per spell), G'raha Tia (Hero tokens + counters), Emet-Selch (cast from graveyard), Estinien (counters + draw on combat), Papalymo (ping + gain), Circle of Power (Wizard token + buffs), Transpose (Wizard token on cast from hand).
- **Spell packages:** Draw (Dig Through Time, Into the Story, Cut a Deal, Syphon Mind); removal (Swords, Snuff Out, Lethal Scheme, Vindicate, Void Rend, Cleansing Nova, Final Judgment, Crux of Fate); recursion (Emet-Selch, Torrential Gearhulk); copy (Rite of Replication, Sublime Epiphany). Very few cantrips or cheap counters.
- **Archetype:** Spell-slinger **hybrid** leaning reactive (removal, few counters) with value engines; not yet at the spell density of a dedicated spell-slinger list.

---

### 1. Mana Base Analysis

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Land count | **37** | 34–37 | In range. |
| Basics | 11 (3 Island, 4 Plains, 4 Swamp) | Enough for fetches/tutors | Slightly low basics; deck has few basic land tutors. |
| Dual/fixing | 26 nonbasic | — | Arcane Sanctum, Command Tower, Path of Ancestry, duals (Choked Estuary, Drowned Catacomb, Glacial Fortress, Isolated Chapel, Port Town, Prairie Stream, Sunken Hollow, etc.), Evolving Wilds, Ash Barrens, Exotic Orchard, pain/slow duals. |
| Utility lands | 3 | — | Demolition Field, Scavenger Grounds, Temple of the False God. Temple is inconsistent (needs 5+ lands). |

**Verdict:** Mana base is **adequate**. 37 lands and good fixing. Temple of the False God is a common cut for a basic or a better utility land.

---

### 2. Mana Ramp Assessment

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Ramp sources | **8** | 8–11 | At low end. |
| At 2 CMC | 6 of 8 | Majority at 2 | Arcane Signet, Talisman of Dominance, Talisman of Hierarchy, Talisman of Progress, Thought Vessel, Relic of Legends. |
| At 1 CMC | 1 | — | Sol Ring. |
| At 3 CMC | 1 | — | Archaeomancer's Map (only 4 basic Plains, so often fetches 1–2). |

**Breakdown:**
- **Artifact (7):** Sol Ring, Arcane Signet, Talisman ×3, Thought Vessel, Relic of Legends.
- **Other (1):** Archaeomancer's Map.

**Verdict:** Ramp is **acceptable**. Mostly 2 CMC rocks; Relic of Legends fits the many legends. Adding one more 2 CMC rock (e.g. Mind Stone or Fellwar Stone) would help consistency.

---

### 3. Card Draw & Card Advantage

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Draw/advantage sources | **~11–12** | 10–14 | In range. |

**Repeatable / engine:**
- Y'shtola (draw at each end step if 4+ life lost).
- Archmage Emeritus (magecraft: draw per instant/sorcery cast or copy).
- Alphinaud Leveilleur (draw on second spell each turn).
- Tome of Legends (page counters when commander enters/attacks; pay 1 to draw).

**Burst / one-shot:**
- Cut a Deal (each opponent draws 1, you draw per opponent — **antisynergy**: gives cards to opponents).
- Dig Through Time (delve; look at 7, put 2 in hand).
- Into the Story (draw 4 if an opponent has 7+ cards in graveyard).
- Syphon Mind (each opponent discards 1, you draw per card discarded).
- Coveted Jewel (ETB draw 3; **risky**: can be stolen when you’re attacked unblocked).
- Transpose (draw 1, discard 1; creates Wizard if cast from hand).

**ETB / other:**
- Baleful Strix (ETB draw 1).
- Krile Baldesion (return creature from graveyard to hand, once per turn, MV match).
- Urianger Augurelt (life gain; arcanum exile/draw and cast from exile).

**Verdict:** Draw count is **adequate**. Cut a Deal and Coveted Jewel are common cuts in upgrades; replacing them with one-sided or safer draw (e.g. Phyrexian Arena, Treasure Cruise) improves consistency and avoids helping opponents.

---

### 4. Interaction & Removal

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Counterspells | **2** | 6–10 | **Very low.** Mesmeric Glare (MV ≤3 only), Sublime Epiphany. |
| Targeted removal | **8+** | — | Swords to Plowshares, Snuff Out, Lethal Scheme, Murderous Rider // Swift End, Vindicate, Void Rend, White Auracite, Observed Stasis. |
| Board wipes | **3** | 2–4 | Cleansing Nova, Final Judgment, Crux of Fate. |
| Artifact/enchantment | 2+ | — | Cleansing Nova (mode), Vindicate, White Auracite. |

**Verdict:** **Major weakness.** Only 2 counterspells; spell-slinger lists typically want 6–10. Adding Negate, Counterspell, Remove Soul/Essence Scatter, and 1–2 more (e.g. Mana Leak, Delay) would protect Y'shtola and key turns and better match the archetype.

---

### 5. Win Conditions & Game Plan Coherence

| Element | Result |
|---------|--------|
| Primary win | **Incremental damage + value** — Y'shtola pings (2 per MV 3+ noncreature spell), Papalymo pings, Circle of Power token pings, Exsanguinate (X drain), G'raha Tia/Champions tokens. |
| Backup | Combat (Estinien, Dragons, tokens); Rite of Replication (kicked) for copies; Torrential Gearhulk + instant from graveyard. |
| Plan A vs B | Plan A: cast MV 3+ noncreature spells to drain and draw at end step; control with removal. Plan B: grind with recursion (Emet-Selch, Torrential Gearhulk) and value creatures. |
| Combat | Relevant (legendary beaters, tokens, Estinien draw). |

**Verdict:** **Coherent but slow.** The deck has a clear plan (cast spells → drain → draw), but low spell density and few ways to “go off” make it a long-game deck. More instants/sorceries and a couple of strong finishers (e.g. Entreat the Angels, or more drain) would improve win rate.

---

### 6. Synergy & Card Quality

| Element | Result |
|---------|--------|
| Commander synergy | **Mixed.** Many creatures and equipments don’t trigger Y'shtola (MV 3+ noncreature). Strong synergists: Archmage Emeritus, Circle of Power, Transpose, Dig Through Time, Into the Story, Sublime Epiphany, Cleansing Nova, Final Judgment, Exsanguinate, Syphon Mind, Rite of Replication, Lethal Scheme, Void Rend, Vindicate, Crux of Fate, Lingering Souls (MV 3). Weak/non-triggers: Baleful Strix, Hermes (creature), Sage's Nouliths (equipment), Dancer's Chakrams, Champions from Beyond (token focus), Coveted Jewel (artifact, no cast trigger). |
| Internal synergy | Spell payoffs (Archmage Emeritus, G'raha, Emet-Selch, Papalymo, Estinien, Lyse) + MV 3+ spells; recursion (Emet-Selch, Torrential Gearhulk) + instants/sorceries in graveyard. |
| Dead/slow cards | Coveted Jewel (can hand card advantage to opponents), Cut a Deal (draws opponents cards), Temple of the False God (inconsistent), Hypnotic Sprite/Mesmeric Glare (narrow counter), Rite of Replication (expensive if kicked), Archaeomancer's Map (few basic Plains), some token-only cards with little token support. |

**Verdict:** **Improvement potential.** Cutting cards that don’t trigger Y'shtola or that help opponents, and adding MV 3+ instants/sorceries and more counters, would raise synergy and consistency.

---

### 7. Mana Curve Distribution

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Nonland cards | 62 | — | Many at 2–4 CMC; several at 5–6. |
| Instant + Sorcery count | **18** | 35–50+ | **Well below** spell-slinger target. |
| Creature count | **22** | 5–18 | **Above** typical spell-slinger range. |
| Avg CMC (nonlands) | ~2.8 | 2.0–2.8 | Slightly high; fewer 1–2 CMC spells than ideal. |

**Verdict:** Curve is **reasonable** for a precon, but the mix is off for spell-slinger: too many creatures and not enough instants/sorceries. Swapping some creatures and non-trigger artifacts/enchantments for instants and sorceries (especially 1–3 CMC cantrips and 3+ CMC value/removal) would improve trigger density and average CMC.

---

### 8. Card Type Balance (Spell-slinger Specific)

| Type | Count | Typical (Spell-slinger) | Notes |
|------|-------|-------------------------|-------|
| Creatures | 22 | 5–18 | High; many are value pieces, but reduce spell density. |
| Instants | 8 | 15–25+ | Low. |
| Sorceries | 10 | 15–25+ | Low. |
| Instants + Sorceries | **18** | 35–50+ | Critical mass missing. |
| Artifacts | 16 | 8–15 | Slightly high; several are ramp or equipment that don’t trigger Y'shtola. |
| Enchantments | 6 | 3–8 | In range. |

**Verdict:** **Rebalancing needed.** Increasing instant and sorcery count (and trimming creatures/artifacts that don’t advance the game plan) is the main lever for consistency and win rate.

---

### 9. Resilience & Protection

| Element | Result |
|---------|--------|
| Commander protection | No boots/greaves; only 2 counterspells to protect Y'shtola. Thancred Waters can grant indestructible to another legend. |
| Graveyard | Emet-Selch and Torrential Gearhulk use graveyard; Scavenger Grounds for opponent graveyard hate. |
| Recursion | Emet-Selch (cast from graveyard on opponent life loss), Torrential Gearhulk (flashback an instant), Lingering Souls (flashback). |
| Redundancy | Several legendaries with “when you cast a noncreature spell” (Papalymo, Hermes, Estinien, G'raha, Lyse); Archmage Emeritus is a key draw engine. |

**Verdict:** Recursion is **good**; protection and counters are **light**. More counterspells and optionally Swiftfoot Boots or similar would help.

---

### 10. Power Level Assessment

| Element | Result |
|---------|--------|
| Budget | Precon-level; most cards are affordable. |
| Power level (out of box) | **~5–6/10** (casual to focused). Long-game control/value; weak against fast combo or heavy aggression without more interaction. |
| Meta | Better in slower pods; struggles if counters and removal are needed early and often. |
| Salt | Low; no extra turns or heavy stax. |

**Verdict:** Solid casual/focused precon. With the 20-card budget swap below, power level can sit around **7/10** (focused budget spell-slinger) with better consistency and win rate.

---

## 3. Red Flags

1. **Only 2 counterspells** — Leaves Y'shtola and key spells exposed; limits ability to protect end-step draws or combo turns.
2. **18 instants + sorceries** — Far below 35–50+ for spell-slinger; reduces Y'shtola triggers and payoff density.
3. **Cut a Deal and Coveted Jewel** — Give opponents cards or a powerful artifact; commonly cut in upgrade guides.
4. **22 creatures** — Above 5–18 range; many don’t trigger Y'shtola and dilute spell count.
5. **Temple of the False God** — Often a dead draw before 5 lands; easy cut for a basic or utility land.
6. **Narrow or situational cards** — Mesmeric Glare (MV ≤3 only), Crux of Fate (Dragon vs non-Dragon), Archaeomancer's Map (only 4 basic Plains); replacing with broader, budget-friendly options improves consistency.

---

## 4. Recommendations (General)

- **Add 4–6 counterspells** (e.g. Negate, Counterspell, Remove Soul or Essence Scatter, Mana Leak, Delay).
- **Add 1–2 CMC cantrips** (Opt, Preordain, Consider) to smooth draws and enable second-spell triggers (Alphinaud, Alisaie).
- **Replace Cut a Deal** with one-sided or safer draw (Treasure Cruise, Phyrexian Arena, or similar).
- **Replace Coveted Jewel** with a draw engine that doesn’t hand advantage to opponents (e.g. Phyrexian Arena).
- **Cut Temple of the False God** for a basic or a utility land that always works.
- **Trim 3–5 creatures or non-trigger artifacts** and add instants/sorceries that trigger Y'shtola (MV 3+) or support the plan (counters, removal, draw).
- **Consider** recurring value spells (e.g. Inspiring Refrain, Suspended Sentence) and a finisher (e.g. Entreat the Angels) as in community guides.

---

## 5. 20-Card Budget Swap (Consistency & Win Rate)

The following **20-card swap** is budget-friendly (aiming for roughly **$25–40** total for the 20 new cards, using TCGPlayer low or similar) and aligned with community upgrades (GatheringGames, Card Kingdom, EDHREC). It increases instant/sorcery count, adds counterspells and one-sided draw, removes antisynergy and low-impact cards, and keeps the deck on-theme for Y'shtola.

### OUT (20 cards to remove)

| # | Card | Reason |
|---|------|--------|
| 1 | Coveted Jewel | Can be stolen when you’re attacked unblocked; gives opponents cards; doesn’t trigger Y'shtola on cast. |
| 2 | Cut a Deal | Gives each opponent a card; antisynergy. |
| 3 | Hypnotic Sprite // Mesmeric Glare | Counter only hits MV ≤3; narrow. |
| 4 | Baleful Strix | Doesn’t trigger Y'shtola; slot better as spell. |
| 5 | Lingering Souls | Low payoff for slot; upgrade guides suggest stronger token/draw options. |
| 6 | Rite of Replication | Expensive when kicked; doesn’t avoid legend rule; slot better as interaction or draw. |
| 7 | Archaeomancer's Map | Only 4 basic Plains; often fetches 1–2; ramp slot can be a rock or spell. |
| 8 | Bastion of Remembrance | Token/death theme; deck isn’t token-centric; slot for spell. |
| 9 | Hermes, Overseer of Elpis | Creature; doesn’t trigger Y'shtola; token maker; pivot to spells. |
| 10 | Sage's Nouliths | Equipment doesn’t trigger Y'shtola; flavour over function. |
| 11 | Champions from Beyond | Token/attack theme; weak without going wide; slot for spell. |
| 12 | Dancer's Chakrams | High CMC equipment; low trigger value; slot for spell. |
| 13 | Crux of Fate | Narrow (Dragon vs non-Dragon); replace with flexible wipe or second copy of Cleansing Nova-style effect if desired. |
| 14 | Temple of the False God | Inconsistent before 5 lands; replace with basic or utility land. |
| 15 | Hildibrand Manderville // Gentleman's Rise | Low impact for slot; creature-heavy. |
| 16 | Fandaniel, Telophoroi Ascian | Slow; end-step trigger often not enough; slot for earlier impact. |
| 17 | Syphon Mind | Symmetrical discard is fine but slot can be one-sided draw. |
| 18 | Observed Stasis | Situational; requires valid target when it resolves; can be stuck. |
| 19 | Authority of the Consuls | Slow incremental value; slot for spell or interaction. |
| 20 | Propaganda | Can stay in some builds; cutting here frees a slot for a spell (you keep removal and other defense). |

*Note: If you prefer to keep Propaganda, substitute another cut (e.g. White Auracite or a different creature) so the total OUT count stays 20.*

### IN (20 cards to add)

| # | Card | Role | Approx. budget |
|---|------|------|----------------|
| 1 | Phyrexian Arena | Repeatable draw; MV 3 triggers Y'shtola. | ~$2–4 |
| 2 | Treasure Cruise | Delve draw 3; one-sided; MV 8 triggers Y'shtola when cast. | ~$0.50 |
| 3 | Dismember | Phyrexian mana; can pay 4 life to trigger Y'shtola’s end-step draw; -5/-5. | ~$0.50 |
| 4 | Lock and Load | Plot; refill after casting multiple spells; MV 3 triggers Y'shtola. | ~$0.50 |
| 5 | Negate | Counter noncreature; cheap and reliable. | ~$0.25 |
| 6 | Counterspell | Counter any spell; staple. | ~$0.50 |
| 7 | Remove Soul or Essence Scatter | Counter creature; budget. | ~$0.10 |
| 8 | Unwind | Counter noncreature; untap up to 3 lands; MV 3 triggers Y'shtola (EDHREC 42% synergy). | ~$0.50 |
| 9 | Opt | Cantrip; smooths draws; enables second spell (Alphinaud, Alisaie). | ~$0.25 |
| 10 | Preordain | Scry 2 + draw; strong cantrip. | ~$0.50 |
| 11 | Consider | Cantrip; fills graveyard for Delve/Emet-Selch. | ~$0.25 |
| 12 | Frantic Search | Draw 2, discard 2, untap 3 lands; MV 3; graveyard/storm style. | ~$0.25 |
| 13 | Ravenform | Foretell; exile creature or artifact; MV 3 when cast from hand. | ~$0.25 |
| 14 | Inspiring Refrain | Suspend; recurring draw 2; MV 3; long-term value. | ~$0.50 |
| 15 | Suspended Sentence | Suspend; recurring removal + life loss; triggers Y'shtola end-step. | ~$0.25 |
| 16 | Ophidian Eye | Flash. Enchant creature. Draw when it deals damage; MV 3 triggers Y'shtola (EDHREC 44% synergy). | ~$0.50 |
| 17 | Entreat the Angels | Miracle finisher; tokens; can close games. | ~$2–4 |
| 18 | Rewind | Counter target spell; untap up to 4 lands; MV 4 triggers Y'shtola (EDHREC 34% synergy). | ~$0.50 |
| 19 | Island (or Plains) | Replace Temple of the False God; consistency. | — |
| 20 | Mind Stone or Fellwar Stone | Extra 2 CMC ramp; Mind Stone cycles later. | ~$0.50 |

*Prices are approximate TCGPlayer low / budget print; totals about **$25–40** for the 20 new cards.*

### Swap Summary

- **Counterspells:** +5 (Negate, Counterspell, Remove Soul/Essence Scatter, Unwind, Rewind). Total goes from 2 → 7. Unwind and Rewind untap lands and have MV 3–4 (trigger Y'shtola).
- **Instants + Sorceries:** +15 (Treasure Cruise, Dismember, Lock and Load, Negate, Counterspell, Remove Soul, Unwind, Opt, Preordain, Consider, Frantic Search, Ravenform, Inspiring Refrain, Suspended Sentence, Ophidian Eye, Entreat the Angels). Minus 6 from OUT (Lingering Souls, Rite, Cut a Deal, Mesmeric Glare, Syphon Mind, Observed Stasis) = net +9 instants/sorceries. **New total ~27** (still below 35–50 but a big step up.) Ophidian Eye (enchantment) adds draw-on-damage; high EDHREC synergy.
- **Draw:** Phyrexian Arena, Treasure Cruise, Lock and Load, Inspiring Refrain; cantrips (Opt, Preordain, Consider) and Frantic Search improve filtering and second-spell triggers.
- **Removal:** Dismember, Ravenform, Suspended Sentence; Ophidian Eye replaces Banishing Stroke (draw-on-damage vs. Miracle removal). Crux of Fate and a couple of creatures/equipments removed, but overall removal stays strong.
- **Ramp:** +1 land (basic) and +1 rock (Mind Stone or Fellwar Stone) replace Temple and Archaeomancer's Map for more consistent ramp.
- **Creatures:** -4 (Hermes, Hildibrand, Fandaniel, Baleful Strix); total creatures drop to 18, closer to spell-slinger range.

After the swap, the deck has **better consistency** (more cantrips, one-sided draw, more counters), **higher win rate** (Entreat the Angels, recurring value, more protection), and **clearer spell-slinger identity** (more instants/sorceries, more Y'shtola triggers).

---

## 6. Power Level (After 20-Card Swap)

- **Estimated power level: 7/10** (focused budget spell-slinger).
- **Strengths:** More counters and removal, one-sided draw, recurring value (Inspiring Refrain, Suspended Sentence), Miracle finisher (Entreat the Angels), and higher spell density for Y'shtola.
- **Still budget-friendly:** No need for Fierce Guardianship, Deadly Rollick, or Sheoldred; the swap uses widely recommended budget options from precon upgrade articles and EDHREC.

---

## 7. References (Community Upgrades)

- **GatheringGames — Scions and Spellcraft Precon Upgrade Guide:** 10 swaps under ~£10 (Phyrexian Arena, Dismember, Lock and Load, Treasure Cruise, Banishing Stroke, Entreat the Angels, Inspiring Refrain, Suspended Sentence, Ravenform, Commandeer; OUT Coveted Jewel, Hypnotic Sprite, Baleful Strix, Cut a Deal, Lingering Souls, Rite of Replication, Archaeomancer's Map, Bastion of Remembrance, Hermes, Sage's Nouliths).
- **Card Kingdom — Final Fantasy Scions and Spellcraft Upgrade & Review:** $50 budget upgrade; Misleading Signpost, Dismember, Slaughter (buyback), Ophidian Eye, Talion, High Fae Trickster, Frantic Search, Sygg, Risky Shortcut, Portal Manipulator; Game Changers (Fierce Guardianship, Orcish Bowmasters, Panoptic Mirror).
- **EDHREC — Y'shtola, Night's Blessed (Spellslinger):** High synergy cards include Snuff Out, Curiosity, Dismember, Unwind, Propaganda, Circle of Power, Papalymo Totolymo, Emet-Selch, Transpose, Alisaie Leveilleur, Deadly Rollick, Bender's Waterskin.
- **Web search:** “Y'shtola precon upgrade” and “Scions and Spellcraft precon upgrade budget” — consensus on cutting Coveted Jewel, Cut a Deal, adding Phyrexian Arena, Treasure Cruise, Dismember, more counters and draw, and trimming low-trigger creatures/artifacts.

---

## 8. IN Cards Checklist

1x Phyrexian Arena  
1x Treasure Cruise  
1x Dismember  
1x Lock and Load  
1x Negate  
1x Counterspell  
1x Remove Soul  
1x Unwind  
1x Opt  
1x Preordain  
1x Consider  
1x Frantic Search  
1x Ravenform  
1x Inspiring Refrain  
1x Suspended Sentence  
1x Ophidian Eye  
1x Entreat the Angels  
1x Rewind  
1x Island  
1x Mind Stone
