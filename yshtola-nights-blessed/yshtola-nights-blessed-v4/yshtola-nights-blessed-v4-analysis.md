# Y'shtola, Night's Blessed v4 — Spell-slinger Deck Analysis

This document applies the **Spell-slinger Archetype** analysis criteria from [deck-analysis-spell-slinger.md](../../deck-analysis/deck-analysis-spell-slinger.md) to the v4 list in [yshtola-nights-blessed-v4.md](yshtola-nights-blessed-v4.md). Baseline comparison: [yshtola-nights-blessed-v3-analysis.md](../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3-analysis.md). Plan 1 rationale: [yshtola-nights-blessed-v4-plan1-swaps.md](yshtola-nights-blessed-v4-plan1-swaps.md).

---

## 1. Executive Summary

**Overall viability: 7/10 (focused hybrid spell-slinger, Plan 1 Curiosity burn).**

v4 keeps v3’s premium interaction and hybrid spell density while refocusing the win plan on **Curiosity + Ophidian Eye + Helm of the Ghastlord** draw loops, **MV3+** commander drain, and **Vito, Thorn of the Dusk Rose** as a damage amplifier. Eight Plan 1 swaps cut 5–7 CMC combat and redundant draw (**Torrential Gearhulk**, **Into the Story**, **Inspiring Refrain**, **Tome of Legends**, **Entreat the Angels**, and three high-CMC FFXIV bodies) for **Curiosity**, **Helm**, **Risky Shortcut**, **Vito**, **Stormscape Familiar**, **Tandem Lookout**, **Ponder**, and **Brainstorm**. **Creatures** fall to **15** (within hybrid 8–15). **Enchantments** rise to **4** (within 3–8). **Cantrips** rise to **5** (still one short of the 6–10 floor). **Combined I+S** stays **34**; **copy effects** and **tutor count** are unchanged.

**Key strengths vs v3:** Redundant commander draw engines; **Risky Shortcut** triggers drain and sets up the 4+ life end-step draw in one card; **Vito** doubles effective drain pressure; lower top-end creature bloat; **cantrips** improved.

**Key weaknesses:** Still **one tutor** and **zero copy effects** for **Exsanguinate** closes; **cantrips** below target; **spell recursion** loses **Gearhulk** without a replacement; **Estinien Varlineau** remains a low-synergy combat line in an otherwise spell-focused 99.

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Y'shtola, Night's Blessed (4 CMC, WUB Esper). Vigilance. (1) At each end step, if a player lost 4+ life this turn, draw a card. (2) Whenever you cast a noncreature spell with MV ≥ 3, deal 2 damage to each opponent and gain 2 life.
- **Game plan:** Enchant **Y'shtola** with **Curiosity** / **Ophidian Eye** (and optionally **Helm of the Ghastlord**), cast MV3+ noncreature spells to drain and draw, use **Vito** and **Papalymo** to increase life-loss pressure, control with the v3 interaction package, and close with **Exsanguinate** once life totals are low.
- **Archetype:** Spell-slinger **hybrid** (creature-supported), shifted toward **proactive burn / Curiosity** within a reactive control shell.
- **Substyle:** Hybrid, now at the **low end of creature count** (15) with stronger enchantment payoffs.

**Commander trigger audit — MV3+ noncreature spells:**

| Triggers Y'shtola (MV3+) | Does NOT trigger (MV < 3) |
|---|---|
| Frantic Search, Transpose, Void Rend, Anguished Unmaking, Snuff Out, Rewind, Treasure Cruise, Dig Through Time, Painful Truths, Toxic Deluge, Vindicate, Circle of Power, Final Judgment, Exsanguinate (X ≥ 1), Suspended Sentence, Dismember, Lock and Load, Risky Shortcut, Sublime Epiphany | Consider, Opt, Brainstorm, Ponder, Preordain, Swords to Plowshares, Silence, Counterspell, Cyclonic Rift, Feed the Swarm, Unwind, Damn, Prismatic Ending, Demonic Tutor, Negate |

**~19 of 34 instants/sorceries trigger Y'shtola’s drain (~56%)**; the rest still feed **Archmage Emeritus**, **Papalymo**, **Lyse**, and cantrip chains. v3 was ~62% at the same I+S count; v4 trades **Into the Story** and **Inspiring Refrain** for lower-CMC pieces that do not all trigger MV3+.

---

