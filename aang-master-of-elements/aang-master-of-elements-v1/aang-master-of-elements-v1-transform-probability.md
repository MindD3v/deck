# Aang, Master of Elements — Transform Probability Analysis

---

## Summary Verdict

| Question | Answer |
|----------|--------|
| How many bending sources exist per type? | Firebend: 10 · Earthbend: 12 · Waterbend: 8 · Airbend: 9 |
| Weakest bending type? | **Waterbend** (fewest sources) and **Firebend** (all sources require a creature to attack) |
| Most reliable bending type? | Earthbend (12 sources, most are cast-from-hand spells requiring no board state) |
| First realistic transform window? | **Turn 5** (Aang cast turn 4, attacks turn 5 with earthbend/waterbend/airbend spells in hand) |
| Probability of transforming by turn 5? | ~22–26% per-turn; ~26% cumulative |
| Probability of transforming by turn 7? | ~62–68% cumulative |
| Probability of transforming by turn 9? | ~78–84% cumulative |
| Critical bottleneck? | Firebend — attack-dependent; fully blocked by Ghostly Prison, Fog, or creature removal |
| Emergency valve? | **Fire Nation Palace** (grants firebending 4 to any creature for {2}{R}) and **Avatar Aang himself** (always the baseline firebender) |

---

## Section 1 — Bending Source Inventory

Reliability tiers:
- **Always-on** — activates from hand with no board state required (Lessons, sorceries)
- **Conditional** — requires specific permanents in play or untapped
- **Combat-locked** — requires a creature with the firebending keyword to attack and survive

### Firebend Sources (10 cards + commander)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Avatar Aang *(commander)* | 4 | Combat-locked | Firebending 2; always available; the baseline |
| Uncle Iroh | 3 | Combat-locked | Firebending 1; cheapest firebender in 99 |
| Fire Sages | 2 | Combat-locked | Firebending 1; cheapest attacker |
| Vindictive Warden | 3 | Combat-locked | Firebending 1; also pings opponents |
| Fire Lord Zuko | 3 | Combat-locked | Firebending X (scales with power) |
| Zuko, Exiled Prince | 4 | Combat-locked | Firebending 3; also casts spells for free |
| Sun Warriors | 4 | Combat-locked | Firebending X (number of creatures) |
| Firebender Ascension *(token)* | 2 | Conditional | Creates 2/2 with firebending 1 on ETB |
| The Legend of Roku | 4 | Conditional | Ch.I firebends a land; Avatar Roku (back) has firebending 4 |
| Fire Nation Palace *(land)* | 0 | Conditional | Grants firebending 4 to any creature for {2}{R} |

**Key constraint:** Every source except Fire Nation Palace requires a creature to attack. If the board is stalled, summoning-sick, or facing removal, firebend fails. The commander covers the base case — if Avatar Aang is in play and can attack, firebend is guaranteed.

---

### Earthbend Sources (12 cards + land)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Earthbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Earthbend 4; main Lesson for this type |
| Shared Roots *(sorcery/Lesson)* | 2 | Always-on | Earthbend 1 + ramp |
| Origin of Metalbending *(instant/Lesson)* | 2 | Always-on | Earthbend up to 2 lands; instant speed |
| Haru, Hidden Talent | 2 | Conditional | Earthbend 1 on each Ally ETB |
| Earth King's Lieutenant | 2 | Conditional | Earthbend 1 on Ally ETB |
| Toph, the Blind Bandit | 3 | Conditional | ETB earthbend 2 |
| Badgermole | 5 | Conditional | ETB earthbend 2 |
| Earthbender Ascension | 3 | Conditional | ETB earthbend 2; ongoing landfall counters |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |
| Bitter Work | 3 | Conditional | {T}: Earthbend 4; also draws on attacks |
| Ba Sing Se *(land)* | 0 | Conditional | Free earthbend 2 every time you tap it for mana |

**Earthbend is the most robust bending type.** Three sources are pure spells (Lessons/sorceries) that need no board setup. Ba Sing Se provides a free passive earthbend every turn once in play.

---

### Waterbend Sources (8 cards)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Waterbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Waterbend {2} or draw 3 |
| Crashing Wave *(sorcery)* | 2 | Always-on | Waterbend {X}, taps + stuns creatures |
| Spirit Water Revival *(sorcery)* | 3 | Always-on | Waterbend {6} + look at top 6 |
| Watery Grasp *(enchantment)* | 1 | Conditional | Sacrifice to waterbend {5} |
| North Pole Patrol | 3 | Conditional | Waterbend {3} on enter or untap |
| Katara, Bending Prodigy | 3 | Conditional | Waterbend {6} at your end step |
| Katara, Water Tribe's Hope | 5 | Conditional | Tap creatures/artifacts: waterbend {X} |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |

