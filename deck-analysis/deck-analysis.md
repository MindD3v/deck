# Commander Deck Analysis Instructions

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate (ETB, upkeep, combat, etc.)
- **Timing restrictions**: Instant vs sorcery speed, activated abilities
- **Cost requirements**: Mana costs, additional costs, or restrictions
- **Interaction patterns**: How the card typically interacts with other common cards
- **Win conditions**: Whether the card directly wins games or enables wins

### Step 3: Card Relationship Mapping

- Identify obvious synergies between cards (combos, enabler-payoff relationships)
- Note cards that support the commander specifically
- Recognize card packages (e.g., aristocrats package, reanimator package, voltron support)
- Understand how different cards interact across game phases

### Step 4: Archetype Recognition

Based on card behavior patterns, identify the deck's archetype:

- **Combo**: Infinite or near-infinite loops
- **Aggro**: Low curve, efficient creatures, combat-focused
- **Control**: Interaction-heavy, long game
- **Midrange**: Value creatures and efficient spells
- **Stax**: Resource denial and prison effects
- **Tribal**: Creature type synergy
- **Voltron**: Commander damage focus
- **Aristocrats**: Sacrifice synergies
- **Spell-slinger**: Instant/sorcery focused
- **Other**: Specialized strategies

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify the critical turns where the deck wants to execute its strategy
- Recognize protection/disruption elements and what they're protecting against
- Understand the deck's resilience mechanisms

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria

### 1. Mana Base Analysis (36-38 lands typical)

- **Land count**: Verify total lands fall within 33-40 range (36-38 optimal for most decks)
- **Color distribution**: Calculate color pip requirements across the deck and ensure land color production matches demand
- **Mana fixing**: Count dual lands, fetch lands, shock lands, triomes, and other color-fixing sources
- **Utility lands**: Identify lands with non-mana abilities and assess their synergy with deck strategy
- **Basic land ratio**: Ensure sufficient basics for fetch lands and basic land tutors

### 2. Mana Ramp Assessment (Target: 8-12 sources)

- **Ramp count**: Total number of cards that accelerate mana (artifacts, creatures, enchantments, spells)
- **Ramp curve**: Analyze CMC distribution of ramp (ideal: majority at 2 CMC)
- **Ramp type distribution**:
  - Land ramp (Cultivate, Rampant Growth, etc.)
  - Artifact ramp (Sol Ring, Arcane Signet, Talismans, Signets)
  - Creature ramp (mana dorks, Solemn Simulacrum)
- **Commander-specific ramp**: Assess if ramp helps cast commander efficiently

### 3. Card Draw & Card Advantage (Target: 8-12 sources)

- **Draw engine count**: Number of repeatable card draw sources
- **Burst draw**: One-time card draw spells
- **Card advantage type**:
  - Pure draw (Rhystic Study, Mystic Remora)
  - Looting/filtering (Faithless Looting)
  - Tutors (count separately)
  - Recursion from graveyard
- **Draw curve**: When card advantage comes online relative to game plan

### 4. Interaction & Removal (Target: 8-12 pieces)

- **Targeted removal count**: Single-target creature/permanent removal
- **Board wipes**: Mass removal effects
- **Counterspells**: Number and efficiency (hard counters vs conditional)
- **Artifact/Enchantment removal**: Specific answers to problematic permanents
- **Instant-speed interaction**: Percentage of removal available at instant speed
- **Flexibility**: Multi-purpose removal (Generous Gift, Beast Within)

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Clearly identify the main path to victory
- **Backup win conditions**: Alternative routes if primary is disrupted
- **Win condition density**: Number of cards that directly contribute to winning
- **Plan A vs Plan B**: Assess if deck can pivot strategies
- **Average turns to win**: Estimate goldfish speed (turn 6-8 for casual, turn 4-6 for competitive)

### 6. Synergy & Card Quality

- **Commander synergy**: Percentage of deck that synergizes with commander
- **Internal synergy**: How well non-commander cards work together
- **"Dead cards"**: Identify cards that are poor without synergy pieces
- **Card efficiency**: Evaluate individual card power level and CMC efficiency
- **Tutors**: Count and assess tutor package for consistency

### 7. Mana Curve Distribution

- **CMC breakdown**: Count cards at each converted mana cost (0-7+)
- **Average CMC**: Calculate average (excluding lands), target 2.5-3.5 for most decks
- **Curve shape**: Assess if curve supports strategy (aggro: low curve, control: higher acceptable)
- **Top-end threats**: Verify presence of impactful high-CMC finishers if strategy requires

### 8. Card Type Balance

- **Creature count**: Typical range 20-35 depending on strategy
- **Instant/Sorcery ratio**: Balance between reactive and proactive spells
- **Artifacts**: Including mana rocks and utility artifacts
- **Enchantments**: Including value engines and removal
- **Planeswalkers**: If present, assess their role
- **Overall balance**: Ensure deck isn't over-committed to one card type (vulnerability to specific hate)

### 9. Resilience & Protection

- **Commander protection**: Cards that protect commander (Lightning Greaves, boots, counterspells)
- **Graveyard interaction**: Both using your graveyard and stopping opponents'
- **Recursion**: Ability to recover from board wipes or removal
- **Combo protection**: For combo decks, redundancy and protection for key pieces

### 10. Power Level Assessment

- **Budget considerations**: Identify expensive staples vs budget alternatives
- **Competitive viability**: Rate on scale (casual 1-3, focused 4-6, optimized 7-8, cEDH 9-10)
- **Meta considerations**: Assess matchup against common archetypes
- **Salt score**: Identify potentially unfun cards (mass land destruction, extra turns, stax)

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** for matchmaking and pre-game alignment (the system is in beta; **deckbuilding intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score above.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors used sparingly |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

Evaluate these **bracket levers**:

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta) (e.g., Cyclonic Rift, Rhystic Study, Smothering Tithe, Demonic/Vampiric Tutor, Jeweled Lotus, Mana Vault, The Great Henge, Fierce Guardianship, Dockside Extortionist). **0 → Bracket 2 ceiling; 1–3 → Bracket 3; 4+ → Bracket 4.** Note: **Sol Ring is *not* on the list.**
- **Two-card infinite combos**: Present at all? Do they come online early (before ~turn 6–7)? Early, reliable two-card infinites push to Bracket 4; slow/late or "soft" loops are acceptable at Bracket 3.
- **Mass land denial**: Armageddon, Ravages of War, Winter Orb, Stasis, Back to Basics → not allowed in Brackets 2–3.
- **Extra turns**: One-off is fine; **chaining/looping** extra-turn spells → Bracket 4+.
- **Tutor density**: Heavy tutoring toward one line signals higher intent even at equal card power.

**Rough 1–10 ↔ bracket map**: 1–3 ≈ Bracket 1–2, 4–6 ≈ Bracket 2–3, 7–8 ≈ Bracket 4, 9–10 ≈ Bracket 5. Always report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + any combos).

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating and key strengths/weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above
3. **Recommendations**: Specific cards to add/cut with reasoning
4. **Power Level & Bracket**: Estimated 1–10 power level **and** the Commander Bracket (1–5), with a one-line pregame bracket statement (bracket, Game Changer count, combos), each justified
5. **Red Flags**: Critical issues that could cause deck to fail