### 1. Mana Base Analysis

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Land count | **36** | 34–37 | Unchanged vs v3. |
| Basics | **11** (3 Island, 4 Plains, 4 Swamp) | Adequate | One fewer Island; **Contaminated Aquifer** re-added. |
| Dual/fixing | **25** nonbasic | — | Same package as v3 plus **Contaminated Aquifer** (tapped Island/Swamp, gain 1 life). |
| Utility lands | **2** | — | Demolition Field, Scavenger Grounds. |
| MDFCs | **0** | 2–4 recommended | Still no spell-lands. |
| ETB tapped | **8–10** | Minimize | Unchanged profile; Aquifer is another tapped dual. |

**Verdict: 6/10 — Adequate.** Same strengths and weaknesses as v3: solid count and fixing, many tapped duals, no MDFCs.

---

### 2. Mana Ramp Assessment

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Ramp sources (total) | **10** | 10–13 | At floor (Sol Ring, Signet, Talismans ×3, Thought Vessel, Fellwar Stone, Mind Stone, Relic of Legends). |
| At 1 CMC | 1 | — | Sol Ring. |
| At 2 CMC | 8 | Majority at 2 | Artifact rocks. |
| At 3 CMC | 1 | — | Relic of Legends. |
| Cost reducers | **4** | 0–2 (audit) | Lyse, Alisaie, Emet-Selch, **Stormscape Familiar** (white/blue spells). Familiar helps turn-3 commander and MV3 chains. |

**Verdict: 7/10 — Good.** Unchanged ramp count; **Stormscape Familiar** improves effective mana for the Plan 1 game plan.

---

### 3. Card Draw & Card Advantage

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Draw engines (repeatable) | **9–11** | 3–6 | Y'shtola end-step draw; **Curiosity**, **Ophidian Eye**, **Helm of the Ghastlord**; Archmage Emeritus; Alphinaud; Phyrexian Arena; Urianger; **Tandem Lookout** backup. Above target. |
| Burst draw | **6** | 3–5 | Frantic Search, Treasure Cruise, Dig Through Time, Painful Truths, Circle of Power, Lock and Load. **Inspiring Refrain** and **Into the Story** removed. |
| Cantrips | **5** | **6–10** | Consider, Opt, Preordain, **Ponder**, **Brainstorm**. Up from v3’s 3; still **one below** hybrid minimum. |
| Total card advantage package | **~22+** | **16–24+** | In range; Plan 1 auras increase ceiling when **Y'shtola** is on the field. |

**Verdict: 8/10 — Strong draw, cantrips still short.** The **Curiosity + Ophidian Eye** pairing is the deck’s primary engine; losing **Inspiring Refrain** suspend value is offset by lower-CMC dig and **Risky Shortcut** (draw 2, lose 2, MV3+).

---

### 4. Interaction & Removal

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Counterspells | **5** | 5–8 (hybrid) | Counterspell, Negate, Rewind, Unwind, Sublime Epiphany. |
| Targeted removal | **11** | — | Unchanged premium suite from v3. |
| Board wipes | **4** | 2–3 (hybrid) | Damn, Toxic Deluge, Final Judgment, Cyclonic Rift. |
| Artifact/enchantment answers | **5** | 2–3+ | Feed the Swarm, Void Rend, Anguished Unmaking, Vindicate, Prismatic Ending. |
| Total interaction | **~15** | 10–14 | At ceiling. |

**Verdict: 8/10 — Strong across the board.** Unchanged from v3; control density supports holding mana while deploying auras.

---

### 5. Win Conditions & Game Plan Coherence

| Element | Result |
|---------|--------|
| Primary win | **Curiosity burn** — MV3+ spells drain via **Y'shtola**; **Curiosity** / **Ophidian Eye** / **Helm** convert damage into cards; **Vito** doubles life opponents lose when you gain life; **Papalymo** and Wizard tokens add pings. |
| Backup win | **Exsanguinate** (X-spell); incidental **Vito** activated ability after a large life-gain turn. **Entreat** and broad combat backup removed. |
| Plan A vs B | Plan A: enchant commander → chain MV3+ spells → drain and draw. Plan B: tutor or draw into **Exsanguinate** after life totals are reduced. |
| Combo | **No deterministic infinite** in the 99. **Vito** + future **Exquisite Blood** / **Sanguine Bond** would be Plan 2, not built here. |
| Copy effects | **None.** |
| Finisher density | **Improved** vs v3 (focused incremental + **Vito**); still **one** dedicated hard closer and **one** tutor. |

