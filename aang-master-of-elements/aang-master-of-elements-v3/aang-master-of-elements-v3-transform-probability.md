# Aang, Master of Elements v3 — Transform Probability Analysis

> **Note:** links to earlier versions in this file point to files that were removed from the working tree. They exist in the repo history (commit `31b3077`).

Deck list: [aang-master-of-elements-v3.md](aang-master-of-elements-v3.md). Prior versions: [v2 transform analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-transform-probability.md), [v2 purchased-cards swap analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md).

**v3 build:** **Octopus Form** cut; **Spirit Water Revival** in deck (not cut for **Generous Gift**). Waterbend K=**7**; **11 Lessons** (down from 12). See [Section 10](#section-10--octopus-form--spirit-water-revival-swap) and [Section 11](#section-11--lesson-count-impact-12--11).

---

## Summary Verdict

| Question | v2 | v3 (current) | v3 alt. (if SWR cut for Gift) |
|----------|-----|--------------|-------------------------------|
| Bending sources per type | Fire 8 · Earth 9 · Water 8 · Air 10 | Fire 8 · Earth 10 · Water **7** · Air 9 | Water **6** |
| Lesson count | **12** | **11** | 11 |
| Weakest type (raw count)? | — | **Waterbend** (7) | Waterbend (6) |
| P(≥1 waterbend seen) turn 5 | 62.5% | **57.4%** | 51.6% |
| P(≥1 waterbend seen) turn 7 | 69.0% | **63.9%** | 58.0% |
| P(≥1 Lesson seen) turn 5 | 77.8% | **74.6%** | 74.6% |
| Naive all-4 seen turn 7 | ~27.0% | **~26.3%** | ~23.9% |
| Cumulative transform by turn 7 | ~65–71% | **~66–72%** | ~63–69% |

---

## Section 1 — Bending Source Inventory (v3)

Reliability tiers:
- **Always-on** — activates from hand with no board state required
- **Conditional** — requires specific permanents in play or untapped
- **Combat-locked** — requires a creature with firebending to attack

*Counting rules:* K values count cards in the 99-card main deck (commander excluded). **Enter the Avatar State** excluded from airbend — grants hexproof/flying but does not airbend.

### Firebend Sources (8 cards + commander)

Unchanged from v2.

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Avatar Aang *(commander)* | 4 | Combat-locked | Firebending 2; baseline |
| Uncle Iroh | 3 | Combat-locked | Firebending 1 |
| Iroh, Grand Lotus | 6 | Combat-locked | Firebending 2; Lesson flashback {1} |
| Fire Lord Zuko | 3 | Combat-locked | Firebending X |
| Zuko, Exiled Prince | 4 | Combat-locked | Firebending 3 |
| Sun Warriors | 4 | Combat-locked | Firebending X |
| Firebender Ascension *(token)* | 2 | Conditional | 2/2 with firebending 1 on ETB |
| The Legend of Roku | 4 | Conditional | Ch.I firebend; Avatar Roku has firebending 4 |
| Fire Nation Palace *(land)* | 0 | Conditional | Grants firebending 4 for {2}{R} |

**v3 note:** **Generous Gift** does not add a firebend source but unblocks firebend by destroying Propaganda, Ghostly Prison, etc.

---

### Earthbend Sources (10 cards) — v3 improvement

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Earthbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Earthbend 4 |
| Shared Roots *(sorcery/Lesson)* | 2 | Always-on | Earthbend 1 + ramp |
| Origin of Metalbending *(instant/Lesson)* | 2 | Always-on | Earthbend up to 2; instant |
| Haru, Hidden Talent | 2 | Conditional | Earthbend 1 per Ally ETB |
| Earth King's Lieutenant | 2 | Conditional | Earthbend 1 per Ally ETB |
| Toph, the Blind Bandit | 3 | Conditional | ETB earthbend 2 |
| **Toph, the First Metalbender** | 3 | Conditional | **End-step earthbend 2 (NEW in v3)** |
| Earthbender Ascension | 3 | Conditional | ETB earthbend 2 |
| Aang, at the Crossroads | 5 | Conditional | ETB choose earthbend/waterbend/airbend |
| Ba Sing Se *(land)* | 0 | Conditional | Earthbend 2 when tapped for mana |

**Indirect earthbend (not in K):** **Sokka, Tenacious Tactician** — each Lesson creates an Ally → Haru/Lieutenant earthbend (×2 with Katara, the Fearless). Requires Sokka + Haru in play.

**v3 change:** K rises from 9 (v2) → **10**. Earthbend is no longer the numerical weak point.

---

### Waterbend Sources (K = 7) — v3

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Waterbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Waterbend {2} or draw 3 |
| Crashing Wave *(sorcery)* | 2 | Always-on | Waterbend {X}, tap + stun |
| **Spirit Water Revival** *(sorcery)* | 3 | Always-on | **Waterbend {6} + look at top 6 — retained in v3** |
| North Pole Patrol | 3 | Conditional | Waterbend {3} on enter or untap |
| Katara, Water Tribe's Hope | 5 | Conditional | Tap team: waterbend {X} |
| Waterbender Ascension | 3 | Conditional | Waterbend {4} for unblockable; draw at 4+ counters |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend {2} |

*Optional 8th:* **Yue, the Moon Spirit** — Waterbend {5} for free cast; omitted from K tables.

**v3 change:** **Katara, Bending Prodigy** cut for Sokka (−1 waterbend). **Spirit Water Revival** retained — **Generous Gift** replaces **Octopus Form** instead (per purchased-swap revision). K: 8 → **7**.

#### Alternate build (K = 6) — if Spirit Water Revival were cut for Generous Gift

Per the original [purchased-cards swap analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md), Gift was slated to replace Spirit Water Revival. v3 rejects that — see Summary Verdict column "v3 alt."

---

### Airbend Sources (9 cards) — v3 correction

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Airbending Lesson *(instant/Lesson)* | 3 | Always-on | Airbend + draw |
| Airbender's Reversal *(instant/Lesson)* | 2 | Always-on | Airbend or destroy attacker + draw |
| Cycle of Renewal *(instant/Lesson)* | 3 | Always-on | Airbend + land ramp |
| Avatar's Wrath *(sorcery)* | 4 | Always-on | Mass airbend (usually saved for control) |
| Aang, Swift Savior | 2 | Conditional | Flash; airbends creature or spell |
| Airbender Ascension | 2 | Conditional | ETB airbend; EOT airbend at 4+ counters |
| Aang, the Last Airbender | 4 | Conditional | ETB airbend opponent permanent |
| **Appa, Steadfast Guardian** | 5 | Conditional | **Flash; ETB airbend your permanents; Ally tokens on cast-from-exile** |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |

**v3 change:** **Glider Staff** and **Appa, Loyal Sky Bison** out; **Appa, Steadfast Guardian** in. Net K: 10 → **9**. Still strong — four always-on spells plus dual flash airbend (Swift Savior + Steadfast Appa).

---

## Section 2 — Hypergeometric Probability Tables

### Formula

```
P(at least 1 source seen in n cards) = 1 - C(N-K, n) / C(N, n)

N = 99  (main deck, excluding commander)
K = bending sources of that type
n = 7 + (turn - 1) draw steps
```

### Table 1 — P(≥1 source seen) by Turn

| Turn | n | Fire K=8 | Earth K=10 | Water K=7 | Water K=6 (alt.) | Air K=9 | Lessons K=11 | Lessons K=12 |
|------|---|----------|------------|-----------|------------------|---------|--------------|--------------|
| 1 | 7 | 45.6% | 53.7% | 41.2% | 36.4% | 49.8% | 41.2% | 45.6% |
| 5 | 11 | 62.5% | 71.0% | **57.4%** | 51.6% | 67.0% | **74.6%** | 77.8% |
| 7 | 13 | 69.0% | 77.3% | **63.9%** | 58.0% | 73.4% | **80.6%** | 83.5% |

### Table 1b — v2 vs v3 (Turn 5 and Turn 7)

| Type | v2 K | v3 K | Turn 5 v2 | Turn 5 v3 | Turn 7 v2 | Turn 7 v3 |
|------|------|------|-----------|-----------|-----------|-----------|
| Firebend | 8 | 8 | 62.5% | 62.5% | 69.0% | 69.0% |
| Earthbend | 9 | 10 | 67.0% | **71.0%** | 73.4% | **77.3%** |
| Waterbend | 8 | **7** | 62.5% | **57.4%** | 69.0% | **63.9%** |
| Airbend | 10 | 9 | 71.0% | 67.0% | 77.3% | 73.4% |
| Lessons | 12 | **11** | 77.8% | **74.6%** | 83.5% | **80.6%** |

**Key takeaway:** v3 trades one Lesson and one waterbend source (Katara Prodigy) for earthbend, interaction, and Avatar staples. Keeping Spirit Water Revival avoids the K=6 waterbend floor.

### Table 2 — Naive P(all 4 seen simultaneously)

| Turn | v2 (K 8/9/8/10) | v3 (K 8/10/7/9) | v3 alt. if SWR cut (K 8/10/6/9) |
|------|-----------------|-----------------|--------------------------------|
| 5 | ~18.6% | **~17.0%** | ~15.3% |
| 7 | ~27.0% | **~26.3%** | ~23.9% |
| 9 | ~36.0% | **~35.1%** | ~32.2% |

---

## Section 3 — Firebend Bottleneck Analysis

Unchanged from v2 — see [v2 Section 3](../aang-master-of-elements-v2/aang-master-of-elements-v2-transform-probability.md#section-3--firebend-bottleneck-analysis).

**v3 additions:**
- **Generous Gift** destroys attack-prevention permanents — improves effective firebend availability beyond raw K
- **Appa, Steadfast Guardian** does not help firebend directly but protects board presence for backup firebenders

**Effective firebend by turn 5:** ~82–88% (commander safety net dominates raw 62.5%)

---

## Section 4 — Waterbend Bottleneck Analysis (v3 focus)

### Why Waterbend is the weak point (v3)

| Change | Effect on waterbend K |
|--------|----------------------|
| Katara, Bending Prodigy → Sokka | −1 |
| Spirit Water Revival retained (not cut for Gift) | 0 |
| **Net vs v2** | **8 → 7** |

Sokka partially compensates via indirect value (Lesson → Ally → Haru earthbend) but does **not** add a waterbend source. Waterbender Ascension and Katara Hope remain the primary transform-turn lines.

### Waterbend activation difficulty ranking

| Card | Transform-turn ease | Notes |
|------|---------------------|-------|
| Waterbender Ascension {4} | **High** | On-demand; best v2/v3 upgrade |
| Aang, at the Crossroads (waterbend {2}) | **High** | Flexible ETB if in hand |
| Crashing Wave | **Medium** | Cheap spell; waterbend {X} scales |
| Waterbending Lesson (waterbend {2}) | **Medium** | Or draw 3 instead — opportunity cost |
| North Pole Patrol | **Medium** | Needs untap or ETB same turn |
| Katara, Water Tribe's Hope | **Medium** | Needs board + untapped permanents |
| **Spirit Water Revival** (waterbend {6}) | **Low–medium** | Castable from hand same turn; {6} tap cost is steep |
| **Katara, Bending Prodigy** (waterbend {6}) | **Low** | Needs prior deployment; end-step only |

Both restored options share the expensive {6} waterbend cost. The difference is **timing and deployment**.

---

## Section 5 — Turn-by-Turn Narrative Scenario

### Ideal Transform Turn (Turn 5) — v3

**Turns 1–3:** Ramp (Sol Ring, Signet, Birds), deploy **Sokka** and **Haru** if possible, Mystic Remora.

**Turn 4:** Cast Avatar Aang. Optionally **Toph, the Blind Bandit** or **Uncle Iroh**.

**Turn 5:**
1. **Combat:** Aang attacks → **firebend** draw
2. **Main:** Earthbending Lesson or Shared Roots → **earthbend** draw
3. **Main:** Waterbender Ascension {4}, Katara Hope tap line, or **Spirit Water Revival** {6} → **waterbend** draw
4. **Opponent's EOT or MP2:** Flash **Airbending Lesson**, **Aang, Swift Savior**, or **Appa, Steadfast Guardian** → **airbend** draw
→ Aang transforms

**v3-specific lines:**
- **Sokka + 2 Lessons:** Two Ally tokens → Haru earthbend ×2 (×4 with Katara Fearless) — bonus draws beyond the four required bends
- **Toph FM:** If deployed turn 4, end-step earthbend 2 on turn 5 can substitute for an earth Lesson (frees a card slot)
- **Steadfast Appa:** Flash airbend without exiling entire board; cast-from-exile Ally tokens feed Haru

**Turn 6+:** Toph FM passive earthbend, Airbender Ascension EOT airbend, Iroh Grand Lotus flashback, Ba Sing Se every tap.

---

## Section 6 — Multi-Bend Efficiency Multipliers

| Card | CMC | Bends | v3 notes |
|------|-----|-------|----------|
| Aang, at the Crossroads | 5 | W/E/A choose | Still the best flex gap-filler |
| Ba Sing Se | 0 | Earth (passive) | Free every tap |
| Waterbender Ascension | 3 | Water {4} | Primary waterbend valve |
| **Toph, the First Metalbender** | 3 | Earth (end-step) | **NEW — passive from turn after entry** |
| **Sokka, Tenacious Tactician** | 3 | Indirect earth | Lesson → Ally → Haru |
| **Appa, Steadfast Guardian** | 5 | Air (flash) + Ally engine | Replaces Glider Staff + Loyal Appa |
| Aang, Swift Savior | 2 | Air (flash) | Spell or creature target |
| Iroh, Grand Lotus | 6 | Indirect all Lessons | Flashback {1} |

---

## Section 7 — Probability of Simultaneous Four-Bend Turn

### Model A — Conservative (hand-only)

| Turn | Firebend | Earthbend | Waterbend (alt. K=6) | Waterbend v3 (K=7) | Airbend | All-4 alt. | All-4 v3 |
|------|----------|-----------|----------------------|-------------------|---------|------------|----------|
| 5 | 72% | 65% | 48% | **52%** | 62% | ~14% | **~15%** |
| 7 | 80% | 74% | 56% | **60%** | 68% | ~22% | **~24%** |

*Waterbend playability estimates account for Waterbender Ascension being easier to activate than raw hypergeometric "seen" suggests.*

### Model B — Optimistic (passive sources online)

| By Turn | Cumulative P(transform) v3 alt. (K=6) | v3 (K=7) |
|---------|-------------------------------------|----------|
| Turn 5 | ~23% | **~25%** |
| Turn 7 | **~63–69%** | **~66–72%** |
| Turn 9 | ~85–88% | **~87–90%** |

**Median transform turn:** Turn 6–7 (unchanged).

---

## Section 8 — Bottleneck Confirmation

| Type | v3 status | Mitigation |
|------|-----------|------------|
| **Waterbend** | **Primary bottleneck** (K=7, 57.4% seen T5) | Waterbender Ascension, Katara Hope, Spirit Water Revival |
| Firebend | Hardest to *activate* (combat) | Commander + Gift vs stax + Greaves/Boots |
| Earthbend | **Strongest** (K=10, 71.0% seen T5) | Toph FM, Ba Sing Se, Sokka chains |
| Airbend | Solid (K=9, 67.0% seen T5) | Dual flash (Swift Savior + Steadfast Appa) |

---

**Median transform turn:** Turn 6–7 (unchanged).

---

## Section 9 — v2 → v3 Transform Delta

| Out | In | Bending / Lesson impact |
|-----|-----|-------------------------|
| Scoured Barrens | Watery Grave | — |
| Dismal Backwater | Hallowed Fountain | — |
| Octopus Form | Generous Gift | −1 Lesson (11 remain) |
| Glider Staff | Return to Nature | −1 airbend |
| Shamanic Revelation | Toph, the First Metalbender | — |
| Katara, Bending Prodigy | Sokka, Tenacious Tactician | −1 waterbend |
| Appa, Loyal Sky Bison | Appa, Steadfast Guardian | 0 (upgrade) |

**Retained from v2:** Spirit Water Revival (not cut for Generous Gift).

| Type | v2 K | v3 K | Δ |
|------|------|------|---|
| Firebend | 8 | 8 | 0 |
| Earthbend | 9 | 10 | +1 |
| Waterbend | 8 | **7** | −1 |
| Airbend | 10 | 9 | −1 |
| Lessons | 12 | **11** | −1 |

---

## Section 10 — Octopus Form → Spirit Water Revival Swap

### What changed

| Cut | In deck | Notes |
|-----|---------|-------|
| **Octopus Form** (1 CMC Lesson) | **Spirit Water Revival** (3 CMC sorcery) | Not a 1-for-1 Lesson replacement |

**Generous Gift** occupies the **Octopus Form** slot from v2. **Spirit Water Revival** stays in the 99 instead of being cut for Gift (revised purchased-swap path).

### Spirit Water Revival vs Katara, Bending Prodigy

If restoring a waterbend source were the only goal, both raise K by +1 vs the alternate build. **Spirit Water Revival** was chosen over **Katara, Bending Prodigy**:

| Criterion | Spirit Water Revival | Katara, Bending Prodigy |
|-----------|---------------------|------------------------|
| Cast same turn drawn | **Yes** | No — needs prior deployment |
| Transform-turn timing | Main phase | Your end step only |
| Lesson type | **No** — does not fill graveyard for Gran-Gran | No |
| Ally synergy | None | Ally ETB chains with Sokka/Haru |

### Recommendation

**Spirit Water Revival** — better for same-turn transform activation and card selection (look at 6).

---

## Section 11 — Lesson Count Impact (12 → 11)

### Full Lesson inventory (v3)

**Instant — Lesson (7):** Airbending Lesson · Airbender's Reversal · Cycle of Renewal · Enter the Avatar State · Origin of Metalbending · Energybending · It'll Quench Ya!

**Sorcery — Lesson (4):** Waterbending Lesson · Earthbending Lesson · Shared Roots · Aang's Journey

**Removed:** Octopus Form (was the 8th instant-Lesson in v2)

**Not a Lesson:** Spirit Water Revival — does not count toward Gran-Gran, Lion-Turtle, or Hermitic Herbalist thresholds.

### What cares about Lesson count

| Card | Threshold | v3 impact |
|------|-----------|-----------|
| **Gran-Gran** | 3+ Lessons in graveyard | **Minor** — still reached by turn 4–6 via cast Lessons |
| **The Lion-Turtle** | 3+ Lessons in graveyard | **Minor** — same |
| **Hermitic Herbalist** | −{1} per Lesson in yard | **Minor** — linear; one fewer Lesson type |
| **Uncle Iroh** | Per Lesson cast | Unaffected |
| **Iroh, Grand Lotus** | Flashback per Lesson in yard | Unaffected once yard stocked |
| **Sokka** | Per noncreature spell | Unaffected — counters, Gift, etc. still trigger |

### Hypergeometric — Lessons seen

| Turn 5 (n=11) | K=12 (v2) | K=11 (v3) | Δ |
|---------------|-----------|-----------|---|
| P(≥1 Lesson seen) | 77.8% | **74.6%** | −3.2 pp |

**Gameplay read:** The 3-Lesson graveyard threshold is met by **casting** Lessons over early turns, not by drawing three at once. Losing Octopus Form (weakest Lesson — hexproof/+1 with no bend value) is an acceptable trade for Spirit Water Revival's waterbend and selection. **Enter the Avatar State** covers protection.

**To restore 12 Lessons:** Add **Firebending Lesson** (cut Return to Nature or Day of Black Sun).

---

## Section 12 — Remaining Recommendations

| Priority | Card | Addresses |
|----------|------|-----------|
| 1 | **Teferi's Ageless Insight** | Doubles all bending-trigger draws |
| 2 | **Solve the Equation** | Tutors any missing Lesson |
| 3 | **Relic of Progenitus** | Graveyard hate (still missing) |
| 4 | **Firebending Lesson** | Restore Lesson count to 12 + bending fuel |

Already in v3: Generous Gift, shock lands, Sokka, Steadfast Appa, Toph FM, Waterbender Ascension, Swift Savior, Spirit Water Revival.

---

## Appendix — Sample Calculations

### Waterbend K=6 vs K=7, Turn 5 (n=11)

```
K=6: P(X≥1) = 1 - C(93,11)/C(99,11) ≈ 51.6%
K=7: P(X≥1) = 1 - C(92,11)/C(99,11) ≈ 57.4%
Δ = +5.8 percentage points
```

### Earthbend K=10, Turn 5 (n=11)

```
P(X≥1) = 1 - C(89,11)/C(99,11) ≈ 71.0%
```

### Naive all-4, v3, Turn 7

```
0.690 × 0.773 × 0.639 × 0.734 ≈ 26.3%
```

---

## Cross-Links

- [aang-master-of-elements-v3.md](aang-master-of-elements-v3.md) — deck list
- [aang-master-of-elements-v3-analysis.md](aang-master-of-elements-v3-analysis.md) — full deck analysis
- [v2 transform probability](../aang-master-of-elements-v2/aang-master-of-elements-v2-transform-probability.md) — methodology baseline
- [purchased-cards swap analysis](../aang-master-of-elements-v2/aang-master-of-elements-v2-purchased-cards-swap-analysis.md) — v3 swap rationale

---

*Probabilities calculated with P(X≥1) = 1 − C(N−K, n)/C(N, n), N=99. v3: Octopus Form cut, Spirit Water Revival in, 11 Lessons, waterbend K=7.*
