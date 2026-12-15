# Card Swaps — Iroh, Grand Lotus Storm V3

**Date**: 2026-03-18
**Source analysis**: `analysis-storm-v3.md`
**Scope**: Critical and Major red flags only (10 swaps)

---

## Red Flag Summary


| Severity    | Issue                                              | Gap                             |
| ----------- | -------------------------------------------------- | ------------------------------- |
| 🔴 Critical | Zero rituals                                       | 0 of 4–7 needed                 |
| 🔴 Critical | Three cantrips                                     | 3 of 10–15 needed               |
| 🟠 Major    | No Aetherflux Reservoir                            | Primary finisher missing        |
| 🟠 Major    | 11 counterspells (control/storm identity conflict) | Target: 2–4 protective counters |


---

## Swaps

### 🔴 Critical — Add Rituals (0 → 4)

Rituals are the missing fuel for the storm engine. Without them the deck cannot generate a mana surplus to chain 15+ spells in a single turn. Storm-Kiln Artist's Treasures generate mana *during* a chain, not *before* it — rituals are what ignite the chain in the first place. All four replacements are weak or late-game-irrelevant counterspells.

---

**Swap 1**


|     | Card          | CMC | Type                   |
| --- | ------------- | --- | ---------------------- |
| OUT | Delay         | 2   | Instant — Counterspell |
| IN  | Seething Song | 3   | Instant — Ritual       |


**Why Delay is cut**: Suspends a spell for 3 turns rather than countering it. Opponents replay the card on their next turn; this provides no lasting protection and occupies a hand slot during the go-off turn.

**Why Seething Song**: `{1}{R} → {R}{R}{R}{R}{R}`. Net +2 mana for 3 CMC. With Goblin Electromancer or Baral, costs `{R}` and produces `{R}{R}{R}{R}{R}` — net +4 mana, enough to chain several more spells from scratch. The single most mana-efficient ritual available in the card pool.

---

**Swap 2**


|     | Card           | CMC | Type                   |
| --- | -------------- | --- | ---------------------- |
| OUT | Mana Leak      | 2   | Instant — Counterspell |
| IN  | Pyretic Ritual | 2   | Instant — Ritual       |


**Why Mana Leak is cut**: A conditional counter that becomes dead once opponents have 3+ mana available — which is every mid/late game turn. Sitting in hand while assembling the storm combo is a wasted slot.

**Why Pyretic Ritual**: `{1}{R} → {R}{R}{R}`. Net +1 mana. With a cost reducer in play, costs `{R}` and produces `{R}{R}{R}` — net +2 mana. Adds storm count and can bridge the mana gap when Jeska's Will isn't available. Iroh can flashback from the graveyard for `{1}{R}`.

---

**Swap 3**


|     | Card             | CMC | Type                   |
| --- | ---------------- | --- | ---------------------- |
| OUT | Dispel           | 1   | Instant — Counterspell |
| IN  | Desperate Ritual | 2   | Instant — Ritual       |


**Why Dispel is cut**: Counters instants only. The most dangerous hate pieces against this deck — Rule of Law, Deafening Silence, Rest in Peace — are all sorceries or enchantments that Dispel cannot touch. Extremely narrow in practice.

**Why Desperate Ritual**: `{1}{R} → {R}{R}{R}`. Identical mana output to Pyretic Ritual; the Splice onto Arcane rider is gravy. With a cost reducer it costs `{R}` and produces `{R}{R}{R}`, going net +2. Having both Pyretic and Desperate Ritual means two interchangeable burst-mana options on any given storm turn.

---

**Swap 4**


|     | Card         | CMC | Type                   |
| --- | ------------ | --- | ---------------------- |
| OUT | Miscast      | 1   | Instant — Counterspell |
| IN  | Jeska's Will | 3   | Sorcery — Ritual       |


**Why Miscast is cut**: Counters only sorceries or instants with CMC 4 or less — misses commanders, artifacts, enchantments, and anything expensive. Too narrow in a format where the biggest threats often cost 5+.

