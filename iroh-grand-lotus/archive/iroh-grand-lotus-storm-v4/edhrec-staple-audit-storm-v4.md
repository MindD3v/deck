# Independent EDHREC Audit — Iroh Storm V4

**Date**: 2026-09-10  
**Deck under audit**: `iroh-grand-lotus-deck-storm-v4.md` (100 cards)  
**Collection**: `ManaBox_Collection.csv` as of 2026-09-10  
**Sources**:
- [EDHREC — Iroh, Grand Lotus](https://edhrec.com/commanders/iroh-grand-lotus) (`json.edhrec.com`, **14,753** decks, commander rank **#132**)
- [EDHREC — Iroh / Storm theme](https://edhrec.com/commanders/iroh-grand-lotus/storm) (**351** decks)

This is a third-party pass. It does not assume V3/V4 swap docs were correct. Popularity is reported as data; recommendations are scored for **storm reliability** (cheap spells, mana surplus, cost reduction, recursion backup, commander protection), not for matching the average Iroh list.

---

## 1. How to read EDHREC for this commander

The average Iroh list is a **Lesson-value** deck, not a storm deck. High-synergy cards are almost all Avatar Lessons and TLA limited staples (80%+ inclusion). The Storm theme page is only **2.4%** of Iroh decks (351 / 14,753). Copying the commander “Top Cards” list would make this deck more like everyone else’s Iroh list and **worse** at chaining 10+ spells.

| What EDHREC is good for here | What it is a bad guide for |
| --- | --- |
| Cost reducers, cheap Lessons that protect or cantrip, Iroh-specific payoff creatures | 3–5 CMC Lesson ramp and value (Shared Roots, Cycle of Renewal, Waterbending Lesson, Uncle Iroh) |
| Confirming that Storm-Kiln Artist / Archmage Emeritus / Guttersnipe belong | Game Changers that barely show up (Fierce Guardianship 12.5%, Rhystic Study 8.6%) |

**Already in V4 that EDHREC also likes** (keep): Abandon Attachments, Accumulate Wisdom, Combustion Technique, Iroh’s Demonstration, It’ll Quench Ya!, Waterbending Lesson, Storm-Kiln Artist, Archmage Emeritus, Guttersnipe, Goblin Electromancer, Baral, Veyran, Frantic Search, Mystical Tutor, Jeska’s Will, Underworld Breach.

Those last three are EDHREC Game Changers **and** storm pieces. Collection check matters: **Jeska’s Will is not owned**.

---

## 2. Collection reality vs the written V4 list

V4.md is not fully sleeved. Several written cards are missing from the collection; several recommended adds are already in the **Uncle Iroh (budget-storm) v4** binder.

**In V4.md, not in the collection** (cannot increase reliability until acquired):

| Card | Role in V4.md |
| --- | --- |
| Jeska’s Will | Premier ritual |
| Veil of Summer | Protection / uncounterable turn |
| Wheel of Misfortune | Wheel |
| Ketria Triome | Land (enters tapped) |
| Remand | 6th counterspell |
| Talisman of Creativity | Rock |

**Already owned and sitting in the storm binder, but not in V4.md**: Stormcatch Mentor, Octopus Form, Past in Flames, Rite of Flame, Mana Geyser, Faithless Looting, Expressive Iteration, Gamble, Anticipate, Thrill of Possibility, Steam Vents, Izzet Signet, Cascade Bluffs, Hinterland Harbor, Flooded Grove, Frontier Bivouac.

That gap is the highest-leverage finding: reliability upgrades are mostly **already owned**. They do not require a shopping trip.

---

## 3. Missing EDHREC staples (not in V4.md)

Inclusion % = `num_decks / potential_decks` on the commander page. Storm % is the same metric on the Storm theme page. “Storm grade” is this audit’s score, not EDHREC’s.

### A. High inclusion — treat as Lesson-tribal, not automatic includes

| Card | EDHREC | Storm theme | Owned | Storm grade | Note |
| --- | --- | --- | --- | --- | --- |
| Shared Roots | 83%, syn +0.73 | 84% | 2 | Skip | Basic-land ramp. Does not fuel a single-turn chain. Environmental Sciences is already the Lesson ramp slot. |
| Origin of Metalbending | 82%, syn +0.73 | 83% | 5 | Optional | Cheap Lesson removal. You already have Nature’s Claim + Abandon Attachments. Only add if you want Lesson count, not because the deck lacks interaction. |
| Cycle of Renewal | 80%, syn +0.72 | 77% | 4 | Skip | 3 mana, sacrifice a land. Slow for storm. |
| True Ancestry | 72%, syn +0.66 | 74% | 3 | Skip | Recursion on a 2-mana Lesson, but Clue-value, not chain fuel. |
| Zuko’s Exile | 70%, syn +0.64 | 70% | 5 | Skip | 5 mana catch-all. Worse than Beast Within for this deck. |
| Uncle Iroh | 70%, syn +0.64 | 57% | 2 | Skip | Lesson cost reduction at 3 CMC. Redundant once you have three reducers. |
| Redirect Lightning | 65%, syn +0.57 | 66% | **0** | Buy-list only | Strong protection. Not owned. |
| Seismic Sense | 60%, syn +0.54 | 55% | 3 | Skip | Green Lesson rummage. Faithless Looting is the better graveyard setup. |
| Hermitic Herbalist | 59%, syn +0.54 | 51% | 3 | Skip | Mana only for Lessons. This list is not Lesson-exclusive. |
| Gran-Gran | 58%, syn +0.54 | 44% | 5 | Borderline | Loot + conditional cost reduction with 3+ Lessons in graveyard. Fine in a Lesson-heavy build; extra body in storm. |
| Boomerang Basics | 58%, syn +0.53 | 53% | 3 | Skip | Bounce. Not a reliability problem this deck has. |
| Price of Freedom | 56%, syn +0.52 | 56% | 2 | Skip | Fight + treasure. Combat, not storm. |

### B. Missing cards that actually raise storm reliability

| Card | EDHREC | Storm theme | Owned | Why it matters |
| --- | --- | --- | --- | --- |
| **Octopus Form** | 69% (Top Cards) | 69% | **8** (1 already in storm binder) | 1-mana Lesson hexproof. Protects Iroh without a dead counterspell in hand on the go-off turn. Flashback {1}. |
| **Stormcatch Mentor** | 54% | **67%** | **2** (1 in storm binder) | Third cost reducer with **haste**. Lessons flash back for {0} with two reducers; this one is online the turn it enters. Highest EDHREC/storm overlap among missing creatures. |
| **Faithless Looting** | 36% | **54%** | **2** | Puts rituals/cantrips in the yard for Iroh, draws. Cantrip count in V4 is 7; storm target is 10–15. |
| **Energybending** | 52% | 53% | 4 | Extra Lesson cantrip/interaction. Lower priority than Looting / Octopus Form. |
| **Sokka’s Haiku** | 52% | 42% | 2 | Counter + Lesson. Only if you still want a 5th counter and want it to be a Lesson. |
| **Past in Flames** | (not on commander Top 10; storm staple) | high in storm lists | **1** (storm binder) | Recursion backup if Iroh is removed. V4 has only Iroh + Breach. |
| **Rite of Flame** | low on commander page | storm ritual | **1** (storm binder) | 1-mana ritual; flashback is cheap. Complements Pyretic/Desperate/Seething. |
| **Mana Geyser** | low | storm ritual | **1** (storm binder) | Multiplayer ritual. Owned substitute for unowned Jeska’s Will. |
| **Expressive Iteration** | — | common in U/R storm | **1** | 2-mana selection. Better than 4–5 CMC draw Lessons. |
| **Gamble** | 9% Game Changer | tutor | **1** | Instant access to Reservoir / Brain Freeze / a ritual. Random discard is acceptable because Iroh wants cards in the yard. |
| **Steam Vents** | 40% | 53% | **3** | Untapped dual. Strictly more reliable than Ketria Triome. |
| **Izzet Signet** | mana artifact | — | **1** (storm binder) | Owned stand-in for Talisman of Creativity. |

### C. High impact, **not owned** (do not pretend they are swaps)

| Card | EDHREC | Storm | Verdict |
| --- | --- | --- | --- |
| Thousand-Year Storm | 38% | 47% | Best unowned multiplier. Buy if the budget is one card. |
| Doc Aurlock, Grizzled Genius | 38% | 48% | Spells from graveyard cost {2} less. Directly taxes Iroh’s flashback. Top unowned creature. |
| Archmage of Runes | 40% | 46% | Reducer + draw. 5 CMC; slower than Stormcatch Mentor. |
| Longshot, Rebel Bowman | 44% | 52% | Reducer + drain. Not owned. |
| Electro, Assaulting Battery | 26% | 36% | Floating red mana. Not owned. |
| Birgi, God of Storytelling | — | storm classic | Ritual-on-a-stick. Not owned. |
| Valakut Awakening // Valakut Stoneforge | — | MDFC | Extra spell that is also a land. Not owned. |
| Redirect Lightning | 65% | 66% | Protection. Not owned. |
| Fierce Guardianship / Rhystic Study / Cyclonic Rift | 9–13% Game Changers | low synergy | Bracket/politics cards. Cyclonic Rift **is** owned (2) but is a control card; optional only if the table is slow. |

---

## 4. What V4 still gets wrong (independent of EDHREC)

V3 already fixed “zero rituals” and “no Aetherflux.” Remaining reliability issues in the **written** V4 list:

1. **Cantrips still thin** (7). Chains fizzle when the top of the library is a land or a 4-drop Lesson.
2. **Recursion is two cards**. If Iroh dies and Breach is not in hand, the deck is a pile of instants with no density.
3. **Six counterspells** still occupy go-off slots. Storm wants 2–4 cheap pieces of protection, not a control suite.
4. **High-CMC Lessons** (Waterbending Lesson 4, Introduction to Annihilation 5, Fractal Summoning X, Elemental Teachings 5) raise average CMC and are poor flashback. Elemental Teachings is **not even a Lesson**.
5. **Balmor** is a combat lord. It does not add mana, cards, or storm count.
6. **Wheel of Misfortune** is high variance and **not owned**. Windfall already wheels.
7. **Tapped triome + unowned rocks** are paper mana, not collection mana.

EDHREC’s Lesson suite would make (1) and (4) **worse** if you add Shared Roots / Cycle of Renewal / Zuko’s Exile.

---

## 5. Recommended swaps (owned first)

Ten swaps. All **IN** cards are in the collection. Several **OUT** cards are not owned, which is still a correct cut: they should not be in a list you cannot sleeve.

Net effect if applied: **+1 cost reducer (haste)**, **+2 rituals**, **+1 recursion**, **+3 cheap selection spells**, **+1 1-mana Lesson protection**, **−2 fat Lessons**, **−1 combat creature**, **−1 extra counter**, **−1 random wheel**, **mana base uses cards you actually have**.

| # | Out (V4.md) | In (owned) | CMC | Why the cut | Why the add |
| --- | --- | --- | --- | --- | --- |
| 1 | Balmor, Battlemage Captain | **Stormcatch Mentor** | 2 → 2 | Combat pump. Zero mana, zero cards, zero storm. | Haste reducer. Turns Lesson flashback toward {0}. Highest storm-theme inclusion among missing creatures (67%). |
| 2 | Remand | **Octopus Form** | 2 → 1 | Sixth counter; bounce is not protection on the combo turn. **Not owned.** | 1-mana Lesson hexproof. EDHREC Top Card (69%). Flashback {1}. |
| 3 | Wheel of Misfortune | **Past in Flames** | 3 → 4 | Random life loss / failed wheel. **Not owned.** Windfall stays. | Recursion if Iroh is answered. Already in the storm binder. |
| 4 | Fractal Summoning | **Rite of Flame** | X+2 → 1 | Token that does not win. Bad flashback. | Cheapest ritual; stacks; Iroh replays it. |
| 5 | Jeska’s Will | **Mana Geyser** | 3 → 6 | Best ritual **on paper**. **Not owned.** Keep Jeska if you buy it; then cut Geyser, not this slot’s *idea*. | Owned multiplayer ritual. Same role: start-of-chain mana surplus. |
| 6 | Elemental Teachings | **Faithless Looting** | 5 → 1 | 5-mana land tutor, **not a Lesson**, dead in a storm turn. | Fills the graveyard Iroh uses. Raises cantrip count. |
| 7 | Waterbending Lesson | **Expressive Iteration** | 4 → 2 | 4-mana Lesson draw. High EDHREC (77%) and still the wrong speed. Lesson count stays at 8 after Octopus Form. | Two-mana selection that finds a ritual or finisher. |
| 8 | Introduction to Annihilation | **Gamble** | 5 → 1 | 5-mana exile. Beast Within already hits any permanent. | 1-mana tutor. Discard is upside with Iroh. EDHREC Game Changer at 9% — rare because it is red, not because it is weak here. |
| 9 | Ketria Triome | **Steam Vents** | land | Enters tapped. **Not owned.** | Shockland you own (including one in the storm binder). |
| 10 | Talisman of Creativity | **Izzet Signet** | 2 → 2 | Fine rock. **Not owned.** | Same colors, already sleeved in the storm binder. |

**After these swaps, leave in**: Mystical Tutor, Solve the Equation, Merchant Scroll, Seething Song, Pyretic/Desperate Ritual, Underworld Breach, Aetherflux, Dualcaster/Twinflame, 4 remaining counters (Counterspell, Swan Song, Arcane Denial, Offer, It’ll Quench Ya! — Offer stays as the cheap noncreature answer). That is still **5** counters if Offer stays; cut Offer next if a chain still feels clogged.

### Optional 11th (only if you want more Lesson density)

| Out | In | Verdict |
| --- | --- | --- |
| Nature’s Claim | Origin of Metalbending | **No.** Claim is 1 mana and hits the same permanents. Origin is an EDHREC trap for this shell. |
| Environmental Sciences | Shared Roots | **No.** Both are ramp; Sciences is a Lesson. |
| Swiftfoot Boots | Gran-Gran | **No.** Iroh dying is a real failure mode. Boots stay. |

---

## 6. What not to do

- Do not “EDHREC-complete” the Lesson package. Eight extra TLA cards at 2–5 mana would raise synergy scores and lower storm count.
- Do not add Cultivate / Hinterland Harbor / Frontier Bivouac just because they appear on land lists. V4’s verge + shock + pain lands are already the reliable version; Steam Vents is the one land swap worth making.
- Do not cut Aetherflux, Brain Freeze, Grapeshot, Storm-Kiln Artist, or the Dualcaster pair to make room for Uncle Iroh / Hermitic Herbalist.
- Do not treat Game Changers as mandatory. Fierce Guardianship and Rhystic Study are format staples with **negative** Iroh synergy on EDHREC.

---

## 7. Buy list (only if spending)

Priority if the goal is reliability, not a complete EDHREC clone:

1. **Jeska’s Will** — put it back over Mana Geyser.
2. **Doc Aurlock, Grizzled Genius** — flashback discount.
3. **Thousand-Year Storm** — copy engine; cut a ping creature only if the table is combo-ok.
4. **Veil of Summer** or **Octopus Form** is already the owned version of this slot.
5. **Redirect Lightning** — if Iroh still dies to targeted removal through boots.

Skip unless the bracket requires them: Fierce Guardianship, Rhystic Study, Ancient Tomb.

---

## 8. Summary

EDHREC says the missing “staples” are Lessons. For a storm Iroh list, the missing staples you **already own** are **Stormcatch Mentor, Octopus Form, Past in Flames, Rite of Flame, Mana Geyser, Faithless Looting, Expressive Iteration, Gamble, Steam Vents, Izzet Signet**.

The written V4 list still has unowned paper (Jeska’s Will, Veil of Summer, Wheel, Remand, Ketria, Talisman of Creativity) and a few anti-storm cards (Balmor, 5-mana non-Lesson Teachings, extra counters).

Apply the ten swaps in §5 and the deck gets closer to both the **sleeved binder** and a **reliable storm curve**, without becoming the average Lesson pile.
