# Commander Deck Analysis Instructions — Spell-slinger Archetype

> **Archetype Focus**: This document adapts the standard analysis criteria for **Spell-slinger** decks—strategies that gain advantage through instants and/or sorceries, via incidental value per spell cast or chaining spells for large payoffs.
>
> **Iroh, Grand Lotus (Lesson-value):** Do **not** use this doc’s **Storm** column as the primary score. Use [deck-analysis-temur-iroh-lesson-value.md](deck-analysis-temur-iroh-lesson-value.md). This file remains the source for storm *finisher math*, hate cards, and generic slinger ranges.

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate (ETB, upkeep, combat, on cast, etc.)
- **Timing restrictions**: Instant vs sorcery speed, activated abilities
- **Cost requirements**: Mana costs, additional costs, or restrictions
- **Interaction patterns**: How the card typically interacts with other common cards
- **Win conditions**: Whether the card directly wins games or enables wins

### Step 3: Card Relationship Mapping

- Identify obvious synergies between cards (combos, enabler-payoff relationships)
- Note cards that support the commander specifically
- Recognize spell packages (cantrips, copy effects, recursion, storm pieces)
- Understand how different cards interact across game phases
- Map "when you cast" / magecraft / storm payoffs to enablers

### Step 4: Archetype Recognition

Confirm the deck fits the Spell-slinger archetype:

- **Core tenet**: Gains advantage through instants and sorceries
- **Typical colors**: Blue and/or red (strongest enablers and payoffs)
- **Substyles**:
  - **Storm**: Win by chaining a critical mass of spells in a single turn, then resolve a storm finisher. Requires mana rituals, cantrip density, graveyard recursion, and a tight "go-off" package. Most explosive but most fragile to disruption. Key cards: Past in Flames, Yawgmoth's Will, Bonus Round, Manamorphose, High Tide, Ad Nauseam. Storm refers to the *gameplay strategy* of casting absurd numbers of spells in one turn—decks may run few or no cards with the actual storm keyword.
  - **Proactive (Copy/Burn)**: Multiply spell impact with copy effects (Fork, Reverberate, Thousand-Year Storm); deal incremental damage through Guttersnipe-style triggers; taps out more often, fewer counterspells than Reactive. Wins through accumulated incremental advantage.
  - **Reactive**: Control-heavy, counterspells, removal; operates at instant speed; wins through attrition or pivoting to a combo win in the late game.
  - **Hybrid**: Early control, then pivots to spell-based win (e.g., Niv-Mizzet + Curiosity, Kess Storm, Mizzix Combo).

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify the critical turns where the deck wants to execute its strategy
- Recognize protection/disruption elements and what they're protecting against
- Understand the deck's resilience mechanisms (recursion, graveyard, redundancy)
- **For Storm specifically**: Identify the "go-off" turn (typically turn 4–7 in mid-power, turn 2–4 in optimized builds). Determine whether the deck has a complete storm package: (1) a mana engine to chain spells, (2) a card-draw engine to sustain the chain, (3) a graveyard recursion piece to extend or recover, and (4) a storm finisher. If any of the four is missing, flag it.

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Spell-slinger Specific)

### 1. Mana Base Analysis (34–37 lands typical for Spell-slinger; 31–34 for Storm)

- **Land count**: Spell-slinger decks often run **34–37 lands** (vs. 36–38 for most decks). Cantrips and draw help find lands; excess lands are dead draws when trying to chain spells. Verify total lands fall within 33–38 range. **Storm builds** can go lower—**31–34 lands**—because rituals and cost reducers provide burst mana and the low average CMC (target ≤2.0) means fewer lands are needed to function. Going below 31 risks early-game inconsistency.
- **Color distribution**: Calculate color pip requirements across the deck and ensure land color production matches demand
- **Mana fixing**: Count dual lands, fetch lands, shock lands, triomes, and other color-fixing sources
- **Utility lands**: Identify lands with non-mana abilities; Alchemist's Refuge, Cephalid Coliseum, etc. can support spell strategies
- **Basic land ratio**: Ensure sufficient basics for fetch lands and basic land tutors
- **MDFCs (Modal Double-Faced Cards)**: Spell-lands like Jwari Disruption, Silundi Vision, and Shatterskull Smashing let you count a card as both a land and a spell. Running 2–4 MDFCs effectively increases spell density without cutting lands—a meaningful edge for spellslinger. Count them toward the land total but note they also contribute to instant/sorcery triggers when cast as spells.

