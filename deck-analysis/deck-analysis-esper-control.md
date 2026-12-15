# Commander Deck Analysis Instructions — Esper Control Archetype

> **Archetype Focus**: This document adapts the standard analysis criteria from [deck-analysis.md](deck-analysis.md) for **Esper (WUB) control** decks—strategies that win by **outlasting** opponents through interaction, stabilization, and **inevitability** (drain, combo, premium finishers, or locked boards), not early combat. For lists that are primarily **spell-slinger** (explosive spell chains, storm, copy/burn), also use [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) when appropriate.

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **Universe Beyond** or other crossover cards, verify **Oracle text**—do not assume abilities from memory

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate (ETB, upkeep, end step, on cast, life gain/loss, etc.)
- **Timing restrictions**: Instant vs sorcery speed, activated abilities, flash
- **Cost requirements**: Mana costs, additional costs, life payments, or restrictions
- **Interaction patterns**: How the card typically interacts with other common cards
- **Win conditions**: Whether the card directly wins games or enables wins

### Step 3: Card Relationship Mapping

- Identify obvious synergies between cards (combos, enabler–payoff relationships)
- Note cards that support the commander specifically
- Recognize **packages** and map them:
  - **Control core**: Counterspells, spot removal, board wipes, graveyard hate
  - **Pillowfort**: Propaganda, Ghostly Prison, Blind Obedience, Authority of the Consuls
  - **Lifegain / drain**: Eminence triggers, Vito-style amplifiers, Exquisite Blood lines, Y'shtola MV3+ payoffs
  - **Blink**: Flicker enablers, ETB creatures, Mystic Sanctuary-style land loops
  - **Artifacts**: Mana rocks, tutors, Sharuum/Sydri recursion and payoffs
  - **Enchantments**: Zur toolbox, stax, Rhystic Study, Smothering Tithe
  - **Theft / lock**: Sen Triplets upkeep exile/cast, discard, Rule-of-Law effects
- Understand how different cards interact across game phases (early answers vs late finishers)

### Step 4: Archetype Recognition

Confirm the deck fits **Esper control** (primary) and identify **substyle(s)**. Decks may blend; pick a **primary** and **secondary** substyle.

- **Core tenet**: Answer threats, stabilize the board, then win through inevitability—not racing with combat unless tempo-built
- **Typical colors**: White, blue, and black (Esper)
- **Substyles**:

| Substyle | Primary commanders | Signature package |
|----------|-------------------|-------------------|
| **Draw-Go** | Ertai Resurrected | High counters; hold mana; commander as repeatable interaction |
| **Pillowfort / Lifegain** | Oloro, Ageless Ascetic; Y'shtola (often hybrid) | Tax enchantments, life triggers, drain finishers |
| **Blink / ETB value** | Aminatou, the Fateshifter | Flicker + ETB creatures; wipes that leave you ahead |
| **Hand lock / Theft** | Sen Triplets | Discard, steal cast, prison locks |
| **Artifact control** | Sharuum the Hegemon; Sydri, Galvanic Genius | Rocks, tutors, recursion; combo or hard control shell |
| **Enchantress / Stax toolbox** | Zur the Enchanter | Enchantment tutors, Rule of Law effects, oppressive locks |
| **Tempo control** | Raffine, Scheming Seer | Low-curve threats + protection; connive / filter |
| **Spell-control hybrid** | Narset, Enlightened Exile; Y'shtola | Noncreature spells as value—**cross-ref** [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) when instants + sorceries ≥ ~35 or storm/copy lines exist |
| **Superfriends** (Aminatou branch) | Aminatou | Planeswalker density + Oath of Teferi blink |
| **Atraxa in the 99** | Aminatou lists (not partners) | Proliferate/value threat in control shell—not legal partners unless Rule 0 |

- **Distinguish from spell-slinger**: Spell-slinger wins in **one explosive turn** (storm, copy chains). Esper control wins over **many turns** via attrition, locks, or late finishers. If the list is spell-dense with storm/copy finishers, apply **both** documents.

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify **critical turns**: early interaction (turns 1–3), stabilization and first wipe (turns 4–6), finisher online (turns 8–12 casual, 7–9 focused)
- Recognize protection/disruption elements and what they're protecting against
- Understand resilience: recursion after wraths, graveyard hate, backup win conditions
- **Eminence commanders** (e.g. Oloro): Count payoffs that work when the commander is **only** in the command zone
- **Commander tax**: Control decks often recast the commander 2–3 times—assess protection and **plan B** if commander is removed repeatedly
- **For spell-control hybrid**: If instants + sorceries ≥ ~35, note whether the deck closes via **grind** or **one-turn burst**—the latter triggers spell-slinger criteria

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Esper Control Specific)

