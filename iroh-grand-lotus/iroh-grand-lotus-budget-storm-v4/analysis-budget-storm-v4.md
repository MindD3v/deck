# Deck Analysis: Iroh, Grand Lotus — Budget Storm V4

**Framework**: Temur (URG) Spell-slinger, Storm substyle | [deck-analysis-temur-spell-slinger.md](../../deck-analysis/deck-analysis-temur-spell-slinger.md) layered on [deck-analysis-spell-slinger.md](../../deck-analysis/deck-analysis-spell-slinger.md)
**Deck**: [iroh-grand-lotus-deck-budget-storm-v4.md](iroh-grand-lotus-deck-budget-storm-v4.md)
**Date**: 2026-07-20

---

## 1. Executive Summary

**Primary substyle**: Storm (Temur), with a **Lesson sub-engine** and a **green land-ramp splash**
**Secondary**: Proactive copy/value (Dualcaster + Veyran + Twinflame)
**Viability Rating**: Structurally complete and internally coherent — a functional mid-power storm deck whose remaining gaps are consistency refinements, not missing pillars.

This budget-storm-v4 list is the most complete Iroh build to date. Unlike the earlier `storm-v4` version, this one **already incorporates the previous analysis's top recommendations**: Past in Flames (third recursion layer), Faithless Looting, Expressive Iteration, Rite of Flame, and Gamble are all present. All four storm-package components are assembled, and the deck has a realistic go-off around turn 5–7.

The commander is the engine: Iroh gives every non-Lesson instant/sorcery in the graveyard flashback at mana cost, and Lessons flashback for {1}, during your turn. That turns the graveyard into a second hand and makes **graveyard velocity a first-class resource** (see Section 6). The list feeds that yard organically through cantrips, four loot/discard effects, and natural casting.

