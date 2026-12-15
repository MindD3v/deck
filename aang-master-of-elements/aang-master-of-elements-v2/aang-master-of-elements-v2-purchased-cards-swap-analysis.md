# Aang, Master of Elements v2 — Purchased Cards Swap Analysis

Analysis of seven newly acquired cards against the current [v2 deck list](aang-master-of-elements-v2.md). Prior work: [v2 analysis](aang-master-of-elements-v2-analysis.md), [transform probability](aang-master-of-elements-v2-transform-probability.md), [v1 analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-analysis.md).

---

## Executive Summary

**Recommendation: run 6 of 7 purchased cards; bench Return to Nature.**

| Add (purchased) | Cut from v2 |
|-----------------|-------------|
| Watery Grave | Scoured Barrens |
| Hallowed Fountain | Dismal Backwater |
| Generous Gift | Spirit Water Revival |
| Toph, the First Metalbender | Shamanic Revelation |
| Sokka, Tenacious Tactician | Katara, Bending Prodigy |
| Appa, Steadfast Guardian | Appa, Loyal Sky Bison |

**Bench:** Return to Nature — redundant with Generous Gift; including both would cost a bending-relevant slot for marginal gain.

**Why these cuts:** They target the lowest-synergy slots identified in the v2 analysis (slow sorceries, win-more draw, redundant waterbender, superseded Appa) while preserving transform-critical flex pieces (**Aang, at the Crossroads**, **Toph, the Blind Bandit**, all four Ascensions, **Ba Sing Se**, **Fire Nation Palace**).

**Transform impact:** Waterbend raw count drops (K 8 → 6), but earthbend recovers (K 9 → 10) and airbend stays strong (K 10). Cumulative flip odds should remain in the **~65–71% by turn 7** band documented in the transform probability analysis, with improved interaction and mana consistency.

---

## Purchased Card Evaluation

Each card scored on commander synergy, bending impact, EDHRec fit, and transform consistency (1 = poor, 5 = excellent).

### 1. Watery Grave — **Include** (5/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 5 | Untapped {U}/{B} fixing; no bending role but accelerates Aang on curve |
| Bending impact | — | Neutral |
| EDHRec fit | 5 | Standard shock upgrade path from v2 analysis |
| Transform consistency | 5 | Replaces always-tapped Scoured Barrens; faster mana = earlier Aang |

**Verdict:** Pre-planned land upgrade. Cut **Scoured Barrens**.

---

### 2. Hallowed Fountain — **Include** (5/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 5 | Untapped {W}/{U}; supports interaction suite and Lessons |
| Bending impact | — | Neutral |
| EDHRec fit | 5 | Completes gate → shock replacement |
| Transform consistency | 5 | Pairs with Watery Grave to remove both remaining gate lands |

**Verdict:** Cut **Dismal Backwater**.

---

### 3. Generous Gift — **Include** (5/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 4 | No bending, but removes stax that blocks firebend and answers Rhystic Study / Smothering Tithe |
| Bending impact | Indirect + | Unblocks firebend by destroying Propaganda, Ghostly Prison, etc. |
| EDHRec fit | 5 | v2 analysis red flag #2 fix; bracket3 Tier 1 staple |
| Transform consistency | 4 | Accept −1 always-on waterbend source; Ascension + Hope compensate |

**Oracle:** Destroy target permanent. Its controller creates a 3/3 green Beast creature token.

**Verdict:** Cut **Spirit Water Revival** — slow waterbend {6} sorcery redundant with Waterbending Lesson and Waterbender Ascension.

---

### 4. Toph, the First Metalbender — **Include** (4/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 5 | Ally subtype; recurring earthbend; EDHRec ~66% for this commander |
| Bending impact | +1 earth | End-step earthbend 2 adds passive source; addresses v2 earth K=9 weakness |
| EDHRec fit | 5 | Listed as optional Avatar staple in v1/bracket3 analyses |
| Transform consistency | 3 | End-step only — cannot earthbend the same turn she enters; weaker than ETB earthbend for turn-5 flips, strong from turn 6+ |

