# Y'shtola, Night's Blessed v4 — Esper Control Deck Analysis

This document applies [deck-analysis-esper-control.md](../../deck-analysis/deck-analysis-esper-control.md) to [yshtola-nights-blessed-v4.md](yshtola-nights-blessed-v4.md). For Plan 1 (Curiosity burn) spell-slinger metrics, see [yshtola-nights-blessed-v4-analysis.md](yshtola-nights-blessed-v4-analysis.md). Reference shell: **Moonlit Drain Control** (MV3+ noncreature drain, tax, wraths, token/finisher closers).

---

## 1. Executive Summary

**Overall viability: 6.5/10** as pure pillowfort control; **7/10** as **spell-control hybrid** with a Curiosity sub-plan.


| Label                | Assessment                                                               |
| -------------------- | ------------------------------------------------------------------------ |
| **Primary substyle** | Spell-control hybrid (MV3+ drain + interaction)                          |
| **Secondary**        | Pillowfort / lifegain drain (underbuilt)                                 |
| **Tertiary**         | Curiosity aura draw (Plan 1 — not the same as reference “Moonlit Drain”) |


v4 has a **strong interaction and MV3+ spell core** (same premium removal/counters as upgraded precons) but **underinvests in pillowfort, tax draw, and finishers** compared to focused Y'shtola lists. Fifteen creatures skew toward **FFXIV flavor and combat-adjacent payoffs** (Estinien, Tandem Lookout, partner pair) rather than **token engines** (Talrand, Mentor, Murmuring Mystic) or **life-tax value** (Kambal, Smothering Tithe). Three enchantments make **Enlightened Tutor** weak and leave no **Propaganda / Ghostly Prison / Smothering Tithe** layer.

**Strengths:** ~56% of instants/sorceries trigger commander drain; ~15 interaction pieces; **Vito**, **Papalymo**, **Risky Shortcut**, **Exsanguinate**; redundant commander draw via **Curiosity** package; four wraths.

**Weaknesses:** Commander and auras are **removal magnets** with thin backup; **no combo finisher** (Exquisite Blood / Sanguine Bond); **no token/typhoon closer**; five MV1–2 cantrips that **do not drain**; **Silence** and **Demolition Field** fight the “grind then drain” identity; creature count high without blockers/tokens.

**Power level:** **6.5–7/10** (upgraded casual / Bracket 3). Reference Moonlit list is more **focused and table-stable** at similar budget.

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Y'shtola, Night's Blessed — vigilance; end-step **draw** if any player lost **4+ life**; **MV3+ noncreature** → 2 damage to each opponent, you gain 2 life.
- **Intended game plan (archetype):** Answer early → deploy tax/value → cast MV3+ spells to drain and draw → close with **X drain**, tokens, or combo.
- **v4 actual plan:** Same control shell + **Plan 1:** enchant Y'shtola, attack for Curiosity triggers while chaining MV3+ spells.

#### Y'shtola MV3+ Trigger Audit


| Triggers Y'shtola (MV3+ noncreature)                                                                                                                                                                                                                                                           | Does NOT trigger (MV < 3)                                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Frantic Search, Transpose, Void Rend, Anguished Unmaking, Snuff Out, Rewind, Treasure Cruise, Dig Through Time, Painful Truths, Toxic Deluge, Vindicate, Circle of Power, Final Judgment, Exsanguinate (X ≥ 1), Suspended Sentence, Dismember, Lock and Load, Risky Shortcut, Sublime Epiphany | Consider, Opt, Brainstorm, Ponder, Preordain, Swords to Plowshares, Silence, Counterspell, Negate, Cyclonic Rift (base), Feed the Swarm, Unwind, Damn (base), Prismatic Ending, Demonic Tutor, Enlightened Tutor |


