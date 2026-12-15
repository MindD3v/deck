# Iroh, Grand Lotus — Aang v1 Inclusion Evaluation

This document evaluates adding **Iroh, Grand Lotus** to [aang-master-of-elements-v1.md](aang-master-of-elements-v1.md), recommends a swap, and situates the change against the deck analyses in [aang-master-of-elements-v1-analysis.md](aang-master-of-elements-v1-analysis.md) and [aang-master-of-elements-v1-bracket3-analysis.md](aang-master-of-elements-v1-bracket3-analysis.md).

---

## 1. Executive Summary

| Question | Answer |
|----------|--------|
| Should you add Iroh, Grand Lotus? | **Yes** |
| Recommended swap | **Out Fire Sages → In Iroh, Grand Lotus** |
| Secondary swap (if keeping Fire Sages) | Out Vindictive Warden → In Iroh, Grand Lotus |
| In collection? | **No** — acquire separately (~$0.27) |
| EDHREC inclusion in Avatar Aang decks | **~43%** ([EDHREC](https://edhrec.com/commanders/avatar-aang)) |

Your intuition is correct: Iroh, Grand Lotus turns the deck’s existing **Lesson graveyard** from a passive fuel source (Gran-Gran, The Lion-Turtle, Hermitic Herbalist) into an **active recursion engine**. It pairs with **Avatar Aang**’s bending draws, stacks with **Uncle Iroh** and **Aang, Master of Elements** cost reduction, and upgrades firebend coverage with **firebending 2**.

The v1 analysis flags **zero recursion** as a core resilience gap (Resilience 6/10). Iroh addresses that gap without breaking the four-bend transform plan or Lesson package integrity.

---

## 2. Card Reference — Iroh, Grand Lotus

**Mana cost:** {3}{G}{U}{R} (mana value 6)  
**Type:** Legendary Creature — Human  
**Color identity:** Temur ({G}{U}{R}) — legal in Avatar Aang ({W}{U}{B}{R}{G})

**Oracle text (summary):**
- **Firebending 2** — Whenever this creature attacks, add {R}{R}. This mana lasts until end of combat.
- During **your turn**, each **non-Lesson** instant and sorcery card in your graveyard has **flashback**. The flashback cost is equal to that card’s mana cost.
- During **your turn**, each **Lesson** card in your graveyard has **flashback {1}**.

**Flashback reminder:** You may cast a card from your graveyard for its flashback cost. When it resolves, it is **exiled** instead of going to the graveyard. This is repeat value per copy, not an infinite loop on the same card.

---

## 3. Synergy Analysis vs v1 Packages

### 3.1 Lesson graveyard — the missing recursion layer

v1 runs **12 Lesson cards** (8 instants, 4 sorceries). Every Lesson cast from hand:
1. Triggers a bending type → **draws a card** from Avatar Aang (when he is in play).
2. Lands in the graveyard → counts toward Gran-Gran’s 3+ threshold, Lion-Turtle, and Hermitic Herbalist.

Without Iroh, those Lessons are **one-and-done**. With Iroh in play during your turn, each Lesson in the graveyard can be cast again for **{1}** — and each replay triggers bending again for another draw.

```mermaid
flowchart LR
  subgraph setup [Existing v1 loop]
    CastLesson[Cast Lesson from hand]
    GyFill[Lesson enters graveyard]
    GranGran[Gran-Gran / Lion-Turtle / Herbalist online]
  end
  subgraph iroh [Iroh Grand Lotus layer]
    IrohInPlay[Iroh Grand Lotus in play]
    Flashback["Flashback Lesson for {1}"]
    BendAgain[Bending trigger resolves again]
    AangDraw[Aang draws again]
  end
  subgraph discounts [Cost stack on back face]
    UncleIroh[Uncle Iroh: Lessons cost 1 less]
    AangBack["Aang back: {WUBRG} less"]
    FreeReplay["Lesson flashback often {0}"]
  end
  CastLesson --> GyFill --> GranGran
  GyFill --> IrohInPlay --> Flashback
  Flashback --> BendAgain --> AangDraw
  UncleIroh --> FreeReplay
  AangBack --> FreeReplay
  FreeReplay --> Flashback
```

**Non-Lesson flashback** also matters for v1’s interaction suite: Counterspell, Arcane Denial, Day of Black Sun, Crashing Wave, and ramp sorceries can be replayed at full mana cost during your turn — useful after a board wipe or counter war once Aang’s back face is active.

### 3.2 Avatar Aang commander synergy

| Interaction | Effect |
|-------------|--------|
| **Lesson flashback + bending** | Replaying Earthbending Lesson, Airbending Lesson, Waterbending Lesson, Origin of Metalbending, etc. **re-triggers** earth/water/airbend → **extra draws** toward transform and post-flip advantage |
| **Aang back face cost reduction** | Spells you cast cost {W}{U}{B}{R}{G} less — makes 6-mana Iroh easier late-game; with enough reduction, **{1}** Lesson flashback becomes **{0}** |
| **Uncle Iroh stack** | Different roles: Uncle discounts **casting Lessons from hand**; Grand Lotus enables **flashback from yard**. Together they make Lesson replays effectively free once the engine is online |
| **Firebending 2** | Upgrades a firebender slot vs Fire Sages (firebending 1); helps the combat-locked firebend bottleneck documented in [aang-master-of-elements-v1-transform-probability.md](aang-master-of-elements-v1-transform-probability.md) |

**Cost reduction stack (typical late-game line):**

| Source | Effect on Lesson flashback {1} |
|--------|-------------------------------|
| Uncle Iroh | Lesson spells you cast cost {1} less |
| Gran-Gran (3+ Lessons in gy) | Noncreature spells cost {1} less *(Lessons qualify)* |
| Aang, Master of Elements (back) | Spells cost {W}{U}{B}{R}{G} less |
| **Net** | {1} flashback often resolves for **{0}** |

Note: Gran-Gran’s discount applies to “noncreature spells you **cast**” — flashback is casting from the graveyard, so it applies.

### 3.3 Transform engine

The four-bend line (firebender attack → earthbend Lesson → waterbend via Katara → flash airbend) gains a **second pass** once Lessons hit the graveyard and Iroh is in play:

1. Cast Earthbending Lesson → earthbend, draw, Lesson in gy.
2. Deploy Iroh, Grand Lotus; attack with Iroh (firebending 2) + Aang → firebend draws.
3. Flashback Earthbending Lesson for {1} (often {0}) → **second earthbend**, second draw.
4. Same turn: flash Airbending Lesson at instant speed → extra airbend + draw.

This does not create a guaranteed turn-5 transform by itself — Iroh’s 6 CMC means he usually arrives **after** the first transform attempt — but he dramatically improves **post-flip turns** and any game where you’ve already cast several Lessons.

### 3.4 Firebend coverage

After swapping Fire Sages for Iroh Grand Lotus, v1 retains **9 firebend sources** in the 99 plus the commander:

| Source | Notes |
|--------|-------|
| Avatar Aang (commander) | Firebending 2; baseline |
| Uncle Iroh | Firebending 1; Lesson discount |
| Iroh, Grand Lotus | Firebending 2; recursion engine |
| Vindictive Warden | Firebending 1 |
| Fire Lord Zuko | Firebending X |
| Zuko, Exiled Prince | Firebending 3 |
| Sun Warriors | Firebending X |
| Firebender Ascension token | Firebending 1 on ETB |
| The Legend of Roku | Ch.I firebend; Avatar Roku has firebending 4 |
| Fire Nation Palace (land) | Grants firebending 4 for {2}{R} |

Firebend remains the weakest bending type (attack-dependent), but coverage is still robust. Iroh replaces the **lowest-impact** dedicated firebender with a **strict upgrade** on both firebending count and overall utility.

### 3.5 What Iroh does *not* synergize with

- **Katara, the Fearless** — Iroh, Grand Lotus is **not** an Ally. His firebending trigger does not double.
- **Casting Firebending Lesson** — does **not** trigger firebend; only the **firebending N** keyword on attack does. (Same rule as documented in bracket3 Tier 0 notes.)
- **Commander zone** — Iroh recurs **spells**, not Avatar Aang. Repeated commander removal / tax is still a vulnerability.

---

## 4. Honest Limitations

| Limitation | Impact |
|------------|--------|
| **6 CMC** | Highest creature cost in v1 besides Appa. Needs ramp; ideally cast after Aang flips so cost reduction applies to the cast itself |
| **Must stick to matter** | As a card in the 99 (not commander), a removed Iroh stops the engine until recast. Lightning Greaves, Heroic Intervention, and Enter the Avatar State become more important |
| **Not infinite recursion** | Flashback exiles the card. Each Lesson gets **one extra cast** per time it enters the graveyard. “Endless” in practice means chaining many cheap replays in one stocked yard, not looping the same card forever |
| **Not an Ally** | Misses Katara, the Fearless doubling |
| **Not in Collection.csv** | Must acquire (~$0.27) |
| **Does not fix commander tax** | No help recasting Avatar Aang from the command zone |

---

## 5. Swap Recommendation

### Primary: Out Fire Sages → In Iroh, Grand Lotus

| | Fire Sages | Iroh, Grand Lotus |
|---|------------|-------------------|
| CMC | 2 | 6 |
| Firebend | Firebending 1 | Firebending 2 |
| Role | Cheapest redundant firebender | Recursion engine + stronger firebender |
| v1 analysis | Listed as filler / low standalone value | Addresses recursion gap |
| Bracket3 analysis | First recommended cut (→ Firebending Lesson) | EDHREC staple at ~43% Aang inclusion |

**Why Fire Sages over other cuts:**

- Fire Sages’ only job is cheap firebending 1 — Iroh Grand Lotus supersedes that role entirely while adding the graveyard engine.
- v1 keeps 9 other firebend sources after the cut (see §3.4).
- Both v1-analysis and bracket3-analysis already identify Fire Sages as the lowest-impact creature slot.

### Secondary: Out Vindictive Warden → In Iroh, Grand Lotus

Choose this if you want to keep Fire Sages as the **cheapest** early firebender for turn-5 transform math. Vindictive Warden’s {3} ping is slow; its firebending role is redundant once Iroh is in the deck.

### Cuts not recommended

| Card | Why keep |
|------|----------|
| Uncle Iroh | Lesson discount + cheap firebender; stacks with Grand Lotus (both Irohs in high-synergy Aang lists) |
| Appa, Loyal Sky Bison | Unique airbend-on-attack; transform line |
| Badgermole | Earthbend ETB; bracket3 suggests cutting later for Waterbender Ascension, not for Iroh |
| Any Lesson | Reduces Gran-Gran / Lion-Turtle fuel and bend density |
| Gran-Gran / Lion-Turtle / Hermitic Herbalist | Core cost-reduction and mana package |

---

## 6. Sample Lines

### Transform acceleration (Iroh online, Aang front face)

1. **Main phase:** Cast Earthbending Lesson → earthbend 4, draw 1. Lesson exiled to gy after resolution.
2. **Combat:** Attack with Avatar Aang + Iroh, Grand Lotus → firebend (Aang firebending 2 + Iroh firebending 2) → two draws.
3. **Main phase 2:** Flashback Earthbending Lesson for {1} (often {0} with Uncle Iroh + Gran-Gran) → second earthbend, second draw.
4. **End step / opponent’s turn:** Flashback Airbending Lesson → airbend + draw. If all four bend types occurred this turn, Aang transforms.

### Post-flip value turn (Aang, Master of Elements)

- Aang back face + Uncle Iroh + 5+ Lessons in gy.
- Flashback Waterbending Lesson ({0}) → waterbend or draw 3, plus draw from Aang.
- Flashback It'll Quench Ya! ({0}) → counter a key spell, plus draw.
- Flashback Origin of Metalbending ({0}) → earthbend or indestructible, plus draw.
- Attack with Iroh (firebending 2) for combat mana and another firebend draw.

One turn can easily generate **6–10+ cards** while reusing interaction and ramp from the graveyard.

---

## 7. EDHREC and Meta Context

- **~43% inclusion** in Avatar Aang decks on [EDHREC](https://edhrec.com/commanders/avatar-aang) — higher than many cards currently in v1 (e.g., Badgermole, Honest Work, Watery Grasp, Spirit Water Revival).
- [EDHREC’s Iroh, Grand Lotus deck tech](https://edhrec.com/articles/learning-lessons-with-iroh-grand-lotus-in-commander) highlights the Uncle Iroh + Lesson flashback pairing; the same logic applies when Grand Lotus is in the 99 under Avatar Aang.
- Iroh, Grand Lotus is **not** on the Commander Brackets Game Changers list — appropriate for Bracket 2–3 tables.

---

## 8. Bracket and Power Impact

This swap fits **Bracket 2–3 intent**:

- On-theme Avatar / Lesson synergy; no Game Changer; no early two-card infinite.
- Raises **resilience** (spell recursion) and **card advantage ceiling** without cutting Lesson density or four-bend lines.
- Complements — does not replace — Tier 0–1 upgrades from [aang-master-of-elements-v1-bracket3-analysis.md](aang-master-of-elements-v1-bracket3-analysis.md) (Teferi's Ageless Insight, Aang Swift Savior, Avatar's Wrath, etc.).

**Projected impact:**

| Criterion | Before | After Iroh add |
|-----------|--------|----------------|
| Resilience | 6/10 (zero recursion) | ~6.5–7/10 (Lesson/spell replay) |
| Synergy | 7.5/10 | ~7.5–8/10 (gy engine activated) |
| Curve | 8.5/10 (low avg CMC) | ~8/10 (one 6-drop; acceptable with 16 ramp sources) |

---

## 9. Optional Follow-Up Swaps

If you implement the Fire Sages cut and later want another upgrade without removing Iroh:

| Add | Cut | Notes |
|-----|-----|-------|
| Firebending Lesson | (already cut Fire Sages) | Adds Lesson gy fuel; does **not** trigger firebend on cast — only improves Gran-Gran count |
| Teferi's Ageless Insight | Honest Work | Doubles all draws including flashback bending draws (Tier 0, in collection) |
| Aang, Swift Savior | Fated Firepower | EDHREC ~78%; flash airbend on ETB (Tier 1 buy) |

Do **not** cut Uncle Iroh when adding Iroh, Grand Lotus — they serve complementary roles.

---

## 10. Implementation

**Recommended change to v1:**

```
- 1x Fire Sages
+ 1x Iroh, Grand Lotus
```

See [aang-master-of-elements-v1.md](aang-master-of-elements-v1.md) for the updated decklist (if synced).

---

## Cross-Links

- [aang-master-of-elements-v1.md](aang-master-of-elements-v1.md) — current decklist
- [aang-master-of-elements-v1-analysis.md](aang-master-of-elements-v1-analysis.md) — full criteria scores and Phase 0 familiarization
- [aang-master-of-elements-v1-bracket3-analysis.md](aang-master-of-elements-v1-bracket3-analysis.md) — Bracket 3 upgrade path
- [aang-master-of-elements-v1-transform-probability.md](aang-master-of-elements-v1-transform-probability.md) — firebend bottleneck analysis

---

*Evaluation generated from v1 deck analysis, EDHREC Avatar Aang synergy data, and Iroh, Grand Lotus rules interaction with Lesson flashback and Avatar Aang cost reduction.*
