# Aang, Master of Elements v2 — Transform Probability Analysis

Deck list: [aang-master-of-elements-v2.md](aang-master-of-elements-v2.md). Prior version: [v1 transform analysis](../aang-master-of-elements-v1/aang-master-of-elements-v1-transform-probability.md).

---

## Summary Verdict

| Question | Answer |
|----------|--------|
| How many bending sources exist per type? | Firebend: 8 · Earthbend: 9 · Waterbend: 8 · Airbend: 10 |
| Weakest bending type (raw count)? | **Earthbend** (9 sources, down from 12 in v1) |
| Hardest bending type to *activate*? | **Firebend** — still zero hand-cast sources; every trigger requires a creature to attack |
| Most reliable bending type? | **Airbend** (10 sources, four always-on including Avatar's Wrath; flash options via Swift Savior) |
| First realistic transform window? | **Turn 5** (Aang cast turn 4, attacks turn 5 with earth/water/air spells or creatures in hand) |
| Probability of transforming by turn 5? | ~25% per-turn; ~25% cumulative (optimistic model) |
| Probability of transforming by turn 7? | ~65–71% cumulative (optimistic); ~49% (conservative) |
| Probability of transforming by turn 9? | ~85–91% cumulative (optimistic) |
| Critical bottleneck? | Firebend — attack-dependent; blocked by Ghostly Prison, Fog, or removal |
| Emergency valves? | **Fire Nation Palace** (grants firebending 4 for {2}{R}) · **Avatar Aang** (always the baseline firebender) · **Waterbender Ascension** (waterbend {4} without a creature line) |
| v2 vs v1 net effect? | **Modest improvement** — lower earth/fire K offset by Waterbender Ascension, Aang Swift Savior, better ramp, and Boots/Greaves protection |

---

## Section 1 — Bending Source Inventory

Reliability tiers:
- **Always-on** — activates from hand with no board state required (Lessons, sorceries)
- **Conditional** — requires specific permanents in play or untapped
- **Combat-locked** — requires a creature with the firebending keyword to attack and survive

*Note on counting:* K values below count cards in the 99-card main deck only (commander excluded from hypergeometric N=99). **Enter the Avatar State** is excluded from airbend counts — it grants hexproof and flying but does not airbend per oracle text (the v1 transform doc incorrectly listed it).

### Firebend Sources (8 cards + commander)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Avatar Aang *(commander)* | 4 | Combat-locked | Firebending 2; always available; the baseline |
| Uncle Iroh | 3 | Combat-locked | Firebending 1; cheapest firebender in 99 |
| Iroh, Grand Lotus | 6 | Combat-locked | Firebending 2; also Lesson flashback {1} |
| Fire Lord Zuko | 3 | Combat-locked | Firebending X (scales with power) |
| Zuko, Exiled Prince | 4 | Combat-locked | Firebending 3; also casts spells for free |
| Sun Warriors | 4 | Combat-locked | Firebending X (number of creatures) |
| Firebender Ascension *(token)* | 2 | Conditional | Creates 2/2 with firebending 1 on ETB |
| The Legend of Roku | 4 | Conditional | Ch.I firebends a land; Avatar Roku (back) has firebending 4 |
| Fire Nation Palace *(land)* | 0 | Conditional | Grants firebending 4 to any creature for {2}{R} |

**v2 change:** Vindictive Warden cut (−1 firebender). Iroh, Grand Lotus remains as a stronger but higher-CMC backup. K drops from 10 → 8 in the 99.

**Key constraint:** Every source except Fire Nation Palace requires a creature to attack. If the board is stalled, summoning-sick, or facing removal, firebend fails. The commander covers the base case — if Avatar Aang is in play and can attack, firebend is guaranteed.

---

### Earthbend Sources (9 cards)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Earthbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Earthbend 4; main Lesson for this type |
| Shared Roots *(sorcery/Lesson)* | 2 | Always-on | Earthbend 1 + ramp |
| Origin of Metalbending *(instant/Lesson)* | 2 | Always-on | Earthbend up to 2 lands; instant speed |
| Haru, Hidden Talent | 2 | Conditional | Earthbend 1 on each Ally ETB |
| Earth King's Lieutenant | 2 | Conditional | Earthbend 1 on Ally ETB |
| Toph, the Blind Bandit | 3 | Conditional | ETB earthbend 2 |
| Earthbender Ascension | 3 | Conditional | ETB earthbend 2; ongoing landfall counters |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |
| Ba Sing Se *(land)* | 0 | Conditional | Free earthbend 2 every time you tap it for mana |

**v2 change:** Badgermole and Bitter Work cut (−2 earthbend sources). K drops from 12 → 9. Three always-on Lesson spells remain; Ba Sing Se still provides passive earthbend every turn it's tapped.

**Earthbend is no longer the numerical leader** — it falls behind airbend and ties waterbend/firebend on raw count, though the three hand-cast Lessons still make it easy to activate once drawn.

---

### Waterbend Sources (8 cards)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Waterbending Lesson *(sorcery/Lesson)* | 4 | Always-on | Waterbend {2} or draw 3 |
| Crashing Wave *(sorcery)* | 2 | Always-on | Waterbend {X}, taps + stuns creatures |
| Spirit Water Revival *(sorcery)* | 3 | Always-on | Waterbend {6} + look at top 6 |
| North Pole Patrol | 3 | Conditional | Waterbend {3} on enter or untap |
| Katara, Bending Prodigy | 3 | Conditional | Waterbend {6} at your end step |
| Katara, Water Tribe's Hope | 5 | Conditional | Tap creatures/artifacts: waterbend {X} |
| Waterbender Ascension | 3 | Conditional | Waterbend {4} for unblockable team; draw engine at 4+ quest counters |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |

*Optional 9th source:* **Yue, the Moon Spirit** — Waterbend {5} to cast a noncreature spell for free. High cost and situational on transform turns; omitted from K=8 hypergeometric tables (including Yue raises K to 9 and P≥1 at turn 5 from 62.5% to 67.0%).

**v2 change:** Watery Grasp cut; **Waterbender Ascension** added. Raw K stays at 8, but **playability improves** — Waterbender Ascension's waterbend {4} is cheaper and does not require sacrificing an aura. This was the v1 transform doc's #1 recommended add and is now in the deck.

---

### Airbend Sources (10 cards)

| Card | CMC | Tier | Notes |
|------|-----|------|-------|
| Airbending Lesson *(instant/Lesson)* | 3 | Always-on | Airbend + draw; instant speed |
| Airbender's Reversal *(instant/Lesson)* | 2 | Always-on | Airbend or remove attacker + draw; instant speed |
| Cycle of Renewal *(instant/Lesson)* | 3 | Always-on | Airbend + sac land for 2 basics; instant speed |
| Avatar's Wrath *(sorcery)* | 4 | Always-on | Mass airbend (one-sided wipe); usually not optimal transform line |
| Aang, Swift Savior | 2 | Conditional | Flash; ETB airbends creature **or spell**; flying Ally |
| Airbender Ascension | 2 | Conditional | ETB airbend; free airbend at EOT after 4 quest counters |
| Glider Staff *(equipment)* | 3 | Conditional | ETB or equip airbends equipped creature |
| Aang, the Last Airbender | 4 | Conditional | ETB airbends opponent's permanent |
| Appa, Loyal Sky Bison | 6 | Conditional | ETB or attack airbends a creature |
| Aang, at the Crossroads | 5 | Conditional | ETB choose waterbend/earthbend/airbend |

**v2 change:** Aang, Swift Savior and Avatar's Wrath added (+2). Enter the Avatar State removed from airbend count (was incorrectly counted in v1). K rises from 9 → 10.

**Airbend is now the best-covered type** at instant speed. Four always-on spells plus flash **Aang, Swift Savior** mean airbend can be slipped into almost any turn without consuming the main phase.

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

### Table 1 — P(≥1 source seen) by Turn (v2)

| Turn | Cards Seen (n) | Firebend K=8 | Earthbend K=9 | Waterbend K=8 | Airbend K=10 |
|------|----------------|--------------|---------------|---------------|--------------|
| 1 (open) | 7 | **46%** | **50%** | **46%** | **54%** |
| 3 | 9 | **55%** | **59%** | **55%** | **63%** |
| 4 | 10 | **59%** | **63%** | **59%** | **67%** |
| 5 | 11 | **62%** | **67%** | **62%** | **71%** |
| 6 | 12 | **66%** | **70%** | **66%** | **74%** |
| 7 | 13 | **69%** | **73%** | **69%** | **77%** |

*Calculated values. N=99, K as stated. Each cell = 1 − C(N−K, n)/C(N, n).*

### Table 1b — v1 vs v2 Comparison (Turn 5 and Turn 7)

| Type | v1 K | v2 K | Turn 5 v1 | Turn 5 v2 | Turn 7 v1 | Turn 7 v2 |
|------|------|------|-----------|-----------|-----------|-----------|
| Firebend | 10 | 8 | 71% | **62%** | 77% | **69%** |
| Earthbend | 12 | 9 | 78% | **67%** | 83% | **73%** |
| Waterbend | 8 | 8 | 62% | **62%** | 69% | **69%** |
| Airbend | 9 | 10 | 67% | **71%** | 73% | **77%** |

Raw "seen" probability drops for fire and earth, rises for air, holds flat for water. Playability adjustments in Sections 3 and 6 partially offset the earth/fire decline.

### Table 2 — Naive P(all 4 seen simultaneously) by Turn

Multiplying the four v2 probabilities above, assuming independence (upper bound only — correlations and mana constraints bring the real number lower):

| Turn | Naive All-4 Probability |
|------|--------------------------|
| 4 | 0.59 × 0.63 × 0.59 × 0.67 = **~15%** |
| 5 | 0.62 × 0.67 × 0.62 × 0.71 = **~19%** |
| 6 | 0.66 × 0.70 × 0.66 × 0.74 = **~23%** |
| 7 | 0.69 × 0.73 × 0.69 × 0.77 = **~27%** |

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

**P(Aang in play by turn 5) — v2 upgrade:**
The deck runs **17 ramp sources** (Sol Ring, Arcane Signet, Chromatic Lantern, Birds, Hermitic Herbalist, Barrels of Blasting Jelly, Farseek, Nature's Lore, Rampant Growth, Aang's Journey, Shared Roots, Great Divide Guide, Wayfarer's Bauble, Exotic Orchard, Path of Ancestry, Cascading Cataracts, The Lion-Turtle). Reaching 4 mana by turn 4 is more reliable than v1. Estimating Aang is in play by turn 5 in **~78–85%** of games (up from ~70–80% in v1).

**P(Aang can attack — no summoning sickness):**
Aang cast on turn 4 has summoning sickness but is ready to attack on turn 5. **Lightning Greaves** provides haste on cast; **Swiftfoot Boots** (new in v2) provides a second haste + hexproof slot. P(either equipment seen and equipped by turn 5) ≈ **25–30%** of games (up from ~20% with Greaves alone).

**Effective firebend coverage:**
- ~78–85% of games: Aang in play and can attack on turn 5 (or has haste)
- Additional ~8–12%: other firebender (Uncle Iroh, Firebender Ascension token) in play
- Emergency valve: Fire Nation Palace grants firebending 4 to any creature for {2}{R}
- Late-game backup: Iroh, Grand Lotus (firebending 2) when the 6-mana slot is available

**Combined firebend availability by turn 5: ~82–88%** (commander safety net still dominates raw hypergeometric 62%)

---

## Section 4 — Turn-by-Turn Narrative Scenario

### The Ideal Transform Turn (Turn 5)

**Turns 1–3: Ramp and draw**
- Turn 1: Sol Ring, Arcane Signet, Birds of Paradise, Barrels of Blasting Jelly, or Mystic Remora
- Turn 2: Hermitic Herbalist, Great Divide Guide, or a ramp sorcery (Farseek/Nature's Lore)
- Turn 3: Second ramp piece, Chromatic Lantern, or Haru + Ally setup

Target: 4 mana available on turn 4. v2's extra Signet/Lantern/Orchard/Path/Cataracts make this line more consistent than v1.

**Turn 4: Deploy Aang**
- Cast Avatar Aang ({R}{G}{W}{U} = 4 mana). He has summoning sickness; cannot attack this turn.
- Optionally deploy Uncle Iroh or equip Lightning Greaves / Swiftfoot Boots if already in play.
- Gran-Gran or Hermitic Herbalist active if 2+ Lessons already in hand.

**Turn 5: The Transform Window**
1. **Declare attack:** Aang attacks (firebending 2 triggers → draw 1) ✓ **Firebend**
2. **Main phase:** Cast Earthbending Lesson or Shared Roots or Origin of Metalbending → ✓ **Earthbend**
3. **Main phase:** Tap Katara, Water Tribe's Hope with the team, activate Waterbender Ascension, or North Pole Patrol enters/untaps → ✓ **Waterbend**
4. **End of opponent's turn (or main phase 2):** Flash **Airbending Lesson** or **Aang, Swift Savior** → ✓ **Airbend**
- Aang transforms.

**Why turn 5 is the first realistic window and not turn 4:**
Aang can only attack the turn after he's cast (summoning sickness). The only way to transform on turn 4 is with Lightning Greaves or Swiftfoot Boots giving him haste on cast.

**Turn 6: The High-Probability Window**
By turn 6, additional factors stack in your favor:
- 12 cards seen (one more draw, better probability)
- Gran-Gran likely online with 2+ Lessons in graveyard → Lessons cost {1} less
- Uncle Iroh in play → Lessons cost {1} less
- **Iroh, Grand Lotus** online → Lessons in graveyard have flashback {1}
- Ba Sing Se (if in play) provides free earthbend whenever tapped
- Airbender Ascension (if at 4 quest counters) provides free airbend at end step
- Waterbender Ascension (if in play) provides waterbend {4} without Katara

**Turn 7+: Passive Sources Dominate**
At this point, if Airbender Ascension is active, Ba Sing Se is in play, and Waterbender Ascension is online:
- Earthbend: covered passively (Ba Sing Se every mana tap)
- Airbend: covered passively (Airbender Ascension EOT trigger)
- Firebend: covered by Aang attacking
- Waterbend: Waterbender Ascension {4} or North Pole Patrol untap

The transform becomes increasingly automatic as passive sources accumulate. **Iroh Grand Lotus flashback** lets you replay Lessons from the graveyard for {1}, effectively giving second chances on whichever bend type you missed in hand.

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
| **Waterbender Ascension** | 3 | Waterbend ({4} activated) | **NEW in v2** — on-demand waterbend without creature tap line |
| **North Pole Patrol** | 3 | Waterbend (on enter or untap) | Covers waterbend on the turn it enters; repeats every turn via untap |
| **Gran-Gran** | 1 | Cost reduction for all Lessons | Enables casting two Lessons in the same turn cheaply |
| **The Legend of Roku** | 4 | Firebend (Ch.I + Avatar Roku) | Saga covers firebend across multiple turns; Roku is a 4/4 flying firebender |
| **Aang, Swift Savior** | 2 | Airbend (flash ETB) | **NEW in v2** — airbends creature or spell on stack; best instant-speed gap-filler |
| **Iroh, Grand Lotus** | 6 | Indirect (Lesson flashback {1}) | Recycles earth/water/air Lessons from yard; multi-bend over multiple casts |
| **Avatar's Wrath** | 4 | Airbend (mass) | **NEW in v2** — counts as airbend but usually saved for board control, not transform |

**Most impactful v2 addition for transform reliability: Waterbender Ascension + Aang, Swift Savior**
Waterbender Ascension closes the waterbend playability gap v1 identified. Swift Savior adds a second flash airbend that can target spells on the stack — harder for opponents to play around than Airbending Lesson alone.

---

## Section 6 — Probability of Simultaneous Four-Bend Turn

### Key Insight: Passive Sources Decouple Hand Dependency

The hypergeometric table measures "cards seen." But the actual transform probability in a given turn depends on what is **active** — cards already in play that generate bends without additional hand investment. v2 adds Waterbender Ascension to the passive pool and improves commander deployment speed.

### Model A — Conservative (Hand-Only)
Assume no passive sources in play. All four bends must come from hand casts or in-hand activatable cards this turn.

- Firebend: P(Aang in play and can attack) ≈ 72% by turn 5, rising to 82% by turn 7 (v2 ramp/protection boost)
- Earthbend: P(≥1 earthbend spell in hand and enough mana) ≈ 58% by turn 5 (down from 65% due to K=9)
- Waterbend: P(≥1 waterbend available and activatable) ≈ 54% by turn 5 (up from 50% — Waterbender Ascension easier than Watery Grasp)
- Airbend: P(≥1 airbend source in hand, any time this turn) ≈ 65% by turn 5 (up from 60%)

| Turn | Firebend | Earthbend | Waterbend | Airbend | All-4 (conservative) |
|------|----------|-----------|-----------|---------|----------------------|
| 5 | 72% | 58% | 54% | 65% | **~15%** per turn |
| 6 | 76% | 63% | 58% | 68% | **~20%** per turn |
| 7 | 80% | 67% | 62% | 72% | **~25%** per turn |

### Model B — Optimistic (Counting Passive Sources)
Accounting for Ba Sing Se, Airbender Ascension, Waterbender Ascension, Firebender Ascension token, North Pole Patrol, and commander firebend:

- Ba Sing Se in play by turn 5: ~30% of games → free earthbend
- Airbender Ascension active by turn 6: ~15% of games → free airbend at EOT
- Waterbender Ascension in play by turn 6: ~20% of games → waterbend {4} on demand (**new**)
- North Pole Patrol in play: ~25% by turn 5 → free waterbend on untap
- Aang as baseline firebender: ~80–85%

When at least one passive source is online per missing type, the per-turn probability rises meaningfully:

| Turn | All-4 (optimistic) | Notes |
|------|-------------------|-------|
| 5 | **~25%** | Aang firebends; 1 Lesson each for earth/water/air; Swift Savior as airbend backup |
| 6 | **~33%** | Gran-Gran + Iroh reduce Lesson costs; Iroh GL flashback online |
| 7 | **~43%** | Multiple Ascensions reducing hand requirement |
| 8+ | **~52–58%** | Passive sources likely active across types |

### Cumulative Probability of Transform by Turn N
Using the optimistic per-turn probability and summing across turns 5, 6, 7…:

```
P(transform by turn N) = 1 - P(failed on all turns 5 through N)
```

Note: per-turn probability increases each turn as more permanents are in play.

| By Turn | Cumulative P(transformed) — v2 | v1 (reference) |
|---------|-------------------------------|----------------|
| Turn 5 | **~25%** | ~22–26% |
| Turn 6 | **~50%** | ~42–50% |
| Turn 7 | **~65–71%** | ~62–68% |
| Turn 8 | **~82–86%** | ~73–78% |
| Turn 9 | **~88–91%** | ~80–85% |

**Median transform turn: Turn 6–7** in most games — unchanged from v1, but v2 reaches higher cumulative probability by turn 7–9 due to Waterbender Ascension, Swift Savior, and improved mana/protection.

---

## Section 7 — Bottleneck Confirmation

The probability model confirms three weak points, with shifts from v1:

### Firebend is still the hardest to *activate*
Even with 8 sources, firebend requires attack. Its activation condition is uniquely fragile — opponents can prevent it entirely with non-damage-based stax or removal timed to your declare-attackers step.

**However**, the commander being a firebender is the most important mitigating factor. Aang himself firebends 2 on attack. Greaves + Boots (v2) improve the odds he attacks successfully. As long as he's in play and no attack-prevention is active, firebend is covered.

### Waterbend co-bottleneck is partially addressed
Raw K=8 is unchanged, but **Waterbender Ascension** gives v2 the passive waterbend source v1 lacked. The waterbend {4} ability is more accessible than the cut Watery Grasp (sacrifice for {5}). Katara, Water Tribe's Hope and North Pole Patrol remain the primary high-efficiency lines.

### Earthbend is the new numerical weak point
With K=9 (down from 12), earthbend has the lowest "seen" probability at every turn in Table 1. Badgermole and Bitter Work were cut for Waterbender Ascension and Mystic Remora. Three always-on Lesson spells and Ba Sing Se still provide strong activation once drawn, but the hypergeometric gap vs. v1 is real (−11 pp at turn 5).

### Airbend is now the reliable one
K=10 with four always-on sources (including Avatar's Wrath) and flash **Aang, Swift Savior**. By turn 7, 77% of games have seen an airbend source — the highest of any type in v2.

---

## Section 8 — Recommendations to Improve Transform Probability

Several v1 recommendations are **already implemented in v2**:

| v1 Recommendation | v2 Status |
|-------------------|-----------|
| Waterbender Ascension | ✓ In deck |
| Aang, Swift Savior | ✓ In deck |
| Fire Nation Palace | ✓ Kept |
| Arcane Signet / Chromatic Lantern | ✓ In deck |
| Swiftfoot Boots | ✓ In deck |

**Remaining upgrades ranked by transform impact:**

| Priority | Card | Addresses | Estimated Cost | Notes |
|----------|------|-----------|---------------|-------|
| 1 | **Solve the Equation** | Tutor for any Lesson | ~$1 | Finds whichever Lesson type is missing; effectively +3 sources per type when needed |
| 2 | **Generous Gift** | Firebend blockers | ~$1 | Removes Propaganda/Ghostly Prison — doesn't add a bend but unblocks firebend |
| 3 | **Redirect Lightning** | Firebend (instant-speed backup) | ~$1 | Instant-speed firebend trigger that does not require attacking |
| 4 | **Teferi's Ageless Insight** | All bending draws | ~$3 | Doubles every bending-trigger draw; accelerates finding missing pieces |
| 5 | **Bitter Work** or **Badgermole** | Earthbend (recover K) | ~$1 | Re-add a low-CMC earthbend source if playtesting shows earth as the recurring gap |

### Single Highest-Impact Swap (if earthbend remains the gap)
Replace **Spirit Water Revival** (slow waterbend {6}, redundant with Waterbending Lesson) with **Bitter Work** ({T}: Earthbend 4):
- Spirit Water Revival's waterbend {6} is expensive on transform turns where mana is tight
- Bitter Work restores a repeatable earthbend source and raises earthbend K from 9 → 10
- Estimated improvement: +4–5 pp on earthbend "seen" at turn 5; +2–3 pp on cumulative transform by turn 7

---

## Section 9 — v1 → v2 Transform Delta

Full changelog from [aang-master-of-elements-v2-analysis.md](aang-master-of-elements-v2-analysis.md):

| Out | In | Bending impact |
|-----|-----|----------------|
| Vindictive Warden | Swords to Plowshares | −1 firebend |
| Badgermole | Waterbender Ascension | −1 earthbend, +1 waterbend (much better playability) |
| Bitter Work | Mystic Remora | −1 earthbend |
| Watery Grasp | Avatar's Wrath | −1 waterbend, +1 airbend |
| Fated Firepower | Aang, Swift Savior | +1 airbend |
| Waterbending Scroll | Arcane Signet | No direct bend; faster Aang |
| Bender's Waterskin | Chromatic Lantern | No direct bend; better fixing |
| Honest Work | Swiftfoot Boots | No direct bend; commander attacks more reliably |
| Jasmine Dragon Tea Shop | Exotic Orchard | No direct bend; faster Aang |
| Omashu City | Path of Ancestry | No direct bend; scry on Ally casts |
| Serpent's Pass | Cascading Cataracts | No direct bend; five-color burst post-flip |
| Fire Sages *(if in older v1 lists)* | Iroh, Grand Lotus *(already in current v1)* | Net stronger firebender but higher CMC |

**Net bending source delta (99-card deck):**

| Type | v1 K | v2 K | Δ |
|------|------|------|---|
| Firebend | 10 | 8 | −2 |
| Earthbend | 12 | 9 | −3 |
| Waterbend | 8 | 8 | 0 (playability ↑) |
| Airbend | 9 | 10 | +1 |

**Net transform reliability:** Despite lower raw fire/earth K, v2's cumulative transform probability by turn 7 improves by roughly **+4–6 percentage points** (optimistic model) because Waterbender Ascension, Swift Savior, extra ramp, and Boots address the activation gaps v1's hypergeometric model could not capture.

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

### Sample Calculation — Earthbend (K=9) on Turn 5 (n=11):

```
P(X=0) = (90/99) × (89/98) × (88/97) × (87/96) × (86/95) × (85/94)
       × (84/93) × (83/92) × (82/91) × (81/90) × (80/89)
       ≈ 0.909 × 0.908 × 0.907 × 0.906 × 0.905 × 0.904
       × 0.903 × 0.902 × 0.901 × 0.900 × 0.899
       ≈ 0.330

P(X ≥ 1) = 1 - 0.330 = 0.670 ≈ 67%
```

### Sample Calculation — Airbend (K=10) on Turn 5 (n=11):

```
P(X=0) = (89/99) × (88/98) × ... × (79/89) ≈ 0.290

P(X ≥ 1) = 1 - 0.290 ≈ 71%
```