**Waterbend is the numerical weakest type** with only 8 sources. Three are always-on sorceries, but all three require mana investment (CMC 2–4). The conditional sources are strong but require board presence.

---

### Airbend Sources (9 cards)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Airbending Lesson *(instant/Lesson)* | 3 | Always-on | Airbend + draw; instant speed |
| Airbender's Reversal *(instant/Lesson)* | 2 | Always-on | Airbend or remove attacker + draw; instant speed |
| Cycle of Renewal *(instant/Lesson)* | 3 | Always-on | Airbend + sac land for 2 basics; instant speed |
| Enter the Avatar State *(instant/Lesson)* | 1 | Always-on | Gives hexproof + flying; airbend; 1 CMC |
| Airbender Ascension | 2 | Conditional | ETB airbend; free airbend at EOT after 4 quest counters |
| Glider Staff *(equipment)* | 3 | Conditional | ETB or equip airbends equipped creature |
| Aang, the Last Airbender | 4 | Conditional | ETB airbends opponent's permanent |
| Appa, Loyal Sky Bison | 6 | Conditional | ETB or attack airbends a creature |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |

**Airbend is well-covered at instant speed.** Four sources are instant-speed Lessons, meaning airbend can be triggered at the end of an opponent's turn or in response to a threat. This makes airbend the easiest to slip into a turn without consuming your main phase.

---

## Section 2 — Hypergeometric Probability Tables

### Formula

```
P(at least 1 source seen in n cards) = 1 - C(N-K, n) / C(N, n)

N = 99  (deck size, excluding commander)
K = number of sources for a given bending type
n = cards seen by turn T = 7 (opening hand) + (T - 1) draw steps
```

This calculates the probability that at least one card of a given type has appeared in your opening hand plus draw steps. It is an upper bound — a card "seen" is not always in hand (some will have been cast already), and not every in-hand card can be activated that same turn.

### Table 1 — P(≥1 source seen) by Turn

| Turn | Cards Seen (n) | Firebend K=10 | Earthbend K=12 | Waterbend K=8 | Airbend K=9 |
|------|----------------|---------------|----------------|---------------|-------------|
| 1 (open) | 7 | **54%** | **61%** | **46%** | **50%** |
| 3 | 9 | **63%** | **70%** | **55%** | **59%** |
| 4 | 10 | **67%** | **74%** | **59%** | **63%** |
| 5 | 11 | **71%** | **78%** | **62%** | **67%** |
| 6 | 12 | **74%** | **81%** | **66%** | **70%** |
| 7 | 13 | **77%** | **83%** | **69%** | **73%** |

*Calculated values. N=99, K as stated. Each cell = 1 − C(N−K, n)/C(N, n).*

### Table 2 — Naive P(all 4 seen simultaneously) by Turn

Multiplying the four probabilities above, assuming independence (upper bound only — correlations and mana constraints bring the real number lower):

| Turn | Naive All-4 Probability |
|------|------------------------|
| 4 | 0.67 × 0.74 × 0.59 × 0.63 = **~18%** |
| 5 | 0.71 × 0.78 × 0.62 × 0.67 = **~23%** |
| 6 | 0.74 × 0.81 × 0.66 × 0.70 = **~28%** |
| 7 | 0.77 × 0.83 × 0.69 × 0.73 = **~32%** |

These numbers represent "having seen at least one of each bending type" — not "being able to execute all four in one turn." The adjusted model in Section 6 accounts for playability.

---

## Section 3 — Firebend Bottleneck Analysis

### Why Firebend is Different

Every other bending type has at least three sources that are spells cast directly from hand — no board state required. Firebend has **zero** hand-cast sources. Every firebend trigger requires:

1. A creature with the **firebending N** keyword to already be in play
2. That creature to attack (declaring as attacker, not blocked or tapped)
3. That creature to survive long enough for the trigger to resolve

This is a three-part requirement vs. a one-part requirement for the other bending types.

### Firebend Failure Conditions

| Threat | Effect on Firebend |
|--------|--------------------|
| Ghostly Prison / Propaganda | No attack = no firebend |
| Fog / Darkness | Combat prevented; no attack trigger |
| Creature removal (before attack) | Removes the firebender |
| Creature removal (during attack, before trigger resolves) | Trigger still resolves — kill after declare attackers is fine |
| Board wipe on previous turn | No firebenders in play |
| Summoning sickness | New firebender can't attack until next turn |

