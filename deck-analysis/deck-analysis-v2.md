# Commander Deck Analysis Instructions (v2.0)

> [!NOTE]
> This is an updated analysis framework based on modern Commander best practices (2024-2025 standards). It emphasizes consistency, mana curve efficiency, and dynamic testing ("goldfishing").

## Phase 0: Deep Familiarization (Prerequisites)

Before analyzing numbers, you must understand the _intent_ of the deck.

### Step 1: Oracle & Errata Check

- **Don't trust the card image alone.** Older cards often have Oracle text that differs significantly from printed text.
- Check for recent errata (e.g., creature type updates, phrasings).
- Understand specific mechanic interactions (e.g., how _Mutate_ works with the Commander, specific timing of _Triggers_).

### Step 2: The "Tagging" Process (Mental or Digital)

Group cards by their _primary_ function. A card can only fill ONE primary slot for statistical analysis (e.g., _Cryptic Command_ is usually counted as Interaction, not Draw).

- **Ramp**: Mana positive sources.
- **Draw**: Accrues card advantage (net +1 or better).
- **Interaction**: Removes/stops opponent threats.
- **Protection**: Saves your board/life.
- **Tutor**: Finds specific cards.
- **Synergy/Wincon**: Advance your specific gameplan.

---

## Phase 1: The "99" Foundation (Statistical Analysis)

Benchmarks are for a standard, consistent casual-to-focused deck.

### 1. Mana Base (Target: 36-38 Lands + MDFCs)

_Modern theory prioritizes hitting land drops every turn for the first 4-5 turns._

- **Land Count**:
  - **Standard**: 36-38 lands.
  - **Landfall/High CMC**: 38-40+ lands.
  - **Low Curve (<2.5 avg) / High Ramp**: 33-35 lands (Risky).
- **MDFCs**: Modal Double-Faced Cards (e.g., _Bala Ged Recovery_) count as ~0.5 lands.
- **Color Production**: Do colored sources match the pip density? (e.g., A deck with `RRR` costs needs more Red sources than one with only `1R`).

### 2. Velocity & Acceleration

#### Ramp (Target: 10-12 Sources)

_Goal: Cast spells 1-2 turns ahead of curve._

- **Efficiency Rule**: Prioritize 2-CMC ramp (_Nature's Lore_, _Arcane Signet_, _Talismans_) over 3-CMC rocks (_Commander's Sphere_) unless the 3-CMC option provides critical synergy.
- **Curve Impact**: If your Commander costs 4 mana, 2-CMC ramp is critical to cast them on Turn 3.

#### Card Draw (Target: 10-12 Sources)

_Goal: Never run out of gas._

- **Engines (Repeatable)**: _Rhystic Study_, _The One Ring_, _Beast Whisperer_. (Aim for 3-4).
- **Burst (One-shot)**: _Night's Whisper_, _Fact or Fiction_. (Aim for 6-8).
- **Cantrips**: _Ponder_, _Brainstorm_. These are _selection_, not advantage, unless you have specific synergy. They do not count towards the "10-12" advantage slots.

### 3. Interaction Package (Target: 10-12 Single / 2-3 Wipes)

_Goal: Stop opponents from winning or disrupting you._

- **Instant Speed**: Critical. Sorcery speed removal is often too slow for modern EDH.
- **Board Wipes**: 2-3 is usually sufficient. Too many clog hands; too few leaves you overrun.
- **Protection**: _Teferi's Protection_, _Heroic Intervention_. Count these as interaction pieces that "counter" removal.

---

## Phase 2: Structural Analysis

### 4. Mana Curve "Bell Shape"

- **The Peak**: The highest density of cards should be at **2 and 3 CMC**.
- **The Tail**: Cards costing 5+ must be _game-ending_ or _game-saving_ bombs.
- **Action**: Check the visual mana curve. Is it flat? Is it top-heavy (too many 6+ drops)? Modern decks lean lower to double-spell on later turns.

### 5. Strategy & Win Conditions

- **Primary Wincon**: Clearly defined? (e.g., "Combat damage," "Thassa's Oracle combo," "Aristocrats drain").
- **Tutors vs. Variance**: Does the deck want to tutor for the same win every time (Linear), or draw into synergy pieces (Adaptive)?
- **Commander Dependency**: Does the deck function if the Commander is removed 3 times? (If no, protection count must increase).

---

## Phase 3: Dynamic Analysis ("Goldfishing")

_Do not skip this phase. Numbers lie; hands don't._
**Simulate 5-10 Starting Hands:**

1.  **Mulligan Check**:
    - Can you keep an average 7?
    - If you mulligan to 6, does the deck recover?
2.  **Turn 1-3 Consistency**:
    - Do you have a play on Turns 1, 2, or 3? (Ramp, Setup, Early Blocker).
    - "Draw-Land-Go" for 3 turns is a failure state in modern magic.
3.  **Color Fixing**:
    - Did you have the right colors to cast your spells on curve?

---

## Output Format for Analysis

### 1. The "Vitals" Verification

| Category    | Count | Target | Status   | Notes               |
| :---------- | :---- | :----- | :------- | :------------------ |
| **Lands**   | #     | 36-38  | 🟢/🟡/🔴 | Includes MDFCs?     |
| **Ramp**    | #     | 10-12  | 🟢/🟡/🔴 | Mostly 2cmc?        |
| **Draw**    | #     | 10-12  | 🟢/🟡/🔴 | Engine vs Burst mix |
| **Removal** | #     | 10-12  | 🟢/🟡/🔴 | Instant speed?      |
| **Wipes**   | #     | 2-3    | 🟢/🟡/🔴 |                     |

### 2. Executive Summary

- **Archetype**: (e.g., Midrange, Artifact-Combo).
- **Power Level Estimate**: (Casual / Focused / Optimized / High Power / cEDH).
- **Commander Bracket (1–5)**: WotC 2025 bracket — see the primer below. State the bracket **alongside** the power estimate plus a one-line pregame statement (bracket + Game Changer count + combos).
- **Key Strength**: One sentence on what the deck does best.
- **Critical Weakness**: The biggest risk factor (e.g., "Folds to graveyard hate", "Slow mana base").

#### Commander Bracket Primer (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign one alongside the power estimate.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers**: count [Game Changers](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta) (0 → B2 ceiling, 1–3 → B3, 4+ → B4; **Sol Ring is *not* on the list**); check for early two-card infinite combos (→ B4), mass land denial and chained extra turns (barred from B2–3), and heavy single-line tutoring. **Rough map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5.

### 3. "Goldfish" Report

- _Observations from simulated hands (e.g., "Often flooding out", "Struggles to find Blue mana early")._

### 4. Recommended Action Plan

- **Cuts**: Identify the weakest links (Low synergy, inefficient cost).
- **Adds**: Suggest replacements to fix the numbers (e.g., "Cut _3-mana Rock_ for _2-mana Rock_").