**18 / 35 instants + sorceries ≈ 51%** trigger drain (target **50–65%** for focused Y'shtola — **in band**, but several MV<3 slots are **cantrips** that could be MV3+ interaction instead).

---

### 1. Mana Base — **6.5/10**


| Metric            | v4                                                       | Pillowfort / hybrid target                        |
| ----------------- | -------------------------------------------------------- | ------------------------------------------------- |
| Lands             | **36**                                                   | 37–38 (pillowfort); 34–37 (hybrid)                |
| Nonbasic + shocks | **25** + Hallowed Fountain, Watery Grave, Godless Shrine | Good                                              |
| Utility           | Demolition Field, Scavenger Grounds                      | Missing Mystic Sanctuary, Bojuka-style redundancy |
| Basics            | 11 (3 Island, 4 Plains, 4 Swamp)                         | OK                                                |
| Tapped duals      | ~8–10                                                    | High — hurts draw-go                              |


**Notes:** Land count is **one low** for a list that wants to hold mana and cast 4–6 MV spells. **Demolition Field** is land destruction (salt, slow) — poor fit for pillowfort. No **Reliquary Tower** despite many draw engines.

---

### 2. Mana Ramp — **7/10**


| Metric       | v4    | Target            |
| ------------ | ----- | ----------------- |
| Ramp sources | **9** | 8–10 (pillowfort) |


Sol Ring, Arcane Signet, Talismans ×3, Thought Vessel, Fellwar Stone, Mind Stone, Relic of Legends. **White Auracite** is not reliable ramp (4 CMC, {T} for {W} only). Adequate but not above floor.

---

### 3. Card Draw & Card Advantage — **7.5/10**


| Metric             | v4      | Target                            |
| ------------------ | ------- | --------------------------------- |
| Repeatable engines | **~10** | 11–14                             |
| Tax / asymmetric   | **0**   | Rhystic, Smothering Tithe, Remora |
| Burst / cantrips   | **11+** | Strong but many at MV < 3         |


Engines: Y'shtola end-step; **Curiosity / Ophidian Eye / Helm**; Archmage Emeritus; Alphinaud; Tataru; Urianger; Emet-Selch; Mind Stone; Tandem Lookout (narrow).

**Gap vs reference Moonlit list:** No **Mystic Remora**, **Smothering Tithe**, **Phyrexian Arena**, **Black Market Connections**, **Shark Typhoon**, **Fact or Fiction / Memory Deluge**. Draw is **aura- and commander-dependent** rather than **table-wide tax**.

---

### 4. Interaction & Removal — **8/10**


| Slot                 | v4                        | Target (pillowfort) |
| -------------------- | ------------------------- | ------------------- |
| Spot removal         | **~11**                   | High — good         |
| Board wipes          | **4**                     | 3–5 — good          |
| Counterspells        | **5**                     | 4–8 — good          |
| Artifact/enchantment | **5+**                    | 3–5 — good          |
| Graveyard hate       | **1** (Scavenger Grounds) | 2–4 if gy meta      |


Premium suite: **Cyclonic Rift**, **Toxic Deluge**, **Final Judgment**, **Damn**, **Swords**, **Anguished Unmaking**, **Void Rend**, etc.

**Missing vs reference:** **Path to Exile**, **Generous Gift**, **Utter End**, **Supreme Verdict**, **Farewell**, **Austere Command**, **Render Silent**, **Stroke of Midnight**.

---

### 5. Win Conditions & Game Plan Coherence — **6/10**


| Line    | v4                                                   |
| ------- | ---------------------------------------------------- |
| Primary | MV3+ incremental drain + **Vito** / **Papalymo**     |
| Plan B  | **Curiosity** package on commander (requires combat) |
| Closer  | **Exsanguinate** (1 tutor: **Demonic Tutor**)        |
| Combo   | **None**                                             |
| Tokens  | **None** (Transpose Wizard token only)               |


**Inevitability after wraths:** Partial — instants/sorceries remain, but **no Shark Typhoon / Mentor / Talrand** to rebuild. **Single finisher** (**Exsanguinate**) is easy to counter.

**Coherence issue:** Deck title in community lists is **“Moonlit Drain Control”**; v4 plays more like **“Curiosity spell-burn”** with FFXIV creatures. Both are valid Y'shtola builds; v4 is **split** between them.

---

### 6. Synergy & Card Quality — **6.5/10**


| Metric                               | v4                                                                                                                                  |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| Commander synergy (MV3+ / life loss) | **Strong** on spells                                                                                                                |
| Creature synergy                     | **~9/15** on-theme; **6 outliers** (see swaps)                                                                                      |
| Enchantment support                  | **Weak** (3 auras; no tax enchantments)                                                                                             |
| Tutors                               | **2** (Demonic, Enlightened — latter low payoff)                                                                                    |
| Dead / narrow                        | **Estinien**, **Tandem Lookout**, **Alisaie** partner line, **Silence**, **Demolition Field**, **Lock and Load** without copy/storm |


---

### 7. Mana Curve — **7/10**


| Metric             | v4                    | Esper control target |
| ------------------ | --------------------- | -------------------- |
| Avg CMC (nonlands) | **~2.95**             | 2.8–3.5              |
| 5+ CMC             | **~6** (delve, wipes) | OK                   |


Enough 1–2 CMC interaction; delve instants help. **Too many 1-mana cantrips** that skip commander drain for a **focused** drain list.

---

### 8. Card Type Balance — **6.5/10**


| Type              | v4     | Pillowfort | Spell-hybrid |
| ----------------- | ------ | ---------- | ------------ |
| Creatures (+ cmd) | **16** | 12–18      | 10–18        |
| Instants          | **22** | 12–22      | —            |
| Sorceries         | **13** | 6–14       | —            |
| I + S             | **35** | 18–28      | 32–42        |
| Enchantments      | **3**  | **10–18**  | 4–10         |
| Artifacts         | **10** | 8–12       | —            |
| Planeswalkers     | **0**  | 0–8        | —            |


**I+S = 35** → spell-control hybrid threshold met. **Enchantments = 3** is far below pillowfort; hybrid is OK only if creatures carry tax (they do not).

---

### 9. Resilience & Protection — **5.5/10**


| Element              | v4                                               |
| -------------------- | ------------------------------------------------ |
| Commander protection | 5 counters + **Silence** (not protection)        |
| Backup wins          | **Exsanguinate**, **Vito** beatdown — **narrow** |
| Recursion            | Emet-Selch, Suspended Sentence                   |
| Own stax             | N/A                                              |
| Gy hate              | 1 land                                           |


**Red flag:** **Curiosity** on commander = high-value two-for-one for opponents' **Nature's Claim / Wear // Tear**. No **Lightning Greaves**; no **Teferi, Hero of Dominaria**-style backup engine.

---

### 10. Power Level — **6.5–7/10**


| Factor  | Notes                                                                                         |
| ------- | --------------------------------------------------------------------------------------------- |
| Budget  | Mid (shocks, tutors, Cyclonic Rift)                                                           |
| Bracket | **3** (upgraded casual) — not Bracket 4 without more game-changers                            |
| Meta    | Good vs midrange; weak vs **stax**, **Rule of Law**, **Drannith Magistrate** (commander lock) |
| Salt    | Low except **Demolition Field**                                                               |


---

## 3. Control Package Assessment


| Package               | v4 status                                     |
| --------------------- | --------------------------------------------- |
| Early interaction     | **Strong** (Swords, counters, 2-mana removal) |
| Stabilization (wipes) | **Adequate** (4)                              |
| Tax / pillowfort      | **Missing**                                   |
| Card advantage        | **Strong but fragile** (auras + commander)    |
| Finishers             | **Weak** (Exsanguinate only; no tokens/combo) |
| Post-wrath plan       | **Weak**                                      |


---

## 4. Commander-Specific Assessment

1. **4+ life lost per turn:** **Risky Shortcut**, **Toxic Deluge** (X≥4), **Anguished Unmaking**, **Transpose** rebound, **Vito** stacks, and multi-opponent drain help. **Cantrip turns** often fail the draw trigger unless **Papalymo** / **Vito** add life loss.
2. **MV3+ density:** **51%** — acceptable; raising to **60%+** by swapping MV1–2 cantrips for MV3+ draw/removal improves both drain and draw triggers.
3. **Curiosity plan:** Requires **Y'shtola** attacking safely — conflicts with **control** posture; reference lists use **vigilance** for blocks but win via **spells and tokens**, not combat draw.
4. **FFXIV creatures:** **Papalymo**, **Krile**, **Lyse**, **Emet-Selch**, **Archmage Emeritus** are on-plan; **Estinien**, **G'raha**, **Tataru**, **Urianger**, **Alisaie/Alphinaud** dilute focus.

---

## 5. Combo / Lock Lines


| Line                                    | Status                                         |
| --------------------------------------- | ---------------------------------------------- |
| **Exquisite Blood** + **Sanguine Bond** | Not in deck (v5 adds)                          |
| **Vito** + drain                        | Incremental, not infinite                      |
| **Risky Shortcut** + Y'shtola           | One card → drain + often end-step draw         |
| **Curiosity** + MV3+ spell              | High ceiling; commander removal collapses plan |


---

## 6. Recommendations — Card Swaps

Prioritized to align v4 with **pillowfort / lifegain drain control** and the reference **Moonlit Drain** shell while keeping strong Plan 1 pieces where they still fit.

### Tier 1 — Off-theme / low synergy (cut first)


| Cut                          | Add                                     | Why                                                                   |
| ---------------------------- | --------------------------------------- | --------------------------------------------------------------------- |
| **Estinien Varlineau**       | **Murmuring Mystic**                    | Combat/dragon draw vs token blocker that scales with spells           |
| **G'raha Tia, Scion Reborn** | **Monastery Mentor**                    | Hero token line off-plan; Mentor makes clues + pressure after wraths  |
| **Tataru Taru**              | **Rhystic Study** or **Mystic Remora** | Opponent draw is anti-control; tax fish are Y'shtola staples          |
| **Tandem Lookout**           | **Shark Typhoon**                       | Needs flying beaters; Typhoon is premier drain-control closer         |
| **Alisaie Leveilleur**       | **Kambal, Consul of Allocation**        | Partner line dead in singleton; Kambal adds life-loss triggers + ramp |
| **Silence**                  | **Propaganda**                          | Empty-turn stax ≠ pillowfort; Propaganda stabilizes                   |
| **Demolition Field**         | **Mystic Sanctuary**                    | LD is off-archetype; Sanctuary recurs instants (wraths, counters)     |
| **White Auracite**           | **Smothering Tithe**                    | Slow conditional rock; Tithe = life loss + ramp + draw pressure       |


### Tier 2 — Tune MV3+ and finishers


| Cut                     | Add                                                                                     | Why                                                                        |
| ----------------------- | --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| **Consider** or **Opt** | **Path to Exile** or **Generous Gift**                                                  | MV1 cantrips don't drain; reference runs efficient removal                 |
| **Lock and Load**       | **Memory Deluge** or **Fact or Fiction**                                                | Spell-chain payoff without copy package; MV3+ triggers drain + digs        |
| **Circle of Power**     | **Black Market Connections**                                                            | Wizard tribal narrow; Connections triggers drain on cast/upkeep            |
| **Enlightened Tutor**   | **Anguished Unmaking** *(second copy impossible)* → **Utter End** or **Vampiric Tutor** | Only 3 enchantments — tutor weak; or add **Exquisite Blood** + keep ETutor |
| **Mind Stone**          | **Arcane Denial** or **Talrand, Sky Summoner**                                          | Rock #10 vs interaction or token engine                                    |
| **Final Judgment**      | **Supreme Verdict** or **Farewell**                                                     | If 4 wraths feels redundant; Farewell hits more types (reference)          |


### Tier 3 — Optional power / combo (v5 direction)


| Cut                          | Add                                        | Why                                                                                                                                      |
| ---------------------------- | ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **Brainstorm** or **Ponder** | **Exquisite Blood**                        | Combo finisher with **Sanguine Bond** (add both, cut 2 slots)                                                                            |
| *(with above)*               | **Sanguine Bond**                          | Backup win when drain stalls                                                                                                             |
| **Urianger Augurelt**        | **Baleful Strix** or **Solemn Simulacrum** | Exile subtheme cute but slow; Simulacrum triggers drain on ETB (MV3 creature — does **not** trigger Y'shtola cast, but fixes post-wrath) |


### Keep (core — do not cut lightly)

**Y'shtola** package: **Curiosity**, **Ophidian Eye**, **Helm**, **Risky Shortcut**, **Vito**, **Papalymo**, **Transpose**, **Exsanguinate**, **Stormscape Familiar**, **Lyse**, **Archmage Emeritus**, **Emet-Selch**, **Krile**, premium interaction (**Cyclonic Rift**, **Toxic Deluge**, **Anguished Unmaking**, counter suite).

### Suggested 10-swap package (single revision)


| #   | Out                      | In                           |
| --- | ------------------------ | ---------------------------- |
| 1   | Estinien Varlineau       | Murmuring Mystic             |
| 2   | G'raha Tia, Scion Reborn | Monastery Mentor             |
| 3   | Tataru Taru              | Rhystic Study                |
| 4   | Tandem Lookout           | Shark Typhoon                |
| 5   | Alisaie Leveilleur       | Kambal, Consul of Allocation |
| 6   | Silence                  | Propaganda                   |
| 7   | Demolition Field         | Mystic Sanctuary             |
| 8   | White Auracite           | Smothering Tithe             |
| 9   | Consider                 | Path to Exile                |
| 10  | Lock and Load            | Memory Deluge                |


**Land tweak:** After cuts, consider **+1 land** (Island or dual) — pillowfort target **37–38**.

---

## 7. Power Level


| Build                                        | Rating                 |
| -------------------------------------------- | ---------------------- |
| v4 as-is (hybrid Curiosity + FFXIV)          | **6.5–7/10**           |
| v4 + Tier 1 swaps                            | **7–7.5/10**           |
| v4 + Tier 1–2 + Exquisite/Sanguine (v5-like) | **7.5/10** Bracket 3–4 |


---

## 8. Red Flags (priority order)

1. **No pillowfort/tax** — deck cannot “survive the table” per reference strategy without chumpless blockers.
2. **Commander + aura dependency** — no **Magistrate** plan B.
3. **Single hard finisher** (**Exsanguinate**) with **one** general tutor.
4. **Six off-theme creatures** — dilute MV3+ spell turns.
5. **Enchantments = 3** — **Enlightened Tutor** underperforms; add tax enchantments or cut tutor.
6. **51% MV3+** — acceptable but improvable by cutting MV1 cantrips.
7. **Demolition Field** — structural misfit for archetype.

---

## 9. Spell-Slinger Crossover Note

v4 meets **I+S ≥ 35** hybrid threshold. Plan 1 **Curiosity burn** is documented in [yshtola-nights-blessed-v4-analysis.md](yshtola-nights-blessed-v4-analysis.md). **Esper control framing** recommends shifting **secondary** win from **combat draw** toward **tax + tokens + X drain/combo** for alignment with community “Moonlit Drain Control” lists and [Draftsim](https://draftsim.com/yshtola-edh-deck/) / [EDHREC](https://edhrec.com/articles/yshtola-nights-blessed-commander-deck-tech) guidance (MV3+ spells, 4+ life per turn, inevitability).

---

## 10. Comparison vs Reference Moonlit Deck (context)


| Category        | v4               | Reference list                                       |
| --------------- | ---------------- | ---------------------------------------------------- |
| Creatures       | 15 (FFXIV-heavy) | 12 (token/value)                                     |
| Enchantments    | 3 (auras only)   | 11 (tax, Typhoon, Remora)                            |
| Tax             | 0                | Smothering Tithe, Remora, Ghostly Prison, Propaganda |
| Token finishers | 0                | Talrand, Mentor, Mystic, Typhoon                     |
| Wraths          | 4                | 4+ (Supreme Verdict, Farewell, Austere Command)      |
| Combo           | 0                | Exquisite/Sanguine implied in drain builds           |


v4 is **stronger on cheap interaction and Curiosity engines**; reference is **stronger on table stabilization and closing**.