**Analysis:** v3’s “scatter” backup plan is tightened: the deck no longer pretends **Entreat** or 5–6 CMC combat bodies are parallel win lines. Incremental damage should land faster because each qualifying spell can draw **up to three** cards and **Vito** multiplies life swing. **Exsanguinate** remains the cleanest kill; without **Narset's Reversal** / **Twincast**, a single counter on the finisher still ends the game.

**Verdict: 6.5/10 — Coherent Plan 1, closer still tutor-dependent.** Up from v3’s 5/10 on win-condition focus; not yet at “decisive closer” without copy effects or more tutors.

---

### 6. Synergy & Card Quality

| Element | Result |
|---------|--------|
| Commander synergy | **Strong.** Curiosity-style package and MV3+ density align with EDHRec Y'shtola staples. |
| Internal synergy | **11 of 15** creatures care about spells or life (including **Vito**, **Stormscape Familiar**, **Tandem Lookout**). Fewer dilution 5–6 CMC FFXIV slots. |
| Dead/underperforming cards | **Estinien Varlineau** (combat draw, low EDHRec synergy) and **G'raha Tia** (token line) are the main remaining off-plan bodies. |
| Card efficiency | Top-end improved: no **Gearhulk**, **Into the Story**, or **Inspiring Refrain** at 5–7 CMC. |
| Tutors | **1** (Demonic Tutor). |

**Verdict: 8/10 — High synergy on Plan 1 package.** EDHRec-weighted adds (**Curiosity**, **Helm**, **Risky Shortcut**, **Vito**) replace low-synergy v3 slots.

---

### 7. Mana Curve Distribution

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Avg CMC (nonlands, raw) | **~2.95** | 2.0–2.8 | Improved from v3 ~3.06. |
| Avg CMC (effective, Delve) | **~2.65** | 2.0–2.8 | Closer to band. |
| 1 CMC | **10 (15%)** | — | +Curiosity, Ponder, Brainstorm; −some 2-drops. |
| 2 CMC | **~20 (30%)** | — | Rocks, Familiar, cantrips. |
| 3 CMC | **~18 (27%)** | — | Interaction and payoffs. |
| 4 CMC | **~8 (12%)** | — | Commander, Helm, creatures. |
| 5+ CMC | **~6 (9%)** | Few finishers | Down from v3’s ~16%; mainly delve instants and wipes. |
| 1–3 CMC % | **~72%** | Majority | Slightly better than v3. |

**Verdict: 7/10 — Improved curve.** Plan 1 cuts raised the average speed; one more cheap cantrip would help hybrid targets.

---

### 8. Card Type Balance (Spell-slinger Specific)

| Metric | Result | Target (Hybrid) | Status |
|--------|--------|-----------------|--------|
| Creatures | **15** | 8–15 | At ceiling |
| Instants | **21** | 15–22 | In range |
| Sorceries | **13** | 12–20 | In range |
| Combined I+S | **34** | 32–40 | In range |
| Artifacts | **10** | 8–15 | In range (no Tome of Legends) |
| Enchantments | **4** | 3–8 | In range |
| Copy effects | **0** | 2–4 | Absent |
| Counterspells | **5** | 5–8 | At minimum |
| Cantrips | **5** | 6–10 | Below by 1 |
| Spell recursion | **1 + pseudo** | 3–5 | Emet-Selch; Suspended Sentence suspend; **Gearhulk** cut |
| Board wipes | **4** | 2–3 | Above |
| Lands | **36** | 34–37 | In range |

**Verdict: 7/10 — Balanced hybrid profile.** Enchantment count and creature cap now match template; cantrips and copy effects remain the main structural gaps.

---

### 9. Resilience & Protection

| Element | Result | Target | Notes |
|---------|--------|--------|-------|
| Commander protection | 5 counterspells, Silence; **Thancred** cut | — | Fewer indestructible lines; protect auras with counters and **Feed the Swarm**. |
| Spell recursion | **1 + pseudo** | 3–6 | **Emet-Selch**; Suspended Sentence. Lost **Gearhulk** one-shot. |
| Graveyard hate (opponents) | Scavenger Grounds | — | Single source. |
| Backup win conditions | **2** (Exsanguinate, Vito beatdown) | 2–4 | Narrower but clearer than v3. |