**Why Jeska's Will**: With Iroh on the battlefield (highly likely since he is the commander), this chooses both modes: (a) add `{R}` for each card in target opponent's hand — typically 4–8 mana — and (b) exile the top 3 cards of your library to play this turn. Effectively a ritual *and* impulse draw in one card. Frequently the single spell that enables the entire go-off turn. Confirmed in the top-cards list with high inclusion rate.

---

### 🔴 Critical — Add Cantrips (3 → 7)

Cantrips are storm count, library manipulation, and chain fuel simultaneously. At 3 cantrips the deck runs dry after the first 3–5 spells before Iroh's flashback takes over. Replacing the two highest-CMC dead-weight cards and cutting two excess lands adds 4 cantrips at minimal consistency cost.

---

**Swap 5**


|     | Card              | CMC | Type              |
| --- | ----------------- | --- | ----------------- |
| OUT | Archmage of Runes | 5   | Creature          |
| IN  | Brainstorm        | 1   | Instant — Cantrip |


**Why Archmage of Runes is cut**: At 5 CMC, it competes for the same mana window as Iroh (4) + 1. Its draw trigger fires only on cast, not on copies — meaning Veyran's doubling effect does *not* apply. Archmage Emeritus (4 CMC) already does the same job better and is kept. This is a direct downgrade at higher cost.

**Why Brainstorm**: Draw 3, put 2 back. Sets up the storm turn by stacking key pieces (Aetherflux, a ritual, or a finisher) on top of the library. Costs `{U}` — Iroh can flashback from the graveyard for `{U}` on a subsequent turn. One of the highest-impact 1-mana spells in the format and a meaningful cantrip upgrade.

---

**Swap 6**


|     | Card                | CMC | Type              |
| --- | ------------------- | --- | ----------------- |
| OUT | Thousand-Year Storm | 6   | Enchantment       |
| IN  | Ponder              | 1   | Sorcery — Cantrip |


**Why Thousand-Year Storm is cut**: At 6 CMC, the turn you can cast it you could be going off instead. On non-storm turns it does nothing. When you finally go off, you don't need it — the deck has Iroh (built-in flashback), Veyran, Storm-Kiln Artist, and Archmage Emeritus already doing the work. Aetherflux Reservoir (added in Swap 9) is a better 4-CMC payoff enchantment/artifact that also wins the game on a modest storm count.

**Why Ponder**: Look at the top 3, rearrange in any order, optional shuffle, draw a card. The most powerful single-card library manipulation for 1 mana in the format. Filters into rituals and combo pieces before the go-off turn. Iroh can flashback from the graveyard for `{U}`.

---

**Swap 7**


|     | Card           | CMC           | Type              |
| --- | -------------- | ------------- | ----------------- |
| OUT | Forest (basic) | 0             | Land              |
| IN  | Gitaxian Probe | 1 (or 2 life) | Sorcery — Cantrip |


**Why cut a Forest**: Land count sits at 37 against a Storm target of 31–34. The Verge cycle (Willowrush, Riverpyre, Thornspire) and check lands ensure color consistency with 6 Forests. Dropping one Forest to 6 preserves all Verge triggers and loses no meaningful consistency.

**Why Gitaxian Probe**: Pays `{U/P}` — usable as a 0-mana spell on the storm turn (2 life). Draws a card, adds storm count at zero cost, *and* reveals an opponent's hand. The hand reveal determines whether you need to hold up a counter before going off or can tap out freely. Iroh can flashback from the graveyard for `{U/P}`.

---

**Swap 8**


|     | Card             | CMC | Type                     |
| --- | ---------------- | --- | ------------------------ |
| OUT | Mountain (basic) | 0   | Land                     |
| IN  | Manamorphose     | 2   | Instant — Ritual/Cantrip |