### 2. Mana Ramp Assessment (Target: 10–13 total sources)

- **Ramp count**: Total number of cards that accelerate mana, **including rituals**. Spell-slinger prefers **spell-based ramp** (Farseek, Nature's Lore, Roiling Regrowth) over artifact or creature alternatives—spell-based ramp counts toward instant/sorcery density and triggers payoffs like Archmage Emeritus or Guttersnipe. Where spell-based options aren't available (e.g., mono-blue), lean on **artifact ramp** (Sol Ring, Arcane Signet, Talismans, Signets). Avoid creature ramp; creatures compete with spell density and payoff creature slots.
- **Ramp curve**: Majority at 2 CMC ideal
- **Ramp type distribution** (target composition within the 10–13):
  - Artifact ramp (5–8): Mana rocks; the unavoidable non-spell slots. Minimize where possible by substituting spell-based alternatives.
  - Spell ramp (2–4, when in colors): Land-fetch sorceries and instants that double as spell triggers. Prefer these over equivalent artifacts—Roiling Regrowth over Commander's Sphere, for example.
  - Creature ramp (0–2): Mana dorks are rare; payoff creatures preferred over utility bodies.
  - Rituals / temporary mana (2–4 in proactive builds; 4–7 in storm builds): Cards like Jeska's Will, High Tide, Seething Song, Desperate Ritual, and Pyretic Ritual enable explosive turns and contribute to storm count. These count toward the 10–13 total but don't persist—evaluate whether the deck needs sustained ramp or burst potential. **For Storm**: Assess whether rituals are *mana-positive* in context—e.g., a {1}{R} ritual adding {R}{R}{R} is mana-neutral alone but becomes mana-positive with a cost reducer like Goblin Electromancer. Also identify **cantrip/ritual hybrids** like Manamorphose ({1}{R/G}: add two mana of any colors + draw a card)—these simultaneously add storm count, advance the hand, and provide mana, making them among the most efficient storm enablers. High Tide is a top-tier storm card in blue builds: with sufficient Islands and a draw engine it can generate enough mana to cast most of the deck in a single turn.
- **Cost reducers as virtual ramp** (0–2 recommended): Cards like Goblin Electromancer, Sapphire Medallion, and Jace's Sanctum provide virtual mana acceleration. **Evaluate critically**: count how many spells in the deck actually benefit. In a typical spellslinger deck, cost reducers affect only ~50% of instants/sorceries (many are single-colored 1-CMC cantrips with no reducible generic mana). If fewer than 50% of your instants/sorceries benefit, the slot is almost certainly better used on another spell. Cost reducers see disproportionate play relative to their actual impact.
- **Commander-specific ramp**: Assess if ramp helps cast commander efficiently and whether spell-based options (e.g., Environmental Sciences) exist

### 3. Card Draw & Card Advantage (Target: 10–14 dedicated draw sources + 6–12 cantrips)

- Spell-slinger decks burn through their hand quickly and need **significantly above-average draw** compared to typical decks. Where a generic deck targets 8–12 card advantage sources, spellslinger needs a **total card advantage package of 16–24+** (draw sources + cantrips combined) to sustain spell chains and avoid running out of gas.
- **Draw engine count** (3–6): Repeatable sources that generate ongoing advantage (Archmage Emeritus, Rhystic Study, Mystic Remora, Consecrated Sphinx). These are high-priority because they convert every spell cast into additional cards.
- **Burst draw** (3–5): One-time draw effects (Windfall, Frantic Search, Fact or Fiction, Treasure Cruise, Dig Through Time). Wheels (Windfall, Wheel of Fortune) are particularly strong—they refill your hand while disrupting opponents and fueling graveyard recursion.
- **Cantrips** (target: **6–12**, tracked separately): 1–2 CMC spells that replace themselves (Opt, Brainstorm, Preordain, Serum Visions, Consider, Ponder, Gitaxian Probe, etc.). Cantrips are the engine of spellslinger—they maintain gas, smooth draws, trigger cast effects, and increase storm count. A dedicated spellslinger should not go below 6; builds with heavy cantrip reliance (e.g., Talrand, Kykar) benefit from 10–12. Cantrips serve triple duty as card advantage, spell triggers, and deck filtering. **For Storm**: Prioritize cantrips with the lowest mana cost—0 or 1 mana cantrips (Gitaxian Probe, Street Wraith, Manamorphose) are particularly valuable because they add to storm count without costing meaningful mana. Brainstorm, Ponder, and Preordain are tier-one for library manipulation before the storm turn. **Free spells** (Gitaxian Probe, Force of Will, Pact of Negation) serve dual roles: storm count builders *and* protection/filtering at zero mana cost. Storm decks should aim for at least 3–5 free or near-free spells.
- **Card advantage type**:
  - Pure draw
  - Looting/filtering (digging + graveyard synergy)
  - Tutors (count separately)
  - Recursion from graveyard (flashback, Mizzix's Mastery, Underworld Breach)
- **Draw curve**: Ensure card advantage comes online early to sustain spell chains. Cheap cantrips (turns 1–3) smooth into draw engines (turns 3–5) that sustain the mid-to-late game.

### 4. Interaction & Removal (Target: 10–14 pieces)

- Spell-slinger often runs **more interaction** than average—interaction is frequently spell-based and synergistic.
- **Targeted removal count**: Single-target creature/permanent removal (often instants)
- **Board wipes**: 2–4 mass removal effects (Blasphemous Act, etc.)
- **Counterspells**: **6–10** typical; reactive builds lean higher, proactive lower. Assess hard vs. conditional counters
- **Artifact/Enchantment removal**: Specific answers to problematic permanents
- **Instant-speed interaction**: High percentage preferred—holding mana for interaction fits the playstyle
- **Flexibility**: Multi-purpose removal where available

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Spell-based wins (storm, burn, tokens from Talrand-style effects, combo)
- **Backup win conditions**: Additional payoffs (Thousand-Year Storm, Grapeshot, Guttersnipe-style damage, Niv-Mizzet/Curiosity)
- **Win condition density**: Number of cards that directly contribute to winning
- **Plan A vs Plan B**: Assess if deck can pivot (e.g., control early, combo/storm late)
- **Copy spells as scaling wins**: Fork, Twincast, Doublecast, and engines like Thousand-Year Storm multiply spell impact and can turn a modest spell chain into a lethal one. Assess whether the deck has 2–6 copy effects that serve as both value and win-condition amplifiers.
- **X spells as flexible finishers**: Cards like Comet Storm, Electrodominance, Blue Sun's Zenith, and Crackle with Power scale with the mana advantage spellslinger generates. They serve as flexible win conditions that improve as the game goes longer.
- **Combat as win**: Typically minimal; spell-based or combo finishes preferred
- **Average turns to win**: Varies by build (turn 6–8 casual, turn 4–6 focused/optimized, turn 2–4 cEDH storm)

#### Storm-Specific Win Condition Framework

Storm is a single-turn win strategy. Evaluate whether the deck has all four storm package components:

1. **Mana engine**: Rituals and cost reducers that let you cast 10+ spells in one turn (Desperate Ritual, Pyretic Ritual, Manamorphose, High Tide, Birgi God of Storytelling, Storm-Kiln Artist with Treasures).
2. **Card draw engine**: Ways to keep drawing into spells during the storm turn (Archmage Emeritus, Underworld Breach, Past in Flames, Ad Nauseam, Whirlwind of Thought).
3. **Graveyard recursion**: A spell that recasts your graveyard to dramatically extend the storm turn and recover from disruption — **Past in Flames** (instants/sorceries only) and **Yawgmoth's Will** (any card type, generally stronger) are the premier options. Bonus Round (each instant/sorcery is copied once) can serve as a mid-chain storm count multiplier.
4. **Finisher**: The card that converts storm count into a win.

**Storm Finisher Comparison**:

| Finisher | Storm Count Needed | Notes |
|---|---|---|
| Aetherflux Reservoir | ~7–9 spells in one turn | Geometric life gain (1+2+3+...+N); pay 50 life to kill one player per activation. Most mana-efficient finisher. |
| Grapeshot | ~40 to kill one player at full life | Each copy deals 1 damage to any target; all copies can hit different targets. More practical after opponents have taken damage. |
| Brain Freeze | ~20–25 | Mills 3 × (storm count + 1) cards; typically enough to mill an entire library. Best in mill-focused builds. |
| Tendrils of Agony | ~20 | Each copy drains 2 life; in EDH typically needs to resolve multiple times or at high storm count to kill all opponents. |
| Sentinel Tower / Aetherflux | — | Deal damage or drain life equal to spell count; scale well with Treasure-generating engines. |

**Practical Storm Count Guidance**: Storm decks rarely win by killing all opponents purely off a single Grapeshot chain. More commonly, the deck accumulates 10–20 damage from Guttersnipe/Coruscation Mage triggers throughout the game and uses the storm finisher as a closer. Aetherflux Reservoir is the exception — it can win from full life totals with a modest storm turn.

**Tutor Density for Storm** (target: **4–8 tutors** depending on color access): Storm decks need consistency because the go-off turn requires specific pieces. Black provides the best tutors (Demonic Tutor, Vampiric Tutor, Imperial Seal, Grim Tutor); blue provides Mystical Tutor (instant-speed, finds Grapeshot/Past in Flames the turn you go off). Non-black builds compensate with extra cantrips and draw. Tutors effectively increase redundancy for key combo pieces and should be counted and evaluated separately from other card advantage.

### 6. Synergy & Card Quality

- **Commander synergy**: High percentage of deck should synergize with commander; commander often central to game plan
- **Internal synergy**: Payoff creatures (Guttersnipe, Archmage Emeritus) + spell density; cost reducers (Goblin Electromancer) + spell count
- **"Dead cards"**: Non-synergistic permanents reduce spell count; assess tradeoffs
- **Card efficiency**: Evaluate individual power and CMC; Spell-slinger favors efficient 1–2 CMC spells
- **Tutors**: Count and assess for combo or key piece consistency

### 7. Mana Curve Distribution

- **CMC breakdown**: Spell-slinger typically has a **lower average CMC** (target **2.0–2.8**) due to many cheap cantrips and interaction
- **Curve shape**: Majority of nonland cards at 1–3 CMC; few high-cost finishers (Thousand-Year Storm, Mascot Exhibition)
- **Top-end threats**: Verify presence of impactful finishers if strategy requires; often 2–5 high-CMC payoff cards
- **Cantrip density**: Adequate 1–2 CMC spells to enable chains and triggers

### 8. Card Type Balance (Spell-slinger Specific)

- **Creature count**: **5–20** typical (vs. 20–35 for most decks). Payoff creatures (Guttersnipe, Storm-Kiln Artist, Archmage Emeritus) preferred. Substyle tiers:
  - Extreme/dedicated (Mass Polymorph, Talrand): 3–7 creatures
  - Standard spellslinger: 8–15 creatures
  - Creature-supported spellslinger: 15–20 creatures (more payoff bodies, still spell-focused)
- **Instant count**: **15–25+** — reactive interaction and instant-speed value
- **Sorcery count**: **8–25** — proactive spells, ramp, draw, finishers. Proactive/storm builds lean higher (18–25) because rituals, wheels, big finishers, and recursion payoffs (Mizzix's Mastery, Past in Flames) are predominantly sorceries; reactive/control builds lean lower (8–14) since they prioritize instant-speed interaction.
- **Combined Instant + Sorcery**: **28–50** (≈45–75% of nonland deck). Critical mass is essential for triggers and chains. The range varies significantly by substyle—reactive/creature-supported builds sit near the low end (~28–38), standard builds in the middle (~35–45), and extreme/dedicated builds at the top (~45–50+). Note: the individual instant and sorcery ranges overlap with this combined range but won't always sum to the extremes—a deck at 50 combined won't have both instants and sorceries at their individual maximums simultaneously.
- **Artifacts**: 8–15 (mana rocks + spell payoffs like Aetherflux Reservoir, Sentinel Tower)
- **Enchantments**: 3–8 (value engines, removal; Underworld Breach, Thousand-Year Storm, etc.)
- **Copy effects**: 2–6 (Fork, Twincast, Doublecast, Reverberate, plus engines like Thousand-Year Storm, Swarm Intelligence). These are core to the archetype—they multiply spell impact while adding to spell count and storm total. Proactive builds lean toward the higher end.
- **Planeswalkers**: If present, assess role (often spell support or alternate win)
- **Overall balance**: Avoid over-committing to non-spell permanents; each reduces spell density and trigger potential

### 9. Resilience & Protection

- **Commander protection**: Boots, Greaves, counterspells—commander often central to strategy
- **Graveyard interaction**: Spell recursion (flashback, Underworld Breach, Mizzix's Mastery) and graveyard hate for opponents
- **Spell recursion count** (target: **3–6 sources**): The graveyard is spellslinger's second hand. Cards like Snapcaster Mage, Mission Briefing, Mizzix's Mastery, Past in Flames, Underworld Breach, and flashback spells let you reuse high-impact spells and extend explosive turns. Proactive/storm builds need the higher end (5–6) to chain recursion into win turns; reactive builds can lean lower (3–4) since they're less reliant on single explosive turns. Running fewer than 3 means a single counterspell war or failed combo attempt leaves you with no recovery.
- **Combo protection**: Redundancy and protection for key pieces; backup payoffs for commander (target: **2–4 backup win conditions** in the 99 beyond the commander)

#### Anti-Storm Hate Awareness

Storm is uniquely vulnerable to specific hate pieces. For Storm builds, assess whether the deck can answer all of these:

| Hate Card | Effect | Answer |
|---|---|---|
| Rule of Law / Arcane Laboratory | One spell per turn — completely shuts down storm | Enchantment removal (Nature's Claim, Abrupt Decay) |
| Deafening Silence | Noncreature spells only one per turn — same as above | Enchantment removal |
| Eidolon of the Great Revel | 2 damage whenever you cast CMC ≤ 3 — storm kills you | Creature removal, board wipe |
| Thalia, Guardian of Thraben | +{1} to noncreature spells — breaks ritual math | Creature removal |
| Ethersworn Canonist / Eidolon of Rhetoric | One noncreature spell per turn | Creature removal, bounce |
| Narset, Parter of Veils | Opponents can't draw extra cards — devastates draw engines | Planeswalker removal |
| Grafdigger's Cage / Rest in Peace | Prevents casting from graveyard — kills Past in Flames / Underworld Breach | Artifact/enchantment removal |

**Implication**: Storm builds should include **3–5 pieces of targeted removal** specifically capable of answering the above (particularly enchantment and creature removal). A storm deck with no answer to Rule of Law simply cannot function. Prioritize instant-speed removal (Nature's Claim, Abrupt Decay, Chain of Vapor, Snap) that can answer hate even while attempting to go off.

### 10. Power Level Assessment

- **Budget considerations**: Identify expensive staples vs. budget alternatives
- **Competitive viability**: Rate on scale (casual 1–3, focused 4–6, optimized 7–8, cEDH 9–10)
- **Meta considerations**: Assess matchup against common archetypes
- **Salt score**: Identify potentially unfun cards (extra turns, storm kills, stax)

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers**:

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). Spellslinger touches many — Rhystic Study, Mystic Remora, Mana Drain, Jeweled Lotus, the black tutors (Demonic/Vampiric/Imperial Seal/Grim), Underworld Breach, Thassa's Oracle, Aetherflux-adjacent pieces. **0 → B2 ceiling; 1–3 → B3; 4+ → B4.** (Sol Ring is *not* on the list.)
- **Combo / storm as the decisive lever**: This is the archetype's main bracket driver. A **reliable, early (≤ turn 6) two-card or storm kill** (Underworld Breach + Lion's Eye Diamond, Aetherflux loop, Isochron + Dramatic Reversal) is **Bracket 4** — and **Bracket 5 (cEDH)** if it's fast, protected, and tutor-dense. A slow, grindy storm/spell-value deck with **no infinite** and few Game Changers sits **Bracket 2–3**.
- **Mass land denial / chained extra turns**: barred from B2–3.
- **Tutor density**: Storm's high tutor counts (4–8) signal higher intent — weigh toward B4/B5 when paired with a fast finisher.

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + combo/storm line).

---

## Spell-slinger Quick Reference

| Criterion                         | Storm          | Spell-slinger (all)  | General Deck Reference |
|-----------------------------------|----------------|----------------------|------------------------|
| Lands                             | 31–34          | 34–37                | 36–38                  |
| Ramp sources (total)              | 10–14          | 10–13                | 10–14                  |
| — of which rituals                | 4–7            | 2–4                  | 0–1                    |
| Card draw/advantage               | 12–16          | 10–14                | 8–12                   |
| Cantrips (additive to above)      | 10–15          | 6–12                 | 2–6                    |
| Total card advantage package      | 22–30+         | 16–24+               | 10–18                  |
| Tutors                            | 4–8            | 2–5                  | 0–3                    |
| Interaction/removal               | 8–12           | 10–14                | 8–12                   |
| Creatures                         | 5–8            | 5–20                 | 20–35                  |
| Instants                          | 15–22          | 15–25+               | Varies by strategy     |
| Sorceries                         | 20–30          | 8–25                 | Varies by strategy     |
| Instants + Sorceries              | 40–50          | 28–50                | Varies by strategy     |
| Copy effects                      | 2–4            | 2–6                  | 0–2                    |
| Counterspells                     | 2–4            | 6–10                 | Varies                 |
| Spell recursion                   | 4–6            | 3–6                  | 0–3                    |
| Avg CMC (nonlands)                | ≤2.0           | 2.0–2.8              | 2.5–3.5                |

---

## Substyle Card Count Guidance

The ranges above span the full spellslinger archetype. Use this table to narrow targets based on your deck's substyle:

| Category             | Storm                  | Proactive (Copy/Burn) | Reactive (Control) | Hybrid              |
|----------------------|------------------------|-----------------------|---------------------|----------------------|
| Creatures            | 5–8                    | 5–10                  | 10–20               | 8–15                 |
| Instants             | 15–22                  | 15–25                 | 18–28               | 15–22                |
| Sorceries            | 20–30                  | 18–28                 | 8–14                | 12–20                |
| Combined I+S         | 40–50                  | 38–50                 | 28–38               | 32–40                |
| Counterspells        | 2–4                    | 2–5                   | 8–12                | 5–8                  |
| Copy effects         | 2–4                    | 4–6                   | 0–3                 | 2–4                  |
| Rituals              | 4–7                    | 3–5                   | 0–2                 | 1–3                  |
| Cantrips             | 10–15                  | 8–12                  | 6–10                | 6–10                 |
| Spell recursion      | 4–6                    | 4–6                   | 2–4                 | 3–5                  |
| Board wipes          | 1–2                    | 1–2                   | 3–4                 | 2–3                  |
| Tutors               | 4–8                    | 2–4                   | 2–4                 | 3–5                  |
| Hate removal (enchant/creature) | 3–5       | 2–4                   | 3–5                 | 3–5                  |
| Avg CMC (nonlands)   | ≤2.0                   | 2.0–2.5               | 2.3–3.0             | 2.0–2.8              |
| Land count           | 31–34                  | 33–36                 | 35–38               | 33–37                |

> **Note on ranges**: The individual instant and sorcery ranges represent the typical split between the two types; their minimum-to-minimum sum won't always equal the combined I+S minimum. A real deck distributes between the two types based on available cards, with the combined total being the more important target. Storm runs more sorceries because rituals, Past in Flames, Ad Nauseam, and recursion payoffs are predominantly sorceries.

---

## Common Pitfalls

Avoid these frequent spellslinger deckbuilding mistakes:

- **Spinning wheels**: Over-drawing without advancing toward a win. Cantrips and draw engines keep you alive but don't close games—ensure enough payoffs convert spell velocity into damage, tokens, or combo.
- **Commander dependency**: Over-reliance on the commander as the sole win condition. If your commander is removed repeatedly or locked out (e.g., Drannith Magistrate), the deck stalls. Run 2–4 backup payoffs in the 99.
- **Diluted spell density**: Too many non-spell permanents (creatures, artifacts, enchantments) reduce the density of instants/sorceries that trigger payoffs. Every non-spell inclusion should earn its slot by directly enabling or paying off the spell strategy.
- **No closer**: Insufficient finishers leading to long, grindy games. Combat damage alone rarely closes games for spellslinger; include combo lines, storm payoffs, or X spells to end games decisively.
- **Overvaluing cost reducers**: Running too many cost reducers (Goblin Electromancer, Medallions) that only benefit a fraction of the deck's spells. Audit how many spells actually have reducible generic mana before including these. In a typical spellslinger build, cost reducers affect roughly 50% of instants/sorceries—less impactful than they appear on paper.
- **Insufficient recursion**: Not running enough ways to rebuy spells from the graveyard. Spellslinger's graveyard is its second hand—without recursion (Snapcaster Mage, Past in Flames, Mizzix's Mastery, Underworld Breach), a failed combo attempt or counter war leaves the deck with no recovery. Target 3–6 recursion effects.
- **Top-heavy curve**: Including too many 5+ CMC payoff permanents (Thousand-Year Storm, Swarm Intelligence, Metallurgic Summonings) without enough cheap spells to chain into them. These cards are powerful but compete for the same turns as your commander. Limit high-CMC payoffs to 2–4 and ensure the rest of the deck can function without them.
- **Neglecting artifact/enchantment interaction**: Spellslinger is naturally strong against creatures (counterspells, bounce, damage) but weak against resolved problematic permanents like Rest in Peace, Drannith Magistrate, or Rule of Law. Include 2–3 answers for these.

#### Storm-Specific Pitfalls

- **Underestimating storm count needed**: Grapeshot at storm count 20 only deals 21 damage — not enough to kill a player at full life. Storm decks must either (a) rely on Guttersnipe/Coruscation Mage to chip away life during normal play and use Grapeshot as a closer, or (b) reach 40+ storm count, or (c) use Aetherflux Reservoir which scales better at lower counts. Audit your win condition against realistic storm counts before the deck is built.
- **Forgetting storm count resets each turn**: The entire chain must happen in a single turn. A broken combo attempt doesn't carry over. Ensure the deck has a recursion piece (Past in Flames, Underworld Breach) to restart the chain if disrupted, and enough protection (counterspells, Veil of Summer) to protect the go-off turn.
- **Missing the complete storm package**: Storm needs all four components — mana engine, card draw engine, graveyard recursion, and a finisher. A deck with only three of the four will stall. Verify each component has at least 2–3 redundant pieces.
- **Running too many high-CMC permanents on the storm plan**: Every expensive permanent (Thousand-Year Storm at 6 mana, Sphinx's Revelation at 3+) competes with going off that turn. Storm decks should commit to the go-off turn by keeping the curve extremely low (≤2.0 avg CMC); high-CMC permanents belong only if they're the actual win condition or a build-around.
- **Ignoring hate removal**: Not including enchantment/creature removal to answer Rule of Law, Eidolon of the Great Revel, or Thalia leaves the deck completely soft to these cards. Every storm deck should have at least 3 answers that can be cast at instant speed or from hand on the storm turn itself.
- **Treating storm like a regular spellslinger deck**: Storm is not a value deck that wins gradually — it is a combo deck that wins all at once. Evaluate it accordingly: tutor density, ritual count, and storm count thresholds matter more than incremental advantage.

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, substyle classification (Storm / Proactive / Reactive / Hybrid), key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above — include actual card counts for each category vs. target range
3. **Storm Package Assessment** *(Storm builds only)*: Evaluate the four storm components (mana engine, draw engine, graveyard recursion, finisher), identify the expected go-off turn, assess storm count vs. finisher thresholds, and flag any missing components
4. **Combo Lines Identified**: List any 2–4 card combo lines present in the deck (infinite mana, instant win, or strong loops) with the cards involved
5. **Recommendations**: Specific cards to add/cut with reasoning — include at least 5 add candidates and 5 cut candidates with justification
6. **Power Level & Bracket**: Estimated power level (1–10) **and** the Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + combo/storm line); compare to the substyle target ranges
7. **Red Flags**: Critical issues that could cause deck to fail — prioritize structural gaps over individual card choices