### 1. Mana Base Analysis (36–38 lands typical)

- **Land count**: Verify total lands fall within **35–38** for most Esper control lists (**37–38** for pillowfort/enchantress; **34–36** for artifact-heavy lists with extra rocks). Compare to generic reference **36–38** in [deck-analysis.md](deck-analysis.md).
- **Color distribution**: Calculate color pip requirements across the deck; ensure land color production matches demand (double-blue and double-white are common)
- **Mana fixing**: Count dual lands, fetch lands, shock lands, triomes, and other color-fixing sources
- **Utility lands**: Identify lands with non-mana abilities (Mystic Sanctuary, Bojuka Bog, etc.) and assess synergy—blink and draw-go lists value Sanctuary highly
- **Basic land ratio**: Ensure sufficient basics for fetch lands and basic land tutors
- **Control note**: Prefer **untapped duals** where possible—holding interaction open matters more than for sorcery-speed midrange
- **Sen Triplets**: Extra emphasis on **any-color mana** (Fellwar Stone, Coalition Relic, Chromatic Lantern) for casting stolen spells

### 2. Mana Ramp Assessment (Target: 7–11 sources; 10–12 for artifact substyles)

- **Ramp count**: Total cards that accelerate mana (artifacts, creatures, enchantments, spells). **Fewer rituals** than spell-slinger—sustained mana matters more than burst
- **Ramp curve**: Majority at **2 CMC** ideal
- **Ramp type distribution**:
  - Artifact ramp (5–9): Sol Ring, Arcane Signet, Talismans, Signets—backbone of most Esper control
  - Land ramp (1–4): Farseek, Path to Exile–adjacent fixing where applicable; Cultivate-style is less common unless blink/landfall overlap
  - Creature ramp (0–2): Rare; mana dorks compete with interaction slots
- **Commander-specific ramp**: Assess castability under tax—Ertai (4), Oloro/Sen/Sharuum (6), Zur (4), Y'shtola/Raffine (4)
- **Artifact substyles** (Sharuum, Sydri): **10–12** ramp sources acceptable when rocks are payoffs

### 3. Card Draw & Card Advantage (Target: 10–14 dedicated sources)