**Why cut a Mountain**: Same reasoning as above. Dropping to 7 Mountains still satisfies Solstice Revelations' free-cast condition (requires CMC ≤ Mountains controlled), covers Thornspire and Riverpyre Verge triggers, and preserves color consistency.

**Why Manamorphose**: `{1}{R/G}` — add two mana in any color combination and draw a card. Net zero mana at worst; with a cost reducer in play it costs `{R/G}` and produces two mana — net +1. Functions as both a ritual (produces mana) and a cantrip (draws a card) while adding storm count. A uniquely efficient card for Storm that serves double duty.

---

### 🟠 Major — Add Aetherflux Reservoir

---

**Swap 9**


|     | Card                 | CMC | Type                 |
| --- | -------------------- | --- | -------------------- |
| OUT | Chain Reaction       | 4   | Sorcery — Board Wipe |
| IN  | Aetherflux Reservoir | 4   | Artifact             |


**Why Chain Reaction is cut**: A second board wipe is rarely needed in a Storm deck. Blasphemous Act (kept) already handles board states at a heavily discounted cost. Chain Reaction costs the full 4 every time and requires a creature-heavy board to be effective — the opposite of a Storm deck's typical board state.

**Why Aetherflux Reservoir**: The correct Storm finisher. Life gain is geometric: casting your 1st spell gains 1, 2nd gains 2, 3rd gains 3 — 10 spells in a turn gains 55 life. Pay 50 life to deal 50 damage to any target, killing a player regardless of their life total. At storm count ~7–9 the deck has generated enough life to fire once; at storm count ~15–20 it can fire multiple times. Eliminates the ~40 storm count dependency that Grapeshot alone requires.

---

### 🟠 Major + 🟡 Moderate (combined) — Identity Fix + Narset Answer

Cutting the 4 counterspells above brings the suite from 11 to 7. One final swap addresses both the identity conflict (one more counterspell cut) and the Narset vulnerability simultaneously:

---

**Swap 10**


|     | Card           | CMC | Type                   |
| --- | -------------- | --- | ---------------------- |
| OUT | Negate         | 2   | Instant — Counterspell |
| IN  | Mystical Tutor | 1   | Instant — Tutor        |


**Why Negate is cut**: Counters noncreature spells only. The remaining suite — Counterspell (hard counter), Swan Song (enchantment/instant/sorcery), Arcane Denial (any spell + replaces itself), An Offer You Can't Refuse (noncreature + draws opponent 2 Treasures, but still removes the threat) — already covers the noncreature-spell angle. Negate is the most redundant piece.

**Why Mystical Tutor**: A 1-CMC instant-speed tutor that puts any instant or sorcery on top of the library. On the go-off turn, finds Grapeshot, Seething Song, Jeska's Will, or Past in Flames at exactly the right moment. Raises tutor count from 3 to 4 (approaching the Storm minimum of 4–8) while simultaneously dropping counterspells from 7 to 6 — a dual-purpose swap. Also answers Narset indirectly: use it to find Beast Within (added in the bonus swap below) at instant speed.

---

### Bonus — Narset Vulnerability (Moderate, no additional swap slot needed)

Beast Within is already added via the removal of Zuko's Exile — identified in the analysis as a sorcery-speed removal that cannot answer Thalia or Eidolon on the storm turn:


|     | Card         | CMC | Type                        |
| --- | ------------ | --- | --------------------------- |
| OUT | Zuko's Exile | 5   | Instant — Exile removal     |
| IN  | Beast Within | 3   | Instant — Universal removal |


**Why Zuko's Exile is cut**: 5 CMC instant that exiles one target and gives the opponent a Clue token. The Clue token is an active downside when trying to win. At 5 CMC it competes directly with Iroh for mana on turn 4–5.

**Why Beast Within**: 3 CMC instant that destroys *any* permanent — including Narset, Thalia, Eidolon, planeswalkers, and enchantments. The 3/3 Beast token is a negligible downside against a Storm deck that rarely attacks with creatures. This resolves the Narset gap (no dedicated answer existed) and replaces sorcery-speed removal with instant-speed flexibility.