### The Commander Safety Net

Avatar Aang has **firebending 2** and is the commander. He is always castable from the command zone and always provides the firebend trigger when he attacks. The firebend bottleneck reduces to:

> **P(firebend this turn) ≈ P(Aang is in play) × P(Aang can attack) + P(other firebender available)**

**P(Aang in play by turn 5):**
The deck runs 16 ramp sources (Sol Ring, Birds, Hermitic Herbalist, Barrels of Blasting Jelly, Farseek, Nature's Lore, Rampant Growth, Aang's Journey, etc.). Reaching 4 mana by turn 4 is highly probable. Estimating Aang is in play by turn 5 in ~70–80% of games.

**P(Aang can attack — no summoning sickness):**
Aang cast on turn 4, has summoning sickness, but is ready to attack on turn 5. Lightning Greaves (in deck) provides haste, accelerating the first attack to the same turn Aang is cast. P(Lightning Greaves seen by turn 5) = 5/99 ≈ 5% in opening hand + ~16% by turn 5 draw — roughly 20% of games have haste available.

**Effective firebend coverage:**
- ~75% of games: Aang in play and can attack on turn 5 (or has haste)
- Additional ~10–15%: other firebender (Uncle Iroh, Fire Sages, Firebender Ascension token) in play
- Emergency valve: Fire Nation Palace grants firebending 4 to any creature for {2}{R} — useful when no firebenders are in play

**Combined firebend availability by turn 5: ~80–85%** (rough estimate, better than the raw hypergeometric 71% because the commander counts separately)

---

## Section 4 — Turn-by-Turn Narrative Scenario

### The Ideal Transform Turn (Turn 5)