**Key strengths**:
- Full storm package: mana engine (5–6 rituals + Storm-Kiln + 3 cost reducers), draw engine (Archmage Emeritus × Veyran), recursion (Iroh + Past in Flames + Underworld Breach), and finisher (Aetherflux Reservoir + Grapeshot + Brain Freeze).
- Dualcaster Mage + Twinflame infinite combo with any magecraft damage payoff on board.
- Strong three-color fixing that also feeds green ramp; Iroh is castable on curve.
- Excellent anti-hate answers thanks to green (Nature's Claim, Beast Within, Abandon Attachments).

**Key weaknesses**:
- **Cantrips at 6–7 vs the 10–15 storm target** — the early chain (before Iroh/Archmage take over) is the thinnest link.
- **Spell tutors at 2 vs 4–8** — go-off consistency leans on natural draws.
- **35 lands** is 1 above the storm ceiling (31–34); average CMC ~2.27 is above the ≤2.0 storm ideal.
- Recursion at 3 repeatable pieces sits just under the 4–6 target (acceptable because Iroh is always-on).

---

## 2. Detailed Breakdown vs Temur Quick-Reference (Storm column)

Deck composition: **100 cards** (Iroh + 99). Lands 35, nonland 65.

| Type | Count | Notes |
|---|---|---|
| Creatures | 10 | Iroh + 9 (all payoffs/reducers, no vanilla bodies) |
| Instants | 23 | 17 non-Lesson + 6 Instant-Lessons |
| Sorceries | 21 | 17 non-Lesson + 4 Sorcery-Lessons |
| Instants + Sorceries | 44 | — |
| Artifacts | 8 | 6 + 2 equipment |
| Enchantments | 3 | Chakra Meditation, Secrets of the Dead, Underworld Breach |
| Lands | 35 | 16 nonbasic + 19 basic (6 Forest / 6 Island / 7 Mountain) |

| Criterion | Deck | Temur Storm Target | Status |
|---|---|---|---|
| Lands | 35 | 31–34 | ⚠️ +1 above ceiling |
| Ramp sources (total) | 13–14 | 10–14 | ✓ (upper end) |
| — green land ramp | 3 (+1 fixing) | 3–5 | ✓ at min |
| — rituals | 5–6 | 4–7 | ✓ |
| — mana doublers/untap | 0 | 0–2 | ✓ (Frantic Search untaps as one-shot) |
| Cost reducers (virtual) | 3 | 0–2 | ⚠️ +1 (justified, see 2.2) |
| Card draw / advantage | ~9 dedicated | 12–16 | ⚠️ below, offset by cantrips + engines |
| Cantrips | 6–7 | 10–15 | ✗ below |
| Tutors (spell) | 2 | 4–8 | ✗ below |
| Interaction / removal | ~12 | 8–12 | ✓ (upper end) |
| Counterspells | 4 | 2–4 | ✓ at ceiling |
| Copy effects | 2–3 | 2–4 | ✓ |
| Spell recursion | 3 (+1 one-time) | 4–6 | ⚠️ slightly below |
| X-spell finishers | 0 | 0–2 | ✓ (storm-finisher plan) |
| Avg CMC (nonland) | ~2.27 | ≤2.0 | ⚠️ above |

### 2.1 Mana Base — 35 lands
16 nonbasics: Command Tower, Exotic Orchard (any-color), the shock trio (Steam Vents, Stomping Ground, Breeding Pool), pain lands (Shivan Reef, Yavimaya Coast, Karplusan Forest), filter lands (Cascade Bluffs, Flooded Grove), Frontier Bivouac, Hinterland Harbor, Spire Garden, Thornspire Verge, plus utility (Alchemist's Refuge flash-enabler, Cephalid Coliseum draw/loot). Backed by 19 basics. This is a well-built Temur mana base; the only nit is **one land above the storm ceiling** — trimming to 34 is defensible given how much card selection the deck runs.

### 2.2 Ramp — 13–14 sources + 3 cost reducers
- **Green land ramp (3)**: Farseek, Nature's Lore, Three Visits. All three can fetch the shocklands (each has the requisite basic type), so they **fix all three colors** while ramping and **count toward sorcery/magecraft density**. Environmental Sciences (Lesson) is fixing/land-to-hand, a soft 4th.
- **Rocks (5)**: Sol Ring, Arcane Signet, Izzet Signet, Mind Stone, Talisman of Curiosity.
- **Rituals (5, +Manamorphose hybrid = 6)**: Desperate Ritual, Pyretic Ritual, Seething Song, Rite of Flame, Mana Geyser. All are Iroh-flashback targets — replaying a ritual from the yard is pure mana profit on the go-off turn.
- **Cost reducers (3)**: Goblin Electromancer, Baral, Stormcatch Mentor. Three is one above the base guideline, but benefit rate here is high (~60%+ of the 44 I+S have reducible generic mana), and Stormcatch Mentor adds prowess/haste — the extra reducer earns its slot in a storm shell.

### 2.3 Card Draw & Cantrips
- **Repeatable engines (3)**: Archmage Emeritus, Chakra Meditation, Secrets of the Dead. With Veyran, Archmage draws 2 per cast/copy — the deck's best state.
- **Burst / loot (4)**: Frantic Search, Thrill of Possibility, Faithless Looting, Windfall. These double as graveyard fuel (see Section 6).
- **Digging**: Anticipate, Expressive Iteration, Accumulate Wisdom (Lesson), Solstice Revelations (impulse).
- **Cantrips (6, or 7 with Manamorphose)**: Brainstorm, Ponder, Preordain, Consider, Opt, Gitaxian Probe. This is the deck's weakest number — 3–8 below the storm target. More 1-CMC cantrips are the single highest-leverage improvement, and they double as graveyard velocity.

### 2.4 Interaction (~12)
Counters (4): Counterspell, Arcane Denial, Swan Song, It'll Quench Ya! (Lesson) — at the storm ceiling, appropriately lean. Removal: Beast Within (universal), Nature's Claim + Abandon Attachments (artifact/enchantment), Blasphemous Act (wipe), plus Lesson removal (Combustion Technique, Firebending Lesson, Iroh's Demonstration, Introduction to Annihilation). Green + red give this build **complete anti-hate coverage**:

| Hate piece | Answer present |
|---|---|
| Rule of Law / Deafening Silence | ✓ Nature's Claim, Abandon Attachments, Beast Within |
| Rest in Peace / Grafdigger's Cage | ✓ Nature's Claim, Abandon Attachments, Beast Within |
| Eidolon of the Great Revel | ✓ Blasphemous Act, Combustion Technique, Firebending Lesson |
| Thalia / Ethersworn Canonist | ✓ Beast Within, Introduction to Annihilation |
| Narset, Parter of Veils | ✓ Beast Within, Introduction to Annihilation |

### 2.5 Curve — Avg CMC ~2.27 (64 nonland cards in the 99)
| CMC | Count | Drag / notes |
|---|---|---|
| 1 | 15 | cantrips, Sol Ring, Rite of Flame, Swan Song, Nature's Claim, Mystical Tutor, Gamble, Firebending/Octopus Lessons |
| 2 | 30 | reducers, rituals, counters, signets, most Lessons, Grapeshot, Brain Freeze, Twinflame |
| 3 | 11 | Guttersnipe, Dualcaster, Veyran, Stormcatch, Frantic Search, Seething Song, Windfall, Chakra, Secrets, Beast Within, Solstice Revelations |
| 4 | 4 | Archmage Emeritus, Storm-Kiln Artist, Aetherflux Reservoir, Past in Flames |
| 5 | 2 | Mana Geyser, Introduction to Annihilation |
| 9 | 1 | Blasphemous Act (near-always discounted) |
| X | 1 | Fractal Summoning |

Curve is bottom-heavy and healthy for storm; the ~2.27 average is dragged mainly by Mana Geyser (5), Introduction to Annihilation (5), and face-value Blasphemous Act.

---

## 3. Three-Color Mana & Ramp Assessment

**Fixing vs pip demand**: The deck is **blue-heavy** (cantrips, counters, Iroh's flashback targets) and **red-heavy** (rituals, burn payoffs, Grapeshot), with **green as a ramp/fixing splash**. Command Tower, Exotic Orchard, both filter lands, both signets, and Talisman of Curiosity all bridge colors; the shock trio plus pain lands give untapped access, which matters for holding up counters.

**Green ramp doubles as fixing**: Farseek → any shock (all carry basic types); Nature's Lore / Three Visits → Breeding Pool or Stomping Ground untapped. This means a turn-2 green ramp spell frequently fixes into the blue/red the deck actually needs while ramping toward Iroh.

**Casting Iroh (6 CMC)**: With 13–14 ramp sources and 3 cost reducers (which do **not** reduce the commander), Iroh is castable turn 4–5 with any ramp opener. Because Iroh is the recursion engine, prioritize resolving him before committing to a go-off; Lightning Greaves / Swiftfoot Boots protect him immediately.

**No mana doublers/untap**: Consistent with a budget ritual-storm build. Frantic Search's land-untap provides one-shot "free spell" mana mid-chain. If the deck ever pivots toward a Kalamax-style instant-speed plan, Wilderness Reclamation/Seedborn Muse would matter — for Iroh storm, rituals + Storm-Kiln Treasures are the correct mana model.

---

## 4. Storm Package Assessment

| Component | Cards | Status |
|---|---|---|
| Mana engine | 5–6 rituals, Storm-Kiln Artist (Treasures), 3 cost reducers, 5 rocks | ✓ Complete |
| Draw engine | Archmage Emeritus, Chakra Meditation, Secrets of the Dead, 6–7 cantrips, Windfall | ⚠️ Functional; cantrip-thin early |
| Graveyard recursion | Iroh (always-on flashback), Past in Flames, Underworld Breach, Chakra (one-time return) | ✓ Present (3 + 1), slightly under redundancy target |
| Finisher | Aetherflux Reservoir, Grapeshot, Brain Freeze, Guttersnipe / Coruscation Mage chip | ✓ Complete |

**Mana engine**: Seething Song ({1}{R}→{R}{R}{R}{R}{R}) is net +2 alone, +4 with a reducer; Mana Geyser can produce explosive mana against tapped-out tables; Storm-Kiln Artist compounds Treasures once the chain rolls. Rituals in the yard are re-castable by Iroh, so the engine sustains itself on the go-off turn.

**Draw engine**: Excellent ceiling (Archmage × Veyran = 2 cards/spell), but the **6–7 cantrips are the bottleneck** — the chain can stall on spells 6–9 before Iroh's flashback and Archmage fully take over. This is the deck's defining refinement need.

**Recursion**: This is the build's biggest improvement over prior versions — Iroh + Past in Flames + Underworld Breach are three **independent** layers (Iroh doesn't need to be in play for the latter two). A single removal spell no longer stops the recursion plan.

**Finisher**: Aetherflux Reservoir wins from any life total at storm count ~7–9; at 10+ it fires twice. Grapeshot/Brain Freeze close after Guttersnipe/Coruscation chip damage. Realistic and robust.

**Estimated go-off turn**: **5–7**. Adding 3 cantrips and 1 tutor would pull this toward turn 4–6 and raise the hit rate.

---

## 5. Copy / X-spell Assessment

This is a **storm-finisher** deck, not an X-spell deck — there are no scaling X finishers (Fractal Summoning is a token maker, not a wincon). The copy package is compact and combo-oriented:

- **Dualcaster Mage** (flash, copy an I/S on ETB) + **Twinflame** = the infinite line (Section 6).
- **Veyran** doubles every magecraft trigger — with Archmage it doubles draw, with Storm-Kiln it doubles Treasures, with Guttersnipe/Coruscation it doubles damage. Veyran is the single most impactful multiplier in the 99.
- No Reverberate/Twincast/Fork-style stand-alone copies; the plan leans on storm count and recursion rather than one-spell amplification, which is correct for a budget Iroh build.

---

## 6. Graveyard Engine & Velocity (Iroh-specific)

Iroh rewards two things at once: **casting** spells and **having spells in the graveyard**. The graveyard is a second hand, so filling it quickly and with the *right* cards is a core sub-goal.

**Current graveyard velocity (already solid)**:
- **Self-binning cantrips (6–7)**: every Brainstorm/Ponder/Preordain/Consider/Opt/Gitaxian Probe/Manamorphose ends in the yard as a cheap flashback target (Brainstorm flashes back for {U}, etc.).
- **Active loot/discard (4)**: Faithless Looting, Frantic Search, Thrill of Possibility, Windfall — these dump excess lands and situational cards while drawing, and can intentionally bin rituals or Grapeshot for Iroh to replay.
- **Surveil/selection**: Consider (surveil 1); Cephalid Coliseum (sac to draw/discard 3).
- **Natural casting**: every I/S resolves into the yard.

**Should you add mill / self-mill?** — Mostly **no; prefer selective fill.** The critical constraint: **Iroh only flashes back instants and sorceries (Lessons for {1})**. Blind self-mill (Stitcher's Supplier–style) bins lands, creatures, artifacts, and enchantments that Iroh **cannot** replay, and it adds **zero storm count**. In this deck, ~35% of the library is non-I/S, so raw mill is inefficient and risks decking with Windfall/Brain Freeze already present. Targeted, *selective* graveyard-fill that also replaces itself is strictly better than dedicated mill.

**Best graveyard-velocity adds (all castable, most add storm count):**
- **Otherworldly Gaze** ({U} sorcery, Surveil 3, Flashback {1}{U}) — the ideal Iroh card: choose exactly which spells to bin, then flash it back itself. Selective fill + storm count + recursion in one slot.
- **Thought Scour** ({U} instant, target player mills 2, draw 1) — cantrip that self-mills 2; random, but replaces itself and adds storm count. Lower priority than Gaze because the mill is blind.
- **Merchant Scroll** ({1}{U} sorcery, tutor a blue instant) — not fill, but the highest-value **consistency** add (finds Brainstorm, Counterspell, Mystical Tutor, Swan Song, or Brain Freeze); helps the tutor-count gap.
- Lean harder on the loot outlets already present — they are the real graveyard engine; keeping Faithless Looting/Frantic Search is correct.

**Why fill matters mechanically**: a full yard multiplies the deck's two non-commander recursion pieces — **Underworld Breach** (escape from a stocked yard) and **Past in Flames** (mass flashback) both scale directly with graveyard size, and Iroh turns binned rituals into extra go-off mana. So graveyard velocity is not a side theme; it is fuel for the finish.

**Guardrails**: don't over-invest in mill; watch self-mill + Windfall/Brain Freeze for accidental decking; and remember flashback/escape **exiles** the card, so a spell is a one-time replay per fill unless re-binned.

---

## 7. Combo Lines Identified

**Primary — Dualcaster Mage + Twinflame → infinite tokens → lethal.** With Guttersnipe **or** Coruscation Mage in play:
1. Cast Twinflame targeting a creature you control.
2. Flash in Dualcaster Mage; its ETB copies Twinflame, targeting Dualcaster Mage.
3. The copy makes a hasty Dualcaster token, whose ETB copies Twinflame again → loop.
4. Each Dualcaster ETB is a spell-copy trigger → Guttersnipe/Coruscation deals infinite damage. With Storm-Kiln + Veyran the loop also makes infinite Treasure and Archmage draws the deck.

**Secondary — Iroh + Archmage Emeritus + Veyran + ritual + chain.** Ritual jump-starts mana; each spell draws 2 (Archmage × Veyran) and (with Storm-Kiln) makes 2 Treasures; once Treasures cover costs the chain is self-sustaining; Aetherflux fires at 10+.

**Tertiary — Iroh + 3 Lessons in yard.** All Lessons flash back for {1}; Accumulate Wisdom returns all three Lessons to hand; Chakra Meditation draws without discard once 3+ Lessons are binned; Solstice Revelations free-casts when Mountains ≥ its MV — a cheap engine that both draws and sustains storm count.

---

## 8. Recommendations

### Add (priority order)

| Card | CMC | Why |
|---|---|---|
| **Otherworldly Gaze** | 1 | Best-in-slot Iroh card: Surveil 3 (selective graveyard fill), Flashback {1}{U}. Adds a cantrip, storm count, and graveyard velocity while dodging the "milled a land" problem. |
| **A 1-CMC cantrip** (e.g. **Sleight of Hand** / **Serum Visions** / a second impulse) | 1 | Directly attacks the 6–7 → 10 cantrip gap; smooths the early chain and self-bins for Iroh. |
| **Merchant Scroll** | 2 | Raises spell tutors from 2 toward the storm target and finds the exact interaction/finisher piece; blue-instant toolbox. |
| **Thought Scour** | 1 | Cantrip + self-mill 2 for a second targeted fill effect; adds storm count at {U}. |
| **Jeska's Will** (if budget allows; else keep **Mana Geyser**) | 3 | Premium ritual + impulse draw; with Iroh in play it is often the single spell that powers the whole go-off. Non-budget upgrade over Mana Geyser. |

### Cut (priority order)

| Card | CMC | Why |
|---|---|---|
| **Blasphemous Act** | 9 | A second sweeper is rarely needed in storm and its face-9 drags the average CMC; keep only if the local meta is creature-heavy. |
| **Introduction to Annihilation** | 5 | Highest-cost Lesson removal that gives the opponent a card; competes with the go-off turn. Keep Beast Within + the cheap Lessons for interaction. |
| **Mana Geyser** | 5 | Powerful but conditional (needs opponents tapped out) and 5 CMC; swap for Jeska's Will if upgrading, or trim for a cheaper cantrip. |
| **Octopus Form** | 1 | Combat trick Lesson with little synergy in a storm shell; a cantrip or Otherworldly Gaze is a better 1-drop. |
| **1 land (→ 34)** | — | Trim to the storm ceiling given the deep card selection; frees a slot for a cantrip. |

**Net effect of the swaps**: cantrips 6–7 → 9–10, spell tutors 2 → 3, graveyard-velocity pieces +2 (both selective), average CMC drops toward ~2.15, and the go-off turn tightens to 4–6 — without touching the deck's complete storm package or its combo line.

---

## 9. Power Level, Bracket & Red Flags

### Power Level: **6 / 10** (budget-focused; 7 after the recommended swaps)
- High-powered commander (built-in Past in Flames every turn), all four storm components, an infinite combo, and a from-any-life-total finisher justify a solid 6.
- Held back by the cantrip/tutor gaps, ~2.27 average CMC, and budget mana (no premium doublers/tutors).

### Commander Bracket: **3 (Upgraded)**
**Pregame bracket statement**: "Bracket 3 — roughly 1 Game Changer (Underworld Breach), one two-card infinite (Dualcaster + Twinflame) that needs a payoff on board and typically comes online mid-game, storm finish around turn 5–7."
- Game Changers are sparse (Underworld Breach; Sol Ring is not on the list), keeping it out of forced Bracket 4 on that lever.
- The two-card infinite plus a storm kill are the levers that place it firmly in Bracket 3 rather than 2; it is not fast/protected/tutor-dense enough for Bracket 4.

### Red Flags (structural first)
- **🟠 Cantrips below target (6–7 vs 10–15)** — the biggest consistency gap; the early chain can stall before Iroh/Archmage take over. Highest-priority fix (and it doubles as graveyard velocity).
- **🟠 Spell tutors below target (2 vs 4–8)** — go-off reliability depends on natural draws; Merchant Scroll/Gamble-tier adds help. Mitigated partly by Iroh's always-on pseudo-recursion.
- **🟡 35 lands + ~2.27 avg CMC** — both slightly above storm ideals; trimming a land and the 5-CMC spells tightens the deck.
- **🟡 Recursion 3 vs 4–6** — acceptable because Iroh is always-on and Past in Flames/Underworld Breach are independent, but a fourth cheap recursion/flashback piece (Otherworldly Gaze counts) adds resilience.
- **✅ Not a concern**: three-color fixing (strong), anti-hate coverage (complete), finisher suite (robust), recursion independence (resolved vs prior versions).