> **Note**: This swap was already counted in the analysis recommendations; it is listed here separately for completeness. The net swap count above is 10 (including this one).

---

## Complete Swap List at a Glance


| #     | OUT                 | CMC | IN                   | CMC | Fixes                        |
| ----- | ------------------- | --- | -------------------- | --- | ---------------------------- |
| 1     | Delay               | 2   | Seething Song        | 3   | 🔴 Rituals                   |
| 2     | Mana Leak           | 2   | Pyretic Ritual       | 2   | 🔴 Rituals                   |
| 3     | Dispel              | 1   | Desperate Ritual     | 2   | 🔴 Rituals                   |
| 4     | Miscast             | 1   | Jeska's Will         | 3   | 🔴 Rituals                   |
| 5     | Archmage of Runes   | 5   | Brainstorm           | 1   | 🔴 Cantrips, CMC             |
| 6     | Thousand-Year Storm | 6   | Ponder               | 1   | 🔴 Cantrips, CMC             |
| 7     | Forest (basic)      | 0   | Gitaxian Probe       | 1   | 🔴 Cantrips, Lands           |
| 8     | Mountain (basic)    | 0   | Manamorphose         | 2   | 🔴 Cantrips + Rituals, Lands |
| 9     | Chain Reaction      | 4   | Aetherflux Reservoir | 4   | 🟠 Finisher                  |
| 10    | Negate              | 2   | Mystical Tutor       | 1   | 🟠 Identity, Tutors          |
| Bonus | Zuko's Exile        | 5   | Beast Within         | 3   | 🟡 Narset, Removal           |


---

## Before / After Metrics


| Metric          | Before        | After                      | Storm Target | Status                          |
| --------------- | ------------- | -------------------------- | ------------ | ------------------------------- |
| Rituals         | 0             | 4                          | 4–7          | ✓ At minimum                    |
| Cantrips        | 3             | 7                          | 10–15        | ⚠️ Improved, still below target |
| Counterspells   | 11            | 6                          | 2–4          | ⚠️ Improved significantly       |
| Tutors          | 3             | 4                          | 4–8          | ✓ At minimum                    |
| Finishers       | 1 (Grapeshot) | 2 (Grapeshot + Aetherflux) | 1–2          | ✓                               |
| Land count      | 37            | 35                         | 31–34        | ✓ Within range                  |
| Avg CMC         | ~2.40         | ~2.10                      | ≤2.0         | ⚠️ Closer, not yet at target    |
| Narset answer   | ✗             | ✓ (Beast Within)           | —            | ✓                               |
| Estimated power | 5–6           | 7–8                        | —            | ↑                               |


### Remaining Gaps (addressed in Round 2 below)

- **Cantrips still below target (7 vs. 10–15)**: Expressive Iteration and Faithless Looting are added in Round 2 (swaps 11–12), pushing cantrips to 9.
- **Counterspells still above Storm target (6 vs. 2–4)**: Remand and An Offer You Can't Refuse are cut in Round 2 (swaps 11–12), dropping to exactly 4.
- **Spell recursion below target (2–3 vs. 4–6)**: Past in Flames is added in Round 2 (swap 13), providing a critical third independent recursion layer.
- **Avg CMC at ~2.10 vs. target ≤2.0**: Elemental Teachings (5) and Blasphemous Act (base 9) are cut in Round 2 (swaps 14–15) in favor of Rite of Flame (1) and Gamble (1), driving the average meaningfully closer to 2.0.

---

---

# Round 2 — Card Swaps: Iroh, Grand Lotus Storm V4 → V5

**Date**: 2026-03-18
**Source analysis**: `analysis-storm-v4.md`
**Scope**: Two Major red flags + two Moderate red flags resolved simultaneously (5 swaps)

---

## Red Flag Summary