**Verdict: 6/10 — Adequate protection, thinner recursion.** **Curiosity** on the commander increases the cost of removal; hold interaction for aura turns.

---

### 10. Power Level Assessment

| Metric | Assessment |
|--------|------------|
| Budget | Mid-range (same staples as v3). |
| Competitive viability | **Focused casual to upgraded precon (~7).** |
| Meta matchups | Strong vs midrange; better race thanks to **Vito** and draw redundancy; still soft to stax and **Rule of Law** without more enchantment removal density. |
| Salt score | Low–moderate; **Vito** drain doubling is visible but not an infinite combo in this build. |

**Verdict: Power level 7/10** (up from v3 **6.5/10**). Plan 1 alignment improves consistency of the intended win line without adding cEDH combos.

---

## 3. Combo Lines Identified

| Line | Cards | Notes |
|------|-------|--------|
| Double commander value | **Risky Shortcut** + **Y'shtola** | One MV3+ sorcery: drain each opponent 2, you gain 2, draw 2, lose 2 — often satisfies 4+ life lost for end-step draw. |
| Draw engine | **Curiosity** or **Ophidian Eye** + **Y'shtola** + MV3+ spell | Up to three draws per qualifying spell if **Y'shtola** hits each opponent. |
| Damage amplification | **Vito** + commander drain / **Papalymo** / **Exsanguinate** | Doubles life loss when you gain life; not infinite without **Exquisite Blood** / **Sanguine Bond**. |
| Recurring removal | **Suspended Sentence** | Suspend loop; MV3+ trigger when cast. |

No infinite mana or game-winning two-card combo is present in the current 99.

---

## 4. Recommendations

### Add candidates (5+)

| Card | Why |
|------|-----|
| **Narset's Reversal** | Copy **Exsanguinate**; pseudo-counter; Plan 3 from win-rate doc. |
| **Twincast** | Second copy effect; doubles burn or draw spells. |
| **Impulse** | Sixth cantrip; instant-speed dig for auras and finishers. |
| **Mystical Tutor** | Finds **Exsanguinate** or protection at instant speed; raises tutor count. |
| **Snapcaster Mage** | Restores spell recursion lost with **Gearhulk**; flashback key instants. |
| **Propaganda** | High EDHRec inclusion; slows combat while you set up Plan 1. |

### Cut candidates (5+)

| Card | Why |
|------|-----|
| **Estinien Varlineau** | Combat-focused; lowest Plan 1 synergy among remaining creatures. |
| **G'raha Tia, Scion Reborn** | Token line competes with spell turns; life payment for Heroes is off-plan. |
| **Phyrexian Arena** | Redundant with aura draw engines and **Lock and Load**. |
| **Mind Stone** | Weakest rock once Familiar and cantrips lower curve. |
| **Estinien** / **Urianger Augurelt** | If creature count should stay at 13–14, trim slow value bodies before interaction. |
| **Final Judgment** | Fourth wipe is optional if **Toxic Deluge** and **Cyclonic Rift** suffice. |

### v3 → v4 changes (applied)

See [yshtola-nights-blessed-v4-plan1-swaps.md](yshtola-nights-blessed-v4-plan1-swaps.md). Land tweak: **Contaminated Aquifer** in, **Island** 4 → 3.

---

## 5. Power Level

**Estimated: 7/10 (focused hybrid spell-slinger, Plan 1 Curiosity burn).**

**Justification:** v4 meets hybrid benchmarks on I+S, counters, creatures, and enchantments; improves card advantage and win-plan focus vs v3. Ceiling remains limited by **one tutor**, **zero copy effects**, and **five cantrips** until Plan 3 / Plan 5 upgrades.

**With copy effects + one more tutor/cantrip:** plausible **7.5/10** at the same bracket.

---

## 6. Red Flags

1. **Cantrips at 5** — One card short of hybrid 6–10; add **Impulse** or similar.
2. **Zero copy effects** — **Exsanguinate** still easy to answer in isolation.
3. **One tutor** — Below hybrid 3–5; finisher consistency depends on draw engines.
4. **Aura dependence** — **Curiosity** / **Ophidian Eye** on the commander are high-value targets; prioritize protection after deployment.
5. **Spell recursion** — **Gearhulk** cut without **Snapcaster** / **Underworld Breach** replacement.
6. **No MDFCs** — Missed spell-land density from template guidance.

No structural “deck fails to function” issues; v4 executes Plan 1 more clearly than v3.