**Oracle:** Nontoken artifacts you control are lands in addition to their other types. (They don't gain the ability to tap for mana.) At the beginning of your end step, earthbend 2.

**Artifact clause:** Low value in this deck — rocks and equipment don't tap for mana even as lands. The earthbend line is the real reason to run her.

**Verdict:** Cut **Shamanic Revelation** — 5 CMC win-more with no bending role. Keeps **Toph, the Blind Bandit** (immediate ETB earthbend 2 for transform turns).

---

### 5. Sokka, Tenacious Tactician — **Include** (4/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 5 | Ally tribal; token engine on noncreature spells (Lessons!) |
| Bending impact | Indirect + | Each Lesson → Ally token → Haru earthbend; doubled with Katara, the Fearless |
| EDHRec fit | 5 | ~67% inclusion; highest of the optional Avatar purchases |
| Transform consistency | 3 | No direct bend; requires Haru + spell cast in same turn for indirect earth |

**Oracle:** Menace, prowess. Other Allies you control have menace and prowess. Whenever you cast a noncreature spell, create a 1/1 white Ally creature token. ({1}{U}{R}{W}, 3/3)

**Verdict:** Cut **Katara, Bending Prodigy** — end-step waterbend {6} is slow on transform turns and redundant with Katara, Water Tribe's Hope and Waterbender Ascension.

---

### 6. Appa, Steadfast Guardian — **Include** (4/5 overall)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 5 | Flash Ally; mass airbend; Ally tokens on cast-from-exile |
| Bending impact | Air maintained | Flash airbend at 5 CMC vs Loyal Sky Bison at 6 CMC |
| EDHRec fit | 5 | ~66% inclusion; replaces Appa not on top-EDHRec list |
| Transform consistency | 4 | Flash instant-speed airbend; can airbend one permanent on transform turn without exiling the whole board |

**Oracle:** Flash, flying. When Appa enters, airbend any number of other target nonland permanents you control. Whenever you cast a spell from exile, create a 1/1 white Ally creature token. ({2}{W}{U}, 3/4)

**vs Appa, Loyal Sky Bison:** Steadfast Guardian is lower CMC, has flash, and fits the existing Swift Savior airbend line. Loyal Sky Bison's attack-trigger airbend is redundant once Swift Savior and Steadfast are in the deck.

**Verdict:** Cut **Appa, Loyal Sky Bison**.

---

### 7. Return to Nature — **Bench** (2/5 if forced in)

| Criterion | Score | Notes |
|-----------|-------|-------|
| Commander synergy | 3 | Answers artifacts/enchantments only |
| Bending impact | — | None |
| EDHRec fit | 3 | Generic staple, but Gift is strictly better here |
| Transform consistency | 2 | Costs a slot that could hold a bending source |

**Oracle:** Choose one — Destroy target artifact; or destroy target enchantment; or destroy target artifact and target enchantment.

**Verdict:** **Do not include.** Generous Gift destroys any permanent (including stax lands and planeswalkers) for the same role. Running both is redundant and dilutes transform consistency.

---

## Primary Swap Table

| # | Add | Cut | Category | One-line reason |
|---|-----|-----|----------|-----------------|
| 1 | Watery Grave | Scoured Barrens | Land | Untapped U/B shock replaces always-tapped gate |
| 2 | Hallowed Fountain | Dismal Backwater | Land | Untapped W/U shock; zero gates remain |
| 3 | Generous Gift | Spirit Water Revival | Instant | Permanent removal gap; cuts weakest waterbend sorcery |
| 4 | Toph, the First Metalbender | Shamanic Revelation | Creature | Recurring earthbend + EDHRec staple; cuts win-more draw |
| 5 | Sokka, Tenacious Tactician | Katara, Bending Prodigy | Creature | Lesson → Ally → Haru earthbend chain; cuts slow waterbender |
| 6 | Appa, Steadfast Guardian | Appa, Loyal Sky Bison | Creature | Flash airbend upgrade at lower CMC |
| — | *(bench)* Return to Nature | — | — | Redundant with Generous Gift |

---

## Transform Probability Ledger

Reference: [aang-master-of-elements-v2-transform-probability.md](aang-master-of-elements-v2-transform-probability.md).

### Bending source counts (K in 99-card main deck)

| Type | v2 K | After v2.1 swaps | Δ | Assessment |
|------|------|------------------|---|------------|
| **Firebend** | 8 | 8 | 0 | Unchanged; Generous Gift indirectly helps by removing attack prevention |
| **Earthbend** | 9 | 10 | +1 | Toph FM end-step; Sokka → Haru indirect earth on spell turns |
| **Waterbend** | 8 | 6 | −2 | Spirit Water Revival + Katara Prodigy out; Ascension/Hope/Patrol/Lessons remain |
| **Airbend** | 10 | 10 | 0 | Steadfast Guardian replaces Loyal Sky Bison (flash upgrade, same count) |

### Remaining waterbend sources (K = 6)

| Card | Tier | Notes |
|------|------|-------|
| Waterbending Lesson | Always-on | Waterbend {2} or draw 3 |
| Crashing Wave | Always-on | Waterbend {X} tap/stun |
| North Pole Patrol | Conditional | Waterbend {3} on enter or untap |
| Katara, Water Tribe's Hope | Conditional | Tap team: waterbend {X} |
| Waterbender Ascension | Conditional | Waterbend {4} for unblockable; primary v2 upgrade |
| Aang, at the Crossroads | Conditional | ETB choose waterbend {2} |

*Optional 7th:* Yue, the Moon Spirit (waterbend {5} for free cast) — omitted from K per transform doc convention.

### Remaining earthbend sources (K = 10)

| Card | Tier | Notes |
|------|------|-------|
| Earthbending Lesson | Always-on | Earthbend 4 |
| Shared Roots | Always-on | Earthbend 1 + ramp |
| Origin of Metalbending | Always-on | Earthbend up to 2; instant |
| Haru, Hidden Talent | Conditional | Earthbend 1 per Ally ETB |
| Earth King's Lieutenant | Conditional | Earthbend 1 per Ally ETB |
| Toph, the Blind Bandit | Conditional | ETB earthbend 2 |
| **Toph, the First Metalbender** | Conditional | **End-step earthbend 2 (NEW)** |
| Earthbender Ascension | Conditional | ETB earthbend 2 |
| Aang, at the Crossroads | Conditional | ETB choose earthbend 2 |
| Ba Sing Se | Conditional | Earthbend 2 when tapped for mana |

### Hypergeometric impact (approximate)

Using the same formula as the transform doc (`P(≥1 seen) = 1 − C(N−K, n)/C(N, n)`, N=99:

| Type | Turn 5 (n=11) v2 | Turn 5 v2.1 | Turn 7 (n=13) v2 | Turn 7 v2.1 |
|------|------------------|-------------|------------------|-------------|
| Earthbend | 67% (K=9) | **~71%** (K=10) | 73% | **~76%** |
| Waterbend | 62% (K=8) | **~55%** (K=6) | 69% | **~62%** |
| Airbend | 71% (K=10) | **71%** (K=10) | 77% | **77%** |
| Firebend | 62% (K=8) | **62%** (K=8) | 69% | **69%** |

**Qualitative assessment:**

- **Earthbend improves** — recovers part of the v1→v2 deficit from cutting Badgermole and Bitter Work.
- **Waterbend raw "seen" drops** — but v2 already rated waterbend *playability* as improved via Waterbender Ascension's on-demand {4}. Katara Prodigy and Spirit Water Revival were among the hardest sources to use on a tight transform turn anyway.
- **Cumulative transform by turn 7** should stay in the **~65–71%** optimistic band once passive sources (Toph FM, Ba Sing Se, Ascensions) are online.
- **Firebend bottleneck unchanged** — commander safety net + Generous Gift vs stax remain the mitigation.

### Cards protected from cuts (transform-critical)

| Card | Why keep |
|------|----------|
| Aang, at the Crossroads | Flex ETB: waterbend, earthbend, or airbend on demand |
| Toph, the Blind Bandit | Immediate ETB earthbend 2 for same-turn transform |
| All four Ascensions | Passive bend engines + quest payoffs |
| Ba Sing Se | Free earthbend every mana tap |
| Fire Nation Palace | Grants firebending 4 to any creature |
| Aang, Swift Savior | Flash airbend on creature or spell |

---

## Indirect Synergy Chains

### Sokka → Ally storm → earthbend draws

```
Cast Lesson (noncreature spell)
  → Sokka creates 1/1 Ally token
    → Haru earthbend 1 (×2 with Katara, the Fearless)
      → Avatar Aang draws 1–2 cards
```

On a transform turn where you cast Earthbending Lesson + Airbending Lesson with Sokka and Haru in play, you generate **two extra earthbend triggers** (four with Katara, the Fearless) without spending additional cards. This partially offsets the −2 waterbend K from cutting Spirit Water Revival and Katara Prodigy.

### Appa, Steadfast Guardian + flash airbend line

**Turn 5 transform (airbend step):**

1. Opponent's end step or your main phase 2: flash **Appa, Steadfast Guardian**
2. Airbend **one** cheap permanent you control (not the whole board)
3. Airbend trigger → Aang draws → transform completes

Pairs with **Aang, Swift Savior** as redundant flash airbend — if one is in hand, the other is backup. Both can target a spell on the stack (Swift Savior) or your permanents (Steadfast Guardian).

### Generous Gift → firebend unblocking

Firebend is combat-locked. Opponents running **Propaganda**, **Ghostly Prison**, or similar effects prevent attacks entirely. Generous Gift destroys those permanents, restoring the commander firebend safety net without adding a dedicated firebend source.

### Toph, the First Metalbender → passive earthbend

Once in play, Toph FM earthbends every end step without hand investment. Combined with **Ba Sing Se** (earthbend on tap) and **Earthbender Ascension** (ETB earthbend), earthbend becomes increasingly automatic from turn 6 onward — reducing hand dependency for the type that dropped most in the v1→v2 transition.

---

## EDHRec Comparison

EDHRec inclusion rates are approximate, sourced from [v1 analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-analysis.md) and [bracket3 analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-bracket3-analysis.md).

### Top Avatar: The Last Airbender cards for Aang, Master of Elements

| Card | EDHRec % | v2 status | v2.1 status |
|------|----------|-----------|-------------|
| Aang, Swift Savior | ~78% | In deck | In deck |
| Avatar's Wrath | ~74% | In deck | In deck |
| Waterbender Ascension | ~70% | In deck | In deck |
| **Sokka, Tenacious Tactician** | **~67%** | Missing | **In deck** |
| **Appa, Steadfast Guardian** | **~66%** | Missing | **In deck** |
| **Toph, the First Metalbender** | **~66%** | Missing | **In deck** |
| Toph, Hardheaded Teacher | ~64% | Missing | Still missing |
| Hakoda, Selfless Commander | ~56% | Missing | Still missing |
| Aang's Iceberg | ~52% | Missing | Still missing |
| Redirect Lightning | ~49% | Missing | Still missing |

### Cards cut vs EDHRec

| Cut | EDHRec relevance | Why cut anyway |
|-----|------------------|----------------|
| Spirit Water Revival | Low | Slow; redundant waterbend |
| Shamanic Revelation | Low–medium | Win-more; no bending |
| Katara, Bending Prodigy | Low–medium | Redundant waterbender |
| Appa, Loyal Sky Bison | Not top-tier | Superseded by Steadfast Guardian + Swift Savior |
| Scoured Barrens / Dismal Backwater | N/A (gates) | Shock land upgrade |

### Format staples added

| Card | Role | v2 gap addressed |
|------|------|------------------|
| Generous Gift | Permanent removal | Red flag #2: no artifact/enchantment answer |
| Watery Grave / Hallowed Fountain | Shock lands | Red flag #3: enters-tapped gates |

### Future EDHRec-aligned purchases (not in this order)

| Card | EDHRec % | Priority | Role |
|------|----------|----------|------|
| Teferi's Ageless Insight | Tier 0 (bracket3) | High | Doubles all draws including bending triggers |
| Firebending Lesson | Tier 0 | High | Lesson gy fuel + firebend (instant-speed backup) |
| Solve the Equation | Transform doc #1 | High | Tutors missing Lesson type |
| Redirect Lightning | ~49% | Medium | Instant-speed firebend without attacking |
| Toph, Hardheaded Teacher | ~64% | Low | Counter-based draw engine |

---

## Conservative Alternative (4 swaps only)

If maximizing waterbend K and minimizing creature churn is the priority, run only the **non-negotiable** upgrades:

| Add | Cut |
|-----|-----|
| Watery Grave | Scoured Barrens |
| Hallowed Fountain | Dismal Backwater |
| Generous Gift | Spirit Water Revival |
| Toph, the First Metalbender | Shamanic Revelation |

**Bench for later consideration:** Sokka, Tenacious Tactician, Appa, Steadfast Guardian, Return to Nature.

| Type | K (4-swap only) | vs full 6-swap |
|------|-----------------|----------------|
| Waterbend | 7 | +1 (keeps Katara Prodigy) |
| Earthbend | 10 | Same |
| Airbend | 10 | Same (keeps Loyal Sky Bison) |

**Trade-off:** Misses EDHRec Avatar staples (Sokka, Steadfast Appa) and keeps the weaker 6 CMC Appa and slow Katara Prodigy. Better for raw waterbend count; worse for Ally tribal synergy and flash airbend redundancy.

---

## Appendix — v2.1 Decklist Delta

Changes from [aang-master-of-elements-v2.md](aang-master-of-elements-v2.md) only. Unlisted cards are unchanged.

### Creatures

| Remove | Add |
|--------|-----|
| Katara, Bending Prodigy | Sokka, Tenacious Tactician |
| Appa, Loyal Sky Bison | Appa, Steadfast Guardian |
| — | Toph, the First Metalbender *(net +1 creature; Shamanic Revelation was sorcery)* |

**v2.1 creatures (24):** Aang, Swift Savior · Aang, at the Crossroads · Aang, the Last Airbender · **Appa, Steadfast Guardian** · Birds of Paradise · Earth King's Lieutenant · Fire Lord Zuko · Gran-Gran · Great Divide Guide · Haru, Hidden Talent · Hermitic Herbalist · Iroh, Grand Lotus · Katara, Water Tribe's Hope · Katara, the Fearless · Momo, Friendly Flier · North Pole Patrol · **Sokka, Tenacious Tactician** · Sun Warriors · The Lion-Turtle · **Toph, the First Metalbender** · Toph, the Blind Bandit · Uncle Iroh · Yue, the Moon Spirit · Zuko, Exiled Prince

### Instants

| Remove | Add |
|--------|-----|
| — | **Generous Gift** |

*Note: Spirit Water Revival was a sorcery, not an instant. Generous Gift adds to the instant package.*

**v2.1 instants (14):** Airbender's Reversal · Airbending Lesson · An Offer You Can't Refuse · Arcane Denial · Counterspell · Cycle of Renewal · Energybending · Enter the Avatar State · **Generous Gift** · Heroic Intervention · It'll Quench Ya! · Octopus Form · Origin of Metalbending · Swords to Plowshares

### Sorceries

| Remove | Add |
|--------|-----|
| Spirit Water Revival | — |
| Shamanic Revelation | — |

**v2.1 sorceries (10):** Aang's Journey · Avatar's Wrath · Crashing Wave · Day of Black Sun · Earthbending Lesson · Farseek · Nature's Lore · Rampant Growth · Shared Roots · Waterbending Lesson

### Lands

| Remove | Add |
|--------|-----|
| Scoured Barrens | **Watery Grave** |
| Dismal Backwater | **Hallowed Fountain** |

**v2.1 lands (37):** Airship Engine Room · Ba Sing Se · Blood Crypt · Boiling Rock Prison · Cascading Cataracts · Command Tower · Dreamroot Cascade · Exotic Orchard · Fabled Passage · Fire Nation Palace · Forest ×4 · **Hallowed Fountain** · Island ×4 · Kyoshi Village · Meditation Pools · Misty Palms Oasis · Mountain ×2 · North Pole Gates · Overgrown Tomb · Path of Ancestry · Plains ×2 · Rootbound Crag · Sacred Foundry · Spirebluff Canal · Sun-Blessed Peak · Sunpetal Grove · Swamp ×2 · **Watery Grave**

### Benched (not in deck)

- Return to Nature

---

## Cross-Links

- [aang-master-of-elements-v2.md](aang-master-of-elements-v2.md) — current deck list
- [aang-master-of-elements-v2-analysis.md](aang-master-of-elements-v2-analysis.md) — criteria scores and weak slots
- [aang-master-of-elements-v2-transform-probability.md](aang-master-of-elements-v2-transform-probability.md) — bending K tables and flip odds
- [aang-master-of-elements-v1-bracket3-analysis.md](../aang-master-of-elements-v1/aang-master-of-elements-v1-bracket3-analysis.md) — upgrade path and EDHRec priorities

---

*Analysis generated from v2 deck list, transform probability model, and seven purchased cards. Recommended build: v2.1 (6 swaps, 1 benched).*

---

## Independent Review Notes

*Cross-checked against v2 deck list, transform probability model, v1 analysis, and official oracle text sources.*

### Overall Agreement

**Largely agree — 5 of 6 include decisions and 1 bench decision are well-reasoned. One bench decision has a factual error that changes its conclusion. One include decision (Sokka) is correct but warrants a waterbend K caveat.**

---

### Card-by-Card Review

#### 1–2. Watery Grave / Hallowed Fountain — AGREE (5/5)

Both shock land swaps are unambiguous. The v2 analysis explicitly listed Scoured Barrens and Dismal Backwater as Tier 3 upgrade targets (the last two remaining enters-tapped gates). No transform penalty, only upside. Nothing to add.

#### 3. Generous Gift → Spirit Water Revival — AGREE WITH NUANCE (4/5)

The inclusion is correct: Generous Gift addresses v2 red flag #2 (no artifact/enchantment answer) and Spirit Water Revival is genuinely among the hardest waterbend sources to activate on a tight transform turn — waterbend {6} requires holding six mana worth of tap-able permanents, which is rarely realistic in the turns you most want to transform.

The nuance: this cut combined with the Sokka/Katara Prodigy swap reduces waterbend K from 8 → 6, meaning the two-card waterbend drop lands here and on swap #5 simultaneously. Addressed further under Sokka below.

#### 4. Toph, the First Metalbender → Shamanic Revelation — AGREE (4/5)

Correct decision. Shamanic Revelation requires a wide board at 5 CMC with no bending role — it is "win-more" by definition. Toph FM adds passive end-step earthbend 2 and recovers one of the three earthbend sources cut in the v1→v2 transition (K: 9 → 10). The scoring is fair; the end-step constraint (she cannot earthbend the turn she enters) is correctly flagged and does not change the verdict.

The artifact-to-land clause is correctly dismissed as near-zero value here; the only justification is the earthbend line.

#### 5. Sokka, Tenacious Tactician → Katara, Bending Prodigy — AGREE WITH WATERBEND CAVEAT

The logic for cutting Katara, Bending Prodigy is sound: end-step waterbend {6} has the same activation problem as Spirit Water Revival — you need six tap-equivalents available at end step, which competes with holding up interaction and rarely lines up cleanly on a transform turn. She is the second-least-activatable waterbend source in the deck.

**Caveat — waterbend K=6 is now the new raw-count bottleneck.** After both this swap and the Generous Gift swap, the hypergeometric table reads:

| Type | v2 K | v2.1 K | Turn 5 P(≥1 seen) |
|------|------|--------|-------------------|
| Firebend | 8 | 8 | 62% (commander safety net → ~82–88%) |
| Earthbend | 9 | 10 | ~71% |
| **Waterbend** | **8** | **6** | **~55%** |
| Airbend | 10 | 10 | 71% |

At K=6, waterbend's raw "seen" probability at turn 5 drops below firebend's hypergeometric value for the first time. Firebend is still harder to *activate* (requires attacking), but waterbend is now thinly covered at the card-seen level. The remaining six waterbend sources are all more playable than the two cut, which is the correct counter-argument, but it is worth tracking in playtesting.

**Sokka's indirect earthbend chain also requires three simultaneous pieces:** Sokka + Haru (or Earth King's Lieutenant) + the spell being cast. Without Haru in play, the earthbend chain contributes nothing and Sokka becomes a combat-buff Ally generator, which is still useful but should not be counted as an earthbend source in the transform ledger. The K=10 earthbend table should treat Sokka's contribution as a conditional multiplier on existing Haru triggers, not an independent earthbend source.

One underappreciated upside of Sokka not mentioned in the document: **prowess on all Allies**. Every Lesson cast also pumps every Ally on the board, which can make combat math favorable on the transform turn and afterward.

#### 6. Appa, Steadfast Guardian → Appa, Loyal Sky Bison — STRONGLY AGREE (5/5)

This swap is the cleanest upgrade of the six. Three independent improvements: flash (instant-speed airbend without telegraphing), lower CMC (5 vs 6), and multi-target airbend (flexible board selection on transform turns). The document correctly identifies the flash line.

**An additional synergy the document under-emphasizes:** Appa, Steadfast Guardian's second ability — "Whenever you cast a spell from exile, create a 1/1 white Ally creature token" — triggers on every airbent card that you recast for {2}. In a deck running Airbending Lesson, Aang the Last Airbender, Aang Swift Savior, Glider Staff, and Airbender Ascension as continuous airbend sources, you will regularly be casting from exile. Each recast generates an Ally token that can chain into Haru earthbend or Earth King's Lieutenant earthbend (doubled by Katara the Fearless). This is a genuine passive engine that scales with the existing airbend strategy, not just a one-shot airbend trigger.

This synergy should elevate Appa, Steadfast Guardian's transform consistency score from 4/5 to 5/5.

#### 7. Return to Nature — DISAGREE WITH BENCH DECISION

**The oracle text in the document is incorrect.** The document lists Return to Nature's oracle text as:

> "Choose one — Destroy target artifact; or destroy target enchantment; or destroy target artifact and target enchantment."

The actual oracle text for Return to Nature (Throne of Eldraine, #173) is:

> "Choose one — Destroy target artifact; or destroy target enchantment; or **exile target card from a graveyard**."

The third mode is **graveyard exile**, not "destroy both." This is a meaningful distinction. The document's entire bench rationale rests on Return to Nature being "redundant with Generous Gift" — but Generous Gift cannot exile cards from graveyards. The two cards occupy different roles:

| Card | Destroys permanents | Exiles from graveyard |
|------|--------------------|-----------------------|
| Generous Gift | Any permanent (any type) | No |
| Return to Nature | Artifacts and enchantments only | Yes (third mode) |

v2 analysis explicitly flags **"No graveyard interaction"** as a red flag (#3): "Reanimator and dredge still have no answer. One Relic of Progenitus fixes this." Return to Nature's exile mode is a direct answer to that gap — it is not Relic of Progenitus level (it is a one-shot instant vs. a repeatable artifact), but it is the only graveyard interaction in the purchased card set and it comes at 1G instant speed.

**Revised verdict for Return to Nature:** Should be reconsidered, not benched. The meaningful question is whether to include it alongside Generous Gift (for graveyard coverage) or keep it on the bench until a dedicated slot is available.

**Suggested swap if including Return to Nature:** Replace **Octopus Form** — the 1 CMC Lesson that grants hexproof and +1/+1 until end of turn to a creature. Octopus Form is in the deck to fill the Lesson count for Gran-Gran's threshold (3 Lessons in graveyard), but it is the Lesson with the least bending role and the weakest in-game impact. The Lesson graveyard count after v2.1 swaps remains at 12, so removing one Lesson drops the Gran-Gran threshold reliability slightly but does not break it.

Return to Nature as Octopus Form replacement gives the deck:
- Graveyard hate (v2 red flag #3 partially addressed)
- A redundant artifact/enchantment removal mode alongside Generous Gift
- Instant speed

The bench decision stands if waterbend K is the priority concern (cutting a Lesson slot risks thinning the graveyard count slightly), but the oracle text error means the bench call was made with incorrect information.

---

### Transform Probability — Post-Review Assessment

The document's transform probability ledger is mathematically consistent with its K counts. The key outstanding concern is waterbend at K=6:

- The six remaining waterbend sources are qualitatively better than the two cut (this is agreed).
- However, the "seen" probability gap is real. If playtesting shows waterbend as the recurring last-bend-missing bottleneck, the conservative 4-swap path (keeping Katara, Bending Prodigy; cutting only Appa + shock lands + Toph FM) preserves K=7 and reduces the gap.
- Recommend tracking: **how many transform failures are attributable to each bend type** in the first five to ten games. If waterbend gaps are frequent, revisit Sokka's include decision.

---

### Revised Recommendation Summary

| # | Decision | Agree/Disagree | Notes |
|---|----------|----------------|-------|
| 1 | Watery Grave IN | **Agree** | Clean land upgrade |
| 2 | Hallowed Fountain IN | **Agree** | Clean land upgrade |
| 3 | Generous Gift IN / Spirit Water Revival OUT | **Agree** | Correct removal gap fix; waterbend K drop is acceptable |
| 4 | Toph FM IN / Shamanic Revelation OUT | **Agree** | Passive earthbend > win-more draw |
| 5 | Sokka IN / Katara Prodigy OUT | **Agree with caveat** | Waterbend K=6 should be monitored in playtesting |
| 6 | Appa Steadfast IN / Appa Loyal OUT | **Strongly agree** | Exile-recast Ally token synergy is additional upside |
| 7 | Return to Nature benched | **Disagree** | Oracle text error: third mode is "exile from graveyard," not "destroy both." Addresses v2 red flag #3. Consider running over Octopus Form. |

**Net assessment:** The 6-swap v2.1 build is the right call. The only corrective action is reconsidering Return to Nature — specifically its graveyard exile mode — as a replacement for Octopus Form rather than a bench card.

---

*Review notes added against official oracle text sources and v2 transform probability model.*

---

## Alternative Swap Set — Preserving Waterbend K=8

The document's v2.1 build drops waterbend K from 8 to 6 by cutting two waterbend sources (Spirit Water Revival for Generous Gift; Katara, Bending Prodigy for Sokka). Below is an alternative swap set that includes all 7 purchased cards while keeping waterbend K unchanged.

### The Two Substitutions

**Substitution A — Generous Gift target:**
Instead of cutting Spirit Water Revival (waterbend source), cut **Day of Black Sun**.

**Substitution B — Sokka target:**
Instead of cutting Katara, Bending Prodigy (waterbend source), cut **Glider Staff**.

**Substitution C — Return to Nature:**
Include Return to Nature (oracle text: graveyard exile mode), cutting **Octopus Form**.

---

### Alternative Swap Table

| # | Add (purchased) | Cut (alternative) | Original Cut | Waterbend Δ |
|---|-----------------|-------------------|--------------|-------------|
| 1 | Watery Grave | Scoured Barrens | Same | — |
| 2 | Hallowed Fountain | Dismal Backwater | Same | — |
| 3 | Generous Gift | **Day of Black Sun** | Spirit Water Revival | **0 (K preserved)** |
| 4 | Toph, the First Metalbender | Shamanic Revelation | Same | — |
| 5 | Sokka, Tenacious Tactician | **Glider Staff** | Katara, Bending Prodigy | **0 (K preserved)** |
| 6 | Appa, Steadfast Guardian | Appa, Loyal Sky Bison | Same | — |
| 7 | Return to Nature | **Octopus Form** | (benched in v2.1) | — |

---

### Justification for Each Cut

#### Day of Black Sun (for Generous Gift)

Day of Black Sun is the second board wipe in v2. It destroys all creatures with mana value X or less at cost {X}{B}{B} — the deck's hardest color to produce. **Avatar's Wrath** already covers the board wipe role and is strictly better in this deck: it is one-sided (opponents lose their boards, you keep yours), it counts as an airbend trigger, and it exiles rather than destroys. Day of Black Sun's overlap with Avatar's Wrath is high enough that losing it does not meaningfully reduce the deck's removal suite.

Trading the second board wipe for the only permanent-removal spell (Generous Gift) is the better functional exchange. The v2 analysis rates the interaction package 7.5/10 and explicitly flags "no artifact/enchantment removal" as red flag #2. Generous Gift addresses that gap without touching any waterbend source.

#### Glider Staff (for Sokka)

Glider Staff contributes airbend on ETB or equip, grants flying and +1/+1 to the equipped creature, and equips for {2}. At the time of the Sokka evaluation, airbend K=10 is the highest of any bending type by a meaningful margin. Losing one airbend source is the least costly reduction across the four types:

| Airbend K | Turn 5 P(≥1 seen) | Turn 7 P(≥1 seen) |
|-----------|-------------------|-------------------|
| K=10 (v2) | 71% | 77% |
| K=9 (alternative) | 67% | 73% |
| K=6 (waterbend in v2.1) | 55% | 62% |

The 4 pp drop on airbend (71% → 67%) is far less damaging than the 7 pp drop on waterbend (62% → 55%) from the original v2.1 plan, because airbend starts from a position of strength and still ends above both waterbend and firebend even after the cut.

Additionally, Glider Staff's flying and +1/+1 grant is partially redundant once Appa, Steadfast Guardian is in the deck — Steadfast Guardian is already flying, already airbends on ETB, and costs 5 CMC vs. the 3 CMC cast + 2 CMC equip cost of Glider Staff. The Glider Staff's primary remaining value (airbend trigger on equip) is the one line you are intentionally reducing.

#### Octopus Form (for Return to Nature)

Octopus Form is the lowest-impact Lesson in the deck — 1G to give a creature hexproof and +1/+1 until end of turn. It exists mainly to pad the Lesson count for Gran-Gran's three-Lesson threshold. Dropping from 12 Lessons to 11 is a small reduction; Gran-Gran's threshold becomes slightly less consistent but the remaining 11 Lessons still cover it reliably across a typical game.

Return to Nature fills the graveyard interaction gap that no other card in the deck covers (v2 red flag #3). This is justified separately in the review notes above.

---

### Bending K Comparison

| Type | v2 baseline | Document v2.1 | Alternative v2.1 |
|------|-------------|----------------|------------------|
| Firebend | 8 | 8 | 8 |
| Earthbend | 9 | **10** | **10** |
| Waterbend | 8 | **6** | **8** |
| Airbend | 10 | 10 | **9** |

---

### Per-Turn Probability Comparison (naive P(≥1 seen))

| Turn | Type | v2 baseline | Document v2.1 | Alternative v2.1 |
|------|------|-------------|----------------|------------------|
| Turn 5 | Firebend (K=8) | 62% | 62% | 62% |
| Turn 5 | Earthbend | 67% (K=9) | **71%** (K=10) | **71%** (K=10) |
| Turn 5 | Waterbend (K=8 vs 6 vs 8) | 62% | **55%** | **62%** |
| Turn 5 | Airbend (K=10 vs 10 vs 9) | 71% | 71% | **67%** |
| Turn 7 | Waterbend | 69% | **62%** | **69%** |
| Turn 7 | Airbend | 77% | 77% | **73%** |

### Naive All-4 Simultaneous Probability

```
Document v2.1 turn 5:   0.62 × 0.71 × 0.55 × 0.71 ≈ 17.2%
Alternative v2.1 turn 5: 0.62 × 0.71 × 0.62 × 0.67 ≈ 18.3%

Document v2.1 turn 7:   0.69 × 0.77 × 0.62 × 0.77 ≈ 25.4%
Alternative v2.1 turn 7: 0.69 × 0.77 × 0.69 × 0.73 ≈ 26.8%
```

The alternative produces a slightly higher naive all-4 probability at both turn 5 and turn 7 because the weakest bottleneck (waterbend) is preserved. The document's v2.1 plan concentrates the variance on one type (waterbend at 55%), which drags the product down despite airbend and earthbend being high. The alternative distributes the tradeoff more evenly — airbend drops 4 pp, but that reduction costs less than a 7 pp waterbend drop because airbend starts higher.

---

### Trade-Off Summary

| | Document v2.1 | Alternative v2.1 |
|-|---------------|-----------------|
| Board wipes | 2 (Avatar's Wrath + Day of Black Sun) | **1** (Avatar's Wrath only) |
| Permanent removal | Generous Gift | Generous Gift |
| Graveyard interaction | None | **Return to Nature (exile mode)** |
| Waterbend K | **6** | **8** |
| Airbend K | 10 | **9** |
| Naive all-4 turn 7 | ~25.4% | **~26.8%** |
| Lesson count | 12 | **11** |
| Spirit Water Revival retained | No | **Yes** |
| Katara, Bending Prodigy retained | No | **Yes** |
| Glider Staff retained | Yes | **No** |
| Day of Black Sun retained | Yes | **No** |

**When to prefer the document's v2.1:** If the meta includes wide-board strategies that Avatar's Wrath cannot handle alone (very aggressive token strategies, creature-based combo), the second board wipe (Day of Black Sun) has real value and waterbend K=6 is an acceptable cost.

**When to prefer the alternative:** If waterbend consistency is the priority — especially if early playtesting reveals waterbend as the transform bottleneck rather than firebend — the alternative preserves both Spirit Water Revival and Katara, Bending Prodigy while still including every purchased card. The naive all-4 probability is marginally better and the distribution across types is more balanced.

---

*Alternative swap analysis added to document. All probabilities calculated using hypergeometric formula P(X≥1) = 1 − C(N−K, n)/C(N, n), N=99.*