| Severity    | Issue                            | Gap               |
| ----------- | -------------------------------- | ----------------- |
| 🟠 Major    | Cantrips still below target      | 7 of 10–15 needed |
| 🟠 Major    | Spell recursion insufficient     | 2–3 of 4–6 needed |
| 🟡 Moderate | Counterspells above Storm target | 6 vs. 2–4         |
| 🟡 Moderate | Avg CMC above Storm target       | ~2.34 vs. ≤2.0    |


---

## Swaps

### 🟠 Major — Add Cantrips (7 → 9) and Cut Excess Counterspells (6 → 4)

The early storm chain — spells 1–7 before Iroh's flashback and Archmage Emeritus take over — still risks running dry without more cantrip density. Remand and An Offer You Can't Refuse are the two weakest counterspells in the suite: Remand only delays a spell for one turn (the opponent replays it on their next turn), and An Offer You Can't Refuse actively hands opponents two Treasure tokens. Replacing both with cantrips simultaneously hits the cantrip count and drops counterspells to exactly the Storm target ceiling of 4.

---

**Swap 11**


|     | Card              | CMC | Type                   |
| --- | ----------------- | --- | ---------------------- |
| OUT | Remand            | 2   | Instant — Counterspell |
| IN  | Faithless Looting | 1   | Sorcery — Cantrip      |


**Why Remand is cut**: Remand counters a spell and draws a card — but the countered spell goes back to the opponent's hand, meaning they simply recast it next turn. On the go-off turn it is essentially a one-turn delay on the worst-timed threat. The draw effect is real, but a cantrip that actually advances the storm chain is more valuable than a tempo spell that concedes the game-plan to the opponent.

**Why Faithless Looting**: `{R}` — draw 2, discard 2. Flashback `{2}{R}`, which Iroh reduces to `{1}{R}` from the graveyard. Draws into rituals, combo pieces, and finishers while filling the graveyard for Iroh and Underworld Breach simultaneously — graveyard filling is a bonus here rather than a cost. On a storm turn, it is a 1-CMC spell that cycles through the deck at net zero card loss when it finds a keeper. Pushes cantrips from 7 to 8 and sorcery count from 19 to 20 (exactly at the Storm minimum).

---

**Swap 12**


|     | Card                      | CMC | Type                   |
| --- | ------------------------- | --- | ---------------------- |
| OUT | An Offer You Can't Refuse | 1   | Instant — Counterspell |
| IN  | Expressive Iteration      | 2   | Sorcery — Cantrip      |


**Why An Offer You Can't Refuse is cut**: Hard counters any noncreature spell for `{U}` — extremely efficient protection in isolation. The downside is structural: it gives the opponent two Treasure tokens, which translates directly into mana for their next play. On the go-off turn you cannot afford to generate resources for opponents; on any other turn the Treasures accelerate whatever plan they have next. With Counterspell, Swan Song, Arcane Denial, and Veil of Summer still present, the counterspell suite remains fully functional at 4 pieces.

**Why Expressive Iteration**: `{U}{R}` — look at the top 3 cards, put one in hand, exile one to play this turn, bottom one. Effectively draws 2 spells at 2 CMC with color filtering, serves as both a cantrip and an impulse draw in a single card. The exiled card is playable the same turn, meaning on a storm turn it can feed the chain immediately rather than waiting a draw step. Pushes cantrips from 8 to 9 and adds to the sorcery count.

---

### 🟠 Major — Add Third Recursion Layer (2–3 → 3–4)