**Turns 1–3: Ramp**
- Turn 1: Sol Ring or Birds of Paradise or Barrels of Blasting Jelly
- Turn 2: Hermitic Herbalist or Great Divide Guide, or a ramp sorcery (Farseek/Nature's Lore)
- Turn 3: Second ramp piece or Haru, Hidden Talent + set up Ally board

Target: 4 mana available on turn 4.

**Turn 4: Deploy Aang**
- Cast Avatar Aang ({R}{G}{W}{U} = 4 mana). He has summoning sickness; cannot attack this turn.
- Optionally also deploy Uncle Iroh or Fire Sages if mana allows (both cost 2–3).
- Gran-Gran or Hermitic Herbalist active if 2+ Lessons already in hand.

**Turn 5: The Transform Window**
1. **Declare attack:** Aang attacks (firebending 2 triggers → draw 1) ✓ **Firebend**
2. **Main phase:** Cast Earthbending Lesson or Shared Roots or Origin of Metalbending → ✓ **Earthbend**
3. **Main phase:** Tap Katara, Water Tribe's Hope with team, or North Pole Patrol enters/untaps → ✓ **Waterbend**
4. **End of opponent's turn (or main phase 2):** Flash in Airbending Lesson or Airbender's Reversal → ✓ **Airbend**
- Aang transforms.

**Why turn 5 is the first realistic window and not turn 4:**
Aang can only attack the turn after he's cast (summoning sickness). The only way to transform on turn 4 is with Lightning Greaves giving him haste on cast, which requires Lightning Greaves already in play before Aang hits the battlefield.

**Turn 6: The High-Probability Window**
By turn 6, additional factors stack in your favor:
- 12 cards seen (one more draw, better probability)
- Gran-Gran likely online with 2+ Lessons in graveyard → Lessons cost {1} less
- Uncle Iroh in play → Lessons cost {1} less
- Ba Sing Se (if in play) provides free earthbend whenever tapped — that alone eliminates earthbend from the hand requirement
- Airbender Ascension (if in play and at 4 quest counters) provides free airbend at end step

**Turn 7+: Passive Sources Dominate**
At this point, if Airbender Ascension is active and Ba Sing Se is in play:
- Earthbend: covered passively (Ba Sing Se every mana tap)
- Airbend: covered passively (Airbender Ascension EOT trigger)
- Firebend: covered by Aang attacking
- Waterbend: only piece still requiring hand investment; a single Crashing Wave or Waterbending Lesson in hand completes the set

The transform becomes increasingly automatic as passive sources accumulate.

---

## Section 5 — Multi-Bend Efficiency Multipliers

Cards that cover more than one bending type in one turn, or that passively enable a bend without hand investment:

| Card | CMC | Bends Enabled | How |
|------|-----|---------------|-----|
| **Aang, at the Crossroads** | 5 | Waterbend OR Earthbend OR Airbend (choose on ETB) | Flexible gap-filler for whichever type is missing |
| **Ba Sing Se** *(land)* | 0 | Earthbend (free, every turn) | Taps for mana AND earthbends simultaneously |
| **Airbender Ascension** | 2 | Airbend (passive at EOT after 4 counters) | Once active, airbend is automatic every end step |
| **Earthbender Ascension** | 3 | Earthbend (ETB immediately) | Also ramps; eliminates earthbend hand dependency |
| **Firebender Ascension** | 2 | Firebend (via 2/2 token with firebending 1) | Creates an attacker immediately; covers firebend if Aang is removed |
| **North Pole Patrol** | 3 | Waterbend (on enter or untap) | Covers waterbend on the turn it enters; repeats every turn via untap |
| **Gran-Gran** | 1 | Cost reduction for all Lessons | Enables casting two Lessons in the same turn cheaply, covering two bend types at once |
| **The Legend of Roku** | 4 | Firebend (Ch.I + Avatar Roku) | Saga covers firebend across multiple turns; Roku is a 4/4 flying firebender |

**Most impactful single card for transform reliability: Aang, at the Crossroads**
At 5 CMC, it enters and immediately covers whichever of the three non-firebend types is missing from your hand. In a turn where you have Aang attacking (firebend), Ba Sing Se tapped (earthbend), and Aang at the Crossroads ETB choosing waterbend — that is three bends from two permanents. Only airbend needs a spell.

---

## Section 6 — Probability of Simultaneous Four-Bend Turn

### Key Insight: Passive Sources Decouple Hand Dependency

The hypergeometric table measures "cards seen." But the actual transform probability in a given turn depends on what is **active** — cards already in play that generate bends without additional hand investment. As the game progresses, passive sources accumulate and reduce the hand cards needed to complete all four.

### Model A — Conservative (Hand-Only)
Assume no passive sources in play. All four bends must come from hand casts or in-hand activatable cards this turn.

- Firebend: P(Aang in play and can attack) ≈ 70% by turn 5, rising to 80% by turn 7
- Earthbend: P(≥1 earthbend spell in hand and enough mana) ≈ 65% by turn 5
- Waterbend: P(≥1 waterbend available and activatable) ≈ 50% by turn 5
- Airbend: P(≥1 airbend Lesson in hand, any time this turn) ≈ 60% by turn 5

| Turn | Firebend | Earthbend | Waterbend | Airbend | All-4 (conservative) |
|------|----------|-----------|-----------|---------|----------------------|
| 5 | 70% | 65% | 50% | 60% | **~14%** per turn |
| 6 | 75% | 70% | 55% | 65% | **~19%** per turn |
| 7 | 80% | 75% | 60% | 68% | **~24%** per turn |

### Model B — Optimistic (Counting Passive Sources)
Accounting for Ba Sing Se, Airbender Ascension, Firebender Ascension token, and North Pole Patrol providing bends without hand investment:

- Ba Sing Se in play by turn 5: ~30% of games → free earthbend
- Airbender Ascension active by turn 6: ~15% of games → free airbend at EOT
- North Pole Patrol in play: ~25% by turn 5 → free waterbend on untap
- Aang as baseline firebender: ~75–80%

When at least one passive source is online per missing type, the per-turn probability rises meaningfully:

| Turn | All-4 (optimistic) | Notes |
|------|-------------------|-------|
| 5 | **~22–26%** | Aang firebends; 1 Lesson each for earth/water/air |
| 6 | **~30–36%** | Gran-Gran + Iroh reduce Lesson costs |
| 7 | **~40–48%** | Passive Ascensions reducing hand requirement |
| 8+ | **~50–60%** | Multiple passives likely active |

### Cumulative Probability of Transform by Turn N
Using the optimistic per-turn probability and summing across turns 5, 6, 7…:

```
P(transform by turn N) = 1 - P(failed on all turns 5 through N)
```

Note: per-turn probability increases each turn as more permanents are in play.

| By Turn | Cumulative P(transformed) |
|---------|--------------------------|
| Turn 5 | ~22–26% |
| Turn 6 | ~42–50% |
| Turn 7 | ~62–68% |
| Turn 8 | ~73–78% |
| Turn 9 | ~80–85% |

**Median transform turn: Turn 6–7** in most games. This aligns with the deck's estimated goldfish speed of "Turn 7–9 for first flip" from the deck analysis (which uses a more conservative model accounting for mana screw, opponent interaction, and suboptimal draws).

---

## Section 7 — Bottleneck Confirmation & Waterbend as Co-Bottleneck

The probability table confirms two weak points, not one:

### Firebend is the hardest to *activate*
Even with 10 sources, firebend requires attack. Its activation condition is uniquely fragile — opponents can prevent it entirely with non-damage-based stax or removal timed to your declare-attackers step.

**However**, the commander being a firebender is the most important factor in mitigating this. Aang himself firebends 2 on attack. As long as he's in play and no attack-prevention is active, firebend is covered.

### Waterbend has the fewest sources
With only 8 sources (K=8), waterbend produces the lowest "seen" probability at every turn in Table 1. By turn 7 only 69% of games have seen a waterbend source. Three of the eight sources are always-on sorceries but they require 2–6 mana to activate the waterbend cost. In a mana-tight turn where you're also spending on Earthbending Lesson and Airbending Lesson, there may not be spare mana for Crashing Wave's waterbend payment.

**Recommended priority:** Adding one more always-on low-mana waterbend source raises K from 8 to 9, pushing the per-turn probability from 62% to 67% (turn 5) and closing the gap between waterbend and airbend.

### Earthbend and Airbend are the reliable ones
Both have the highest source counts (12 and 9) and most sources are instant-speed or sorcery-speed spells cast from hand. By turn 7 both have 80%+ probability of being seen. Earthbend in particular is robust — Ba Sing Se alone covers it passively every turn it's in play.

---

## Section 8 — Recommendations to Improve Transform Probability

Ranked by impact on closing the waterbend and firebend gaps:

| Priority | Card | Addresses | Estimated Cost | Notes |
|----------|------|-----------|---------------|-------|
| 1 | **Waterbender Ascension** (70% EDHRec) | Waterbend (passive) | ~$3 | Ongoing waterbend draw engine; covers waterbend at EOT without hand investment — mirrors what Airbender Ascension does for airbend |
| 2 | **Fire Nation Palace** *(already in deck)* | Firebend (always available) | In deck | Keep this; do not cut it; the only non-creature firebend safety valve |
| 3 | **Solve the Equation** | Tutor for any Lesson | ~$1 | Finds whichever Lesson is missing; effectively converts to +12 sources for the relevant type |
| 4 | **Worldly Tutor** | Tutor for creatures | ~$4 | Finds Haru, Katara, North Pole Patrol — whichever creature-based bend is missing |
| 5 | **Redirect Lightning** (49% EDHRec) | Firebend (instant-speed backup) | ~$1 | Instant-speed firebend trigger that does not require attacking; covers the attack-prevention problem |
| 6 | **Aang, Swift Savior** (78% EDHRec) | Accelerates overall engine | ~$4 | Most played non-commander Avatar card; accelerates every bending trigger |

### Single Highest-Impact Swap
Replace **Fated Firepower** (situational firebend payoff that adds no new bending trigger) with **Waterbender Ascension**:
- Fated Firepower does not generate a firebend — it only amplifies firebend damage after you already have it
- Waterbender Ascension adds a brand-new passive waterbend source, raising K from 8 to 9 and giving the waterbend type the same passive-source coverage that earthbend (Ba Sing Se) and airbend (Airbender Ascension) already enjoy
- This single swap is estimated to improve the cumulative transform probability by ~3–5 percentage points across all turns

---

## Appendix — Probability Calculation Reference

### Hypergeometric Formula

```
P(X ≥ 1 | N, K, n) = 1 - C(N-K, n) / C(N, n)

where:
  N = population size (99 cards, excluding commander)
  K = number of "success" cards (bending sources of that type)
  n = number of draws (7 + draw steps taken)
  C(a, b) = a! / (b! × (a-b)!)  — binomial coefficient
```

### Expansion for P(X = 0):

```
C(N-K, n) / C(N, n) = ∏(i=0 to n-1) [(N-K-i) / (N-i)]
```

### Sample Calculation — Waterbend (K=8) on Turn 5 (n=11):

```
P(X=0) = (91/99) × (90/98) × (89/97) × (88/96) × (87/95) × (86/94)
       × (85/93) × (84/92) × (83/91) × (82/90) × (81/89)
       ≈ 0.919 × 0.918 × 0.918 × 0.917 × 0.916 × 0.915
       × 0.914 × 0.913 × 0.912 × 0.911 × 0.910
       ≈ 0.376

P(X ≥ 1) = 1 - 0.376 = 0.624 ≈ 62%
```