- **Draw engine count** (4–8): Repeatable advantage—Rhystic Study, Mystic Remora, Phyrexian Arena, Dark Confidant (where played), Oloro pay-life draw, Y'shtola end-step draw on 4+ life lost
- **Burst draw** (3–6): One-time draw (Fact or Fiction, Painful Truths, Night's Whisper, Treasure Cruise)
- **Card advantage type**:
  - Pure draw
  - Tax / asymmetric draw (Rhystic, Smothering Tithe)
  - Tutors (count separately)
  - Recursion from graveyard (Emeria, Sun Titan, Sharuum)
  - Wheels (less common unless Sen/theft or meta-specific)
- **Draw curve**: Engines online by turns 3–5; control cannot afford to miss land drops **and** run out of gas after multiple answers
- **Y'shtola audit**: Build a table of **MV3+ noncreature** instants/sorceries that trigger drain and end-step draw enablers—see [Commander Reference: Y'shtola](#yshtola-nights-blessed) and template below

#### Y'shtola MV3+ Trigger Audit (template)

| Triggers Y'shtola (MV3+ noncreature) | Does NOT trigger (MV &lt; 3 or creature) |
|---|---|
| *(list each qualifying spell)* | *(list cantrips, 2-mana interaction, creatures)* |

Target: **~50–65%** of noncreature instants/sorceries at MV3+ for focused Y'shtola lists; below ~40% suggests the list is misaligned or primarily spell-slinger without drain synergy.

### 4. Interaction & Removal (Target: 12–18 pieces total)

Esper control runs **more interaction** than the generic **8–12** benchmark.

- **Targeted removal count**: Single-target creature/permanent removal (Swords to Plowshares, Path to Exile, Anguished Unmaking, Void Rend, etc.)
- **Board wipes** (target **3–5**): Damn, Wrath of God, Toxic Deluge, Cyclonic Rift, Supreme Verdict—control stabilizers
- **Counterspells** (target **4–12** by substyle): Hard vs conditional; Draw-Go and Ertai lean high; artifact and theft mid-range
- **Artifact/enchantment removal** (target **3–5**): Answers to Rest in Peace, Rule of Law, Drannith Magistrate, Ghostly Prison mirrors
- **Instant-speed interaction**: High percentage preferred for draw-go; flag sorcery-heavy lists that cannot hold mana
- **Flexibility**: Generous Gift, Void Rend, Mortify-style multi-type answers
- **Graveyard hate** (count within interaction or separately): **2–4** pieces (Rest in Peace, Leyline of the Void, Relic of Progenitus) if meta warrants

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Clearly identify the main path—drain (Exsanguinate, Exquisite Blood + Sanguine Bond), combat (rare), mill, Approach of the Second Sun, artifact combo, Sen stealing a win, Narset combat damage, Y'shtola incremental drain
- **Backup win conditions** (target **2–4** beyond commander): Decks that only win through the commander fail under repeated removal or Drannith Magistrate
- **Inevitability check**: After a board wipe, can the deck still win? (finishers, planeswalkers, enchantments, recursion)
- **Plan A vs Plan B**: Assess pivot (e.g. control early → combo late; pillowfort → Exquisite Blood)
- **Average turns to win**: Casual **8–12**, focused **7–9**—slower than spell-slinger storm (**4–6** optimized)
- **Lock wins**: Sen/Zur-style locks need a documented **win condition**—not just prevention

### 6. Synergy & Card Quality

- **Commander synergy**: Percentage of deck that synergizes with commander abilities
- **Internal synergy**: How well non-commander packages work together (blink + ETB, pillowfort + lifegain, artifacts + tutors)
- **"Dead cards"**: Cards weak without commander or without other pieces (narrow stax, combo pieces with no tutors)
- **Card efficiency**: Evaluate individual power and CMC; control accepts higher CMC for impactful answers
- **Tutors** (target **3–6** toolbox / combo; **1–3** pure draw-go): Demonic Tutor, Enlightened Tutor, Mystical Tutor—assess consistency vs salt
- **Salt / stax**: Flag Sen theft, Zur locks, mass land destruction, extra turns—table fit

### 7. Mana Curve Distribution

- **CMC breakdown**: Count cards at each converted mana cost (0–7+)
- **Average CMC** (nonlands): Target **2.8–3.5** for Esper control—higher than spell-slinger (**2.0–2.8**)
- **Curve shape**: Enough 1–2 CMC interaction to survive early; top-end **4–6** finishers and wraths acceptable
- **Cantrips**: Lower count than spell-slinger unless hybrid; **2–6** typical for pure control, **6–10** for spell-control hybrid

### 8. Card Type Balance (Esper Control Specific)

| Type | Typical range | Notes |
|------|---------------|-------|
| Creatures | **10–22** | ETB blink bodies, hatebears, few beaters; tempo (Raffine) may run 18–22 |
| Instants | **12–22** | Draw-go backbone; reactive control at high end |
| Sorceries | **6–14** | Wraths, tutors, X spells (Exsanguinate) |
| Enchantments | **5–20** | Zur/pillowfort high; Ertai/draw-go low |
| Artifacts | **8–18** | Artifact substyles high; rocks + value |
| Planeswalkers | **0–8** | Aminatou superfriends branch |

- **Combined Instants + Sorceries**: **20–40** typical for pure control; **35+** suggests spell-control hybrid—cross-ref spell-slinger doc
- **Overall balance**: Avoid vulnerability to **one card type** hate (e.g. no creatures into Crocodile Snapper meta) unless intentional

### 9. Resilience & Protection

- **Commander protection**: Lightning Greaves, Swiftfoot Boots, counterspells, indestructible auras (Sephara-style), Kaya's Ghostform
- **Graveyard interaction**: Your recursion (Sun Titan, Emeria the Skyward, Sharuum) plus **2–4** opponent grave hate
- **Recursion after wraths**: Blink, reanimate, artifact salvage (Open the Vaults, Scrap Mastery—assess risk)
- **Stax resilience**: Can the deck function under its **own** Rule of Law or Winter Orb?
- **Combo protection**: For combo/control hybrids, redundancy and protection for key pieces

### 10. Power Level Assessment

- **Budget considerations**: Identify expensive staples vs budget alternatives
- **Competitive viability**: Rate on scale (casual 1–3, focused 4–6, optimized 7–8, cEDH 9–10). Pure pillowfort control rarely reaches cEDH without fast combo layers
- **Meta considerations**:
  - **Aggro**: Needs early removal and life cushion (Oloro, Y'shtola)
  - **Combo**: Needs counters, Rule of Law answers, graveyard hate
  - **Stax mirrors**: Break parity or race with finisher
  - **Graveyard decks**: Rest in Peace and similar
- **Salt score**: Sen theft, Zur locks, extra turns, mass land destruction

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers** (control decks trip several of these):

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). Esper control is Game-Changer-dense — Cyclonic Rift, Rhystic Study, Mystic Remora, Smothering Tithe, Mana Drain, Force of Will, Grand Arbiter Augustin IV, the black tutors, Enlightened Tutor. **0 → B2 ceiling; 1–3 → B3; 4+ → B4.** (Sol Ring is *not* on the list.)
- **Stax / mass land denial**: Winter Orb, Stasis, Back to Basics, Armageddon, and hard lock pieces (Zur/Sen-style prison locks) are **barred from Brackets 2–3**; a resolved soft-lock plan reads as B4.
- **Combos**: Early, reliable two-card wins (Thassa's Oracle + Demonic Consultation, Isochron + Dramatic Reversal, Dualcaster loops) → **Bracket 4**, and **Bracket 5** if fast + counter-protected + tutor-dense.
- **Extra turns**: chaining Time Warp effects → B4+.
- **Tutor density**: heavy tutoring toward a lock or combo signals higher intent.

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + any lock/combo line).

---

## Esper Control Quick Reference

| Criterion | Draw-Go | Pillowfort / Lifegain | Blink | Theft (Sen) | Artifact | Enchantress / Stax | Tempo | Spell-control hybrid | General EDH |
|-----------|---------|----------------------|-------|-------------|----------|-------------------|-------|---------------------|-------------|
| Lands | 36–38 | 37–38 | 35–37 | 36–38 | 34–36 | 35–37 | 35–37 | 34–37 | 36–38 |
| Ramp sources | 7–9 | 8–10 | 9–11 | 8–10 | 10–12 | 8–10 | 8–10 | 8–11 | 8–12 |
| Card draw / advantage | 11–14 | 11–14 | 10–13 | 10–13 | 10–12 | 9–12 | 10–12 | 12–16 | 8–12 |
| Interaction / removal (total) | 14–18 | 12–16 | 12–16 | 13–17 | 12–16 | 14–18 | 10–14 | 12–16 | 8–12 |
| Board wipes | 3–5 | 3–5 | 3–5 | 2–4 | 2–4 | 2–4 | 1–3 | 2–4 | 2–4 |
| Counterspells | 8–12 | 4–8 | 5–8 | 5–8 | 3–6 | 3–6 | 3–6 | 5–10 | Varies |
| Creatures | 8–14 | 12–18 | 15–22 | 10–16 | 8–14 | 6–12 | 16–22 | 10–18 | 20–35 |
| Enchantments | 3–8 | 10–18 | 5–10 | 5–10 | 4–8 | 12–20 | 4–8 | 4–10 | Varies |
| Artifacts | 10–14 | 8–12 | 8–12 | 12–16 | 14–20 | 8–12 | 6–10 | 8–14 | Varies |
| Tutors | 2–4 | 3–5 | 2–4 | 2–4 | 4–6 | 4–6 | 1–3 | 2–5 | 0–3 |
| Instants + Sorceries | 22–32 | 18–28 | 18–26 | 16–24 | 14–22 | 14–22 | 16–24 | 32–42 | Varies |
| Avg CMC (nonlands) | 2.9–3.3 | 3.0–3.5 | 2.8–3.2 | 3.0–3.5 | 2.8–3.4 | 3.0–3.6 | 2.5–3.0 | 2.5–3.2 | 2.5–3.5 |
| Turns to win (casual) | 8–12 | 9–12 | 8–11 | 9–12 | 8–11 | 9–12+ | 7–10 | 7–10 | 6–10 |

> **Spell-control hybrid**: When **Instants + Sorceries ≥ ~35** or the deck includes storm/copy/explosive finishers, also apply [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) for cantrips, rituals, storm package, and I+S targets.

---

## Substyle Card Count Guidance

Use this table to narrow targets after identifying primary substyle:

| Category | Draw-Go | Pillowfort | Blink | Theft | Artifact | Enchantress | Tempo | Spell-hybrid |
|----------|---------|------------|-------|-------|----------|-------------|-------|--------------|
| Priority slots | Counters, instant removal | Lifegain, tax enchantments | ETB creatures, blink | Steal, lock, fixing | Rocks, tutors, combo | Enchant tutors, stax | Evasive threats | MV3+ spells, drain |
| Risk if underbuilt | Too slow to close | No finisher after lock | Low ETB density | Can't cast stolen spells | No gy hate answers | Can't win under own Rule of Law | Overrun by wraths | No life-loss for Y'shtola draw |

---

## Commander Reference

Analyst orientation—not prescriptive decklists. Map the 99 against the **primary** commander’s typical substyle.

### Aminatou, the Fateshifter

- **Substyle**: Blink / ETB value control; optional superfriends branch
- **Key abilities**: +1 scry and draw; −1 blink any permanent you control (lands, creatures, PW); ultimate exchanges nonland permanents (situational)
- **Analysis focus**: ETB creature density; board wipes that leave ETB value; blink targets (Solemn Simulacrum, Mulldrifter, Archaeomancer, Mystic Sanctuary)
- **Strengths**: Repeatable value; can blink removal creatures (Solitude) or lock pieces
- **Weaknesses**: Fragile commander; needs board presence to blink
- **Atraxa in the 99**: Common as top-end threat/proliferate engine—not a legal partner; only as finisher in the 99

### Oloro, Ageless Ascetic

- **Substyle**: Pillowfort / lifegain control
- **Key abilities**: Eminence—gain 2 life each turn from command zone; pay life to draw when Oloro is on the battlefield
- **Analysis focus**: Lifegain payoffs that work **without** Oloro on field (Archangel of Thune, Vito); tax enchantments; Exquisite Blood + Sanguine Bond combo redundancy
- **Strengths**: Passive value; stabilizes against aggro
- **Weaknesses**: High commander MV (6); eminence draw requires commander on board

### Sen Triplets

- **Substyle**: Hand lock / theft control
- **Key abilities**: On your upkeep, reveal opponent hands and exile one card each; cast from exile with any mana
- **Analysis focus**: **Color fixing** (Fellwar Stone, Chromatic Lantern); discard and tap effects; win with opponents’ cards; salt and table politics
- **Strengths**: Unpredictable wins; uses opponents’ power against them
- **Weaknesses**: High MV; telegraphed; three opponents can focus fire

### Sharuum the Hegemon

- **Substyle**: Artifact control / combo hybrid
- **Key abilities**: On ETB, return artifact creature from graveyard to hand
- **Analysis focus**: Artifact creature density; graveyard as resource; combo lines (Sphinx's Statue loops, etc.); interaction before going off
- **Strengths**: Recursion engine; can play hard control shell first
- **Weaknesses**: Graveyard hate shuts down plan; commander is a 6-mana artifact creature

### Sydri, Galvanic Genius

- **Substyle**: Artifact control
- **Key abilities**: Give artifacts lifelink; pay {1} to destroy artifact with CMC 3+
- **Key analysis**: Mana rocks as threats; lifelink artifacts for cushion; removal mode for problematic artifacts
- **Strengths**: Built-in removal in command zone; turns rocks into lifelink beaters
- **Weaknesses**: Needs artifact density; less raw card advantage than Oloro/Ertai

### Ertai Resurrected

- **Substyle**: Draw-go / classic control
- **Key abilities**: {U}{B}: Counter target spell unless controller pays 2 life; {W}{B}: Destroy target creature or enchantment
- **Analysis focus**: **Instant-speed** density; hold mana; commander as repeatable interaction; fewer sorcery-speed clunk
- **Strengths**: One of the cleanest draw-go commanders; low MV (4)
- **Weaknesses**: Commander tax on repeated activations; no built-in card advantage

### Raffine, Scheming Seer

- **Substyle**: Tempo control
- **Key abilities**: Connive on attack (draw, discard, +1/+1 counters); evasive body
- **Analysis focus**: Lower creature count acceptable if evasive; protection for Raffine; fewer board wipes than pure control
- **Strengths**: Aggressive clock while holding interaction
- **Weaknesses**: Vulnerable to removal; must protect commander to maintain connive

### Zur the Enchanter

- **Substyle**: Enchantress / stax toolbox
- **Key abilities**: Flying; pay 2 life, search enchantment on each attack
- **Analysis focus**: Enchantment count; tutor targets (removal, stax, wincons); can be oppressive—salt score
- **Strengths**: Consistent toolbox; fast combo potential in optimized builds
- **Weaknesses**: Creature-based commander; telegraphed attacks for tutor

### Narset, Enlightened Exile

- **Substyle**: Spell-control hybrid (Jeskai-style with black splash in Esper identity)
- **Key abilities**: First strike; exile top 6, cast noncreature nonland free if MV ≤ 3; second attack recasts noncreature from graveyard
- **Analysis focus**: Noncreature spell density; combat triggers; **if I+S ≥ ~35**, cross-ref [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md)
- **Strengths**: Recursion and free casts; unique grind angle
- **Weaknesses**: Needs combat step; graveyard hate hurts second ability

### Aminatou + Atraxa (Companion / 99 shells)

- **Legality**: **Not official partners**—do not analyze as a legal two-commander deck unless the table uses Rule 0
- **Typical build**: Aminatou as commander; **Atraxa, Grand Unifier** as top-end threat, proliferate engine, or value finisher in the 99
- **Analysis focus**: Treat as **Blink control** with a premium creature finisher—not a separate archetype

### Y'shtola, Night's Blessed {#yshtola-nights-blessed}

- **Substyle**: Pillowfort / lifegain drain; often **spell-control hybrid**
- **Key abilities**: Vigilance; at each **end step**, if a player lost **4+ life** this turn, draw a card; whenever you cast a **noncreature spell MV ≥ 3**, deal 2 to each opponent and you gain 2 life
- **Analysis focus**:
  - **Life-loss setup** for end-step draws (drain, Toxic Deluge, Risky Shortcut, combat, opponent fetchlands, etc.)
  - **MV3+ noncreature** density—use trigger audit table in section 3
  - Synergies: Bolas's Citadel, Exsanguinate, Curiosity-style auras on commander, Vito, Papalymo
- **Strengths**: Grindy inevitability; commander is value engine and win clock
- **Weaknesses**: **Commander-dependent**—deck stalls without Y'shtola; MV3+ requirement excludes many efficient 1–2 CMC spells from drain plan
- **Spell-slinger crossover**: If the list runs 35+ instants/sorceries with storm/copy lines, apply spell-slinger criteria **in addition**—primary frame remains control/drain unless the deck wins in one turn

---

## Common Pitfalls

Avoid these frequent Esper control deckbuilding mistakes:

- **Too few finishers**: Multiple wraths with no way to win from an empty board
- **Too few lands** for 6+ MV commanders (Oloro, Sen, Sharuum) or heavy tapland suites while trying to hold mana open
- **Sorcery-speed pile** in a draw-go shell—cannot react at instant speed
- **No answers** to Rule of Law, Rest in Peace, Drannith Magistrate, or Narset, Parter of Veils
- **Over-stax without a win plan** (Zur/Sen)—locks the table but does not close games
- **Commander tax without backup**—no plan B when commander is removed three times
- **Ignoring artifact/enchantment hate** in artifact- or enchantment-heavy meta

### Substyle-Specific Pitfalls

- **Blink (Aminatou)**: Too few ETB creatures; blinking vanilla bodies; no recursion after wrath
- **Theft (Sen)**: Insufficient any-color mana; no way to protect Sen through combat
- **Artifact (Sharuum/Sydri)**: No graveyard hate answers for opponents; over-committed to artifacts into Vandalblast/Viridian Shrapnelstorm
- **Enchantress (Zur)**: Too few enchantments to tutor; stax pieces with no finisher
- **Tempo (Raffine)**: Too many wraths for a creature-based clock; no protection for commander
- **Y'shtola**: Too many MV1–2 noncreature spells that do not trigger drain; treating the deck as pure spell-slinger without **4+ life lost per turn** setup for draws; no backup win when commander is locked out

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, **primary and secondary substyle**, key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above—include **actual card counts** vs quick reference targets
3. **Control Package Assessment**: Interaction split (spot removal, wipes, counters, artifact/enchantment hate); finisher inventory; inevitability after wraths
4. **Commander-Specific Assessment**: Eminence payoffs, blink targets, theft mana fixing, **Y'shtola MV3+ audit**, artifact engine, etc.
5. **Combo / Lock Lines Identified** *(if present)*: List 2–4 card combos or locks with cards involved
6. **Recommendations**: Specific cards to add/cut with reasoning—at least **5 add** and **5 cut** candidates with justification
7. **Power Level & Bracket**: Estimated power level (1–10) **and** the Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + any lock/combo line); compare to substyle targets
8. **Red Flags**: Critical structural issues first (finishers, lands, interaction density, commander dependency)

**Optional — Spell-slinger crossover note**: When Narset or Y'shtola (or similar) lists exceed hybrid thresholds, add a short section referencing [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) for I+S, cantrip, copy, and storm package assessment.