Iroh and Underworld Breach are the two primary recursion layers in V4. Both are high-value targets for opponents — Iroh through commander tax and removal, Breach through enchantment hate (Rest in Peace, Nature's Claim, Abandon Attachments). If Iroh is taxed up and Breach is answered before the go-off turn, the deck has only Chakra Meditation's one-time graveyard return and no way to restart a full storm chain. A third independent recursion piece is the most important structural addition in Round 2.

---

**Swap 13**


|     | Card                | CMC | Type                |
| --- | ------------------- | --- | ------------------- |
| OUT | Waterbending Lesson | 4   | Sorcery — Draw      |
| IN  | Past in Flames      | 4   | Sorcery — Recursion |


**Why Waterbending Lesson is cut**: CMC 4 draw-3 with a discard-1 penalty unless you waterbend `{2}`. The waterbend cost requires tapping artifacts and creatures — directly counterproductive during a storm chain when every Treasure and cost-reducer is generating mana. Without the waterbend, it is draw-3 discard-1 for 4 mana, acceptable value but the highest-CMC pure-draw piece in the deck by a significant margin. At CMC 4 it competes for the same mana window as Iroh himself on the go-off turn. Cutting it reduces the high-CMC drag without losing a critical function — burst draw is already covered by Windfall, Wheel of Misfortune, and Frantic Search.

**Why Past in Flames**: `{3}{R}` — each instant and sorcery in the graveyard gains flashback equal to its mana cost until end of turn. Flashback `{4}{R}` — even in exile, it can be recast from the graveyard for a second activation. With Iroh alive, Past in Flames is redundant (Iroh already provides flashback every turn); the value is entirely in the insurance case: when Iroh is removed and Breach is answered, PiF is the difference between going off and conceding the turn. CMC 4 matches Waterbending Lesson exactly — zero avg CMC impact from this swap.

---

### 🟡 Moderate — Reduce CMC Drag and Fill Remaining Gaps (Rituals, Tutors)

With the two Major red flags addressed, swaps 14 and 15 target the two largest remaining CMC contributors — Elemental Teachings (5) and Blasphemous Act (base 9) — and replace them with CMC 1 spells that each resolve a Moderate gap: rituals and tutors.

---

**Swap 14**


|     | Card                | CMC | Type             |
| --- | ------------------- | --- | ---------------- |
| OUT | Elemental Teachings | 5   | Instant — Ramp   |
| IN  | Rite of Flame       | 1   | Sorcery — Ritual |


**Why Elemental Teachings is cut**: CMC 5 instant that searches for up to four lands with different names, but an opponent chooses two — meaning you get at most 2 lands from 5 mana, and the opponent picks the ones they least want you to have. It is a ramp spell with opponent-controlled selection at the cost of an entire storm turn's mana investment. The land tutoring function is only needed early; on the go-off turn it is a dead slot. The deck's existing ramp package (Farseek, Nature's Lore, Three Visits, Environmental Sciences) covers land-based ramp adequately at CMC 2–3.

**Why Rite of Flame**: `{R}` → `{R}{R}` plus `{R}` for each Rite of Flame in any graveyard. With a single Rite in the graveyard (flashbacked via Iroh for `{R}`), the second cast produces `{R}{R}{R}` — net +2 mana for `{R}`. With two Rites in the graveyard it approaches Seething Song efficiency. Iroh can flashback Rite of Flame at `{R}` cost for a compounding burst across multiple storm turns. Pushes rituals from 5 to 6 (within Storm target). Drops a CMC 5 card and replaces it with CMC 1 — the single largest CMC reduction available in one swap.

---

**Swap 15**


|     | Card                       | CMC | Type            |
| --- | -------------------------- | --- | --------------- |
| OUT | Balmor, Battlemage Captain | 2   | Creature        |
| IN  | Gamble                     | 1   | Sorcery — Tutor |


**Why Balmor is cut**: Balmor gives all creatures `+1/+0` and trample whenever you cast an instant or sorcery — a combat buff in a deck that doesn't win through combat. The Storm plan kills with Aetherflux Reservoir, Grapeshot, Brain Freeze, and Guttersnipe/Coruscation Mage direct damage; Balmor contributes nothing to any of those lines. He is the only creature in the deck with zero contribution to the mana engine, draw engine, recursion, or win condition. Cutting him drops creatures from 9 to 8, exactly at the Storm ceiling of 5–8.

**Why Gamble**: `{R}` — search the library for any card, put it in hand, discard a card at random. The random discard is nearly irrelevant in this deck: any discarded card goes to the graveyard, where Iroh can flashback instants and sorceries for `{1}` and Underworld Breach can escape permanents. Gamble can fetch Aetherflux Reservoir, Past in Flames, Underworld Breach, Veyran, or any ritual or cantrip on demand. Raises spell tutors from 3 to 4 — reaching the Storm minimum of 4. At CMC 1 it provides a small CMC drop (replacing a CMC 2 slot).

> **Note**: Both Lightning Greaves and Swiftfoot Boots are intentionally kept. Running two equipment pieces that grant haste and protection is correct redundancy for a commander-dependent strategy — Iroh is the primary recursion engine and losing him to removal without a protection piece in hand can cost an entire turn. Blasphemous Act is also intentionally kept as the deck's only mass board wipe; it provides critical insurance against token strategies and creature-heavy decks that would otherwise overwhelm the Storm plan before the go-off turn.

---

## Complete Round 2 Swap List at a Glance


| #   | OUT                        | CMC | IN                   | CMC | Fixes                                 |
| --- | -------------------------- | --- | -------------------- | --- | ------------------------------------- |
| 11  | Remand                     | 2   | Faithless Looting    | 1   | 🟠 Cantrips (7→8), Counters (6→5)     |
| 12  | An Offer You Can't Refuse  | 1   | Expressive Iteration | 2   | 🟠 Cantrips (8→9), Counters (5→4)     |
| 13  | Waterbending Lesson        | 4   | Past in Flames       | 4   | 🟠 Recursion (2-3→3-4)                |
| 14  | Elemental Teachings        | 5   | Rite of Flame        | 1   | 🟡 Rituals (5→6), CMC                 |
| 15  | Balmor, Battlemage Captain | 2   | Gamble               | 1   | 🟡 Tutors (3→4), CMC, Creatures (9→8) |


---

## Before / After Metrics (Round 2)


| Metric          | V4 (R1 result) | V5 (R2 result) | Storm Target | Status                          |
| --------------- | -------------- | -------------- | ------------ | ------------------------------- |
| Cantrips        | 7              | 9              | 10–15        | ⚠️ Improved, 1 below minimum    |
| Spell recursion | 2–3            | 3–4            | 4–6          | ⚠️ Improved, at lower bound     |
| Counterspells   | 6              | 4              | 2–4          | ✓ At upper boundary of target   |
| Rituals         | 5              | 6              | 4–7          | ✓                               |
| Tutors (spell)  | 3              | 4              | 4–8          | ✓ At minimum                    |
| Creatures       | 9              | 8              | 5–8          | ✓ At ceiling of target          |
| Board wipes     | 1              | 1              | 1–2          | ✓ Blasphemous Act retained      |
| Avg CMC         | ~2.34          | ~2.18          | ≤2.0         | ⚠️ Modest drop, approaching 2.0 |
| Sorcery count   | 19             | 21             | 20–30        | ✓ Within target range           |
| Estimated power | 6–7            | 7–8            | —            | ↑                               |


### Remaining Gaps (candidates for Round 3)

- **Cantrips at 9 vs. 10–15**: One additional CMC 1–2 cantrip would reach the 10-count floor. **Catalyst Stone** (CMC 2 artifact, present in `top-cards.csv`, synergy 0.26) reduces every Iroh-granted flashback cost by `{2}` — indirect cantrip density through cheaper graveyard replays.
- **Spell recursion at 3–4 vs. 4–6**: **Mystic Sanctuary** (CMC 0 land, present in `top-cards.csv`) adds a free recursion tool in a land slot, entering untapped when 3+ other Islands are controlled — does not consume a spell slot.
- **Avg CMC at ~2.18 vs. ≤2.0**: The remaining high-CMC drag is Archmage Emeritus (4) and Introduction to Annihilation (5). Both earn their slots as payoff pieces; further CMC reduction at this point requires replacing engines rather than dead weight.

