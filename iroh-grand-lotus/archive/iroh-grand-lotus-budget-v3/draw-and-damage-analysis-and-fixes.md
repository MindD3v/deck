# Iroh, Grand Lotus — Draw & Damage Inconsistency: Analysis and Fixes

This document analyzes why the deck (v2/v3) experiences **inconsistent card draw** and **low damage output**, then provides concrete suggestions including the high-synergy cards you mentioned (Archmage of Runes, Manamorphose, Chakra Meditation, Secrets of the Dead), **Thousand-Year Storm**, and other damage/spell-leverage options.

---

## Part 1: Why Card Draw Feels Inconsistent

### Root Causes

1. **No cheap, unconditional draw at 1–2 CMC**  
   The deck has no **Consider**, **Opt**, or similar. The cheapest “draw cards” are:
   - **Introduction to Prophecy** (scry 2, draw 1) at 3 CMC
   - **Accumulate Wisdom / Cycle of Renewal** at 3 CMC (and conditional on controlling a Lesson)

   So when you’re **empty or behind**, there’s no early play that simply “draw 1–2” to smooth the curve or refill. You depend on hitting a 3 CMC burst or a wheel.

2. **Repeatable draw only works once the engine is on**  
   **Archmage Emeritus** and **Shared Roots** are strong, but they only generate cards **after** you’re already casting spells. They don’t help you find the *first* spell when you’re stalled. If you don’t have a draw engine on board and you’ve already used your burst draw, you can run out of gas.

3. **Filter/loot doesn’t grow hand size**  
   **Frantic Search**, **Gran-Gran** (tap), **Illuminate History**, **Cephalid Coliseum** (threshold), and **Baral** (on counter) are draw-then-discard or net-zero. They dig and fill the graveyard for Iroh/Underworld Breach but don’t increase hand size. That’s good for setting up, bad for “I need more cards in hand right now.”

4. **Burst draw is conditional or expensive**  
   **Teachings of the Archaics** needs an opponent ahead on cards. **Wheel of Misfortune** is number-guessing and can backfire. **Solstice Revelations** needs a stocked graveyard. So the “refill” options are not always reliable when you need them most.

**Summary:** Total draw *count* is in the 8–12 range, but the mix lacks **early, unconditional** draw and **graveyard-specific** draw that triggers when you flashback (Iroh’s main engine). That’s why draw feels inconsistent.

---

## Part 2: Why Damage Output Feels Low

### Root Causes

1. **Damage is mostly from “per spell” triggers, not raw burn**  
   You have five ping creatures (Coruscation Mage, Firebrand Archer, Kessig Flamebreather, Guttersnipe, plus Ral). Each spell = 1–2 damage per opponent. To close a game you need **many** spells in one turn. If you don’t chain spells (e.g. no cost reducers, no untappers), damage per turn stays low.

2. **No spell “multiplier”**  
   There’s no effect that **copies** your instants/sorceries (e.g. **Thousand-Year Storm**) or that turns “each spell” into “each spell twice” (Veyran doubles magecraft, but you only have one Veyran). So damage scales linearly with spells cast, not exponentially.

3. **Storm finishers need a full chain**  
   **Brain Freeze** and **Grapeshot** are your big wins, but they need a high storm count. Without a strong chain (cost reduction + mana + draw), you might cast only 3–5 spells and Grapeshot does 3–5 damage total — not enough to close.

4. **Ramp is at the high end; damage density is lower**  
   The deck runs ~10 ramp sources. That’s good for hitting Iroh (6 CMC) on curve but leaves fewer slots for extra damage sources (more pingers, more burn, or a copy effect like Thousand-Year Storm).

5. **Limited reusable burn**  
   **Combustion Technique** and **Iroh’s Demonstration** are Lessons (great with Iroh flashback {1}), but they’re the only repeatable burn. There’s no **Firebending Lesson** (2/5 damage, Lesson, flashback {1}) in the current list, and no direct “deal X to each opponent” burn that scales with spells cast.

**Summary:** Damage is trigger-based and linear. You need either **more spells per turn** (draw + cost reduction + mana) or **multiplication** (copy effects / extra triggers) or **more dedicated burn** (including Lesson burn with flashback {1}).

---

## Part 3: High-Synergy Cards You Mentioned

### Archmage of Runes (Archmagerunes)

- **What it does:** 5 CMC creature. Instant and sorcery spells cost {1} less. Whenever you cast an instant or sorcery, draw a card.
- **Why it helps:**  
  - **Draw:** Every spell (including flashbacks) draws a card → fixes “run out of gas” once you’re casting.  
  - **Damage:** Cost reduction lets you cast more spells per turn → more pings from Guttersnipe, Archer, etc.  
- **Trade-off:** 5 CMC is slow; you already have Baral, Goblin Electromancer, Gran-Gran. Adding a third cost reducer + draw is strong but competes with other 4–5 drops (Archmage Emeritus, Storm-Kiln Artist, etc.).  
- **Verdict:** **Strong include** if you want more draw + damage (via more spells). Good cut: **Stormcatch Mentor** (only +1/+1 per spell) or a higher-CMC, lower-impact card.

### Manamorphose (Metamorphose)

- **What it does:** 2 CMC instant. Add two mana of any one color. Draw a card.
- **Why it helps:**  
  - **Draw:** Cantrip that replaces itself and fixes mana.  
  - **Storm / damage:** Casting it counts as a spell (triggers magecraft, pings, storm count); the 2 mana can pay for the next spell. Excellent in a chain.  
- **Trade-off:** ~$3.50; no flashback from Iroh (it’s not a Lesson and you’re not casting from graveyard with it in gy in the same way). Still a net positive for consistency and storm turns.  
- **Verdict:** **Strong include** for smoothing mana, draw, and spell count. Cut: a low-impact spell (e.g. **Consider** if you add it, or **Basic Conjuration**).

### Chakra Meditation

- **What it does:** 2U enchantment. ETB: return up to one target instant or sorcery from your graveyard to hand. Whenever you cast an instant or sorcery, draw a card, then discard a card unless there are three or more Lesson cards in your graveyard.
- **Why it helps:**  
  - **Draw:** Repeatable draw on every instant/sorcery (like a weaker Archmage Emeritus with a discard downside).  
  - **Recursion:** ETB gets back a key spell from gy; great with Iroh (get back a Lesson or a finisher).  
  - **Lesson synergy:** With 3+ Lessons in gy, you don’t discard — so in a Lesson-heavy deck it’s often “whenever you cast instant/sorcery, draw a card.”  
- **Trade-off:** 3 CMC; discard can hurt when you don’t have 3+ Lessons in gy.  
- **Verdict:** **Strong include** for draw + recursion; fits Iroh and Lesson theme. Cut: **Shared Roots** (similar “pay 1 to draw on noncreature”) if you want to avoid redundancy, or a low-impact enchantment/sorcery.

### Secrets of the Dead

- **What it does:** 2U enchantment. Whenever you cast a spell **from your graveyard**, draw a card.
- **Why it helps:**  
  - **Directly fixes draw when it matters:** Iroh’s flashback and Underworld Breach both cast from graveyard. So every flashback/escape spell draws you a card. That turns your recursion engine into a draw engine and prevents running out of gas while chaining.  
- **Trade-off:** 3 CMC; only triggers on gy casts, so it’s dead before Iroh/Breach are online.  
- **Verdict:** **Excellent include** for this deck. It targets the exact moment (casting from gy) where you need more cards. Cut: **Shared Roots** (if you add Chakra Meditation too, you’d have three “draw on spell” effects — still ok) or a single burst draw you find redundant.

---

## Part 4: Thousand-Year Storm and Other Damage Options

### Thousand-Year Storm

- **What it does:** 4UR (6 CMC) enchantment. Whenever you cast an instant or sorcery spell, copy it for each other instant or sorcery you’ve cast **this turn**. You may choose new targets for the copies.
- **Why it helps:**  
  - **Damage multiplier:** The 3rd spell you cast is copied twice, the 4th three times, etc. So one Grapeshot or one burn spell late in the turn can deal 5–10+ damage.  
  - **Storm count:** Copies don’t add to storm count, but the *original* spells do; and you get multiple copies of Brain Freeze or Grapeshot, so you close games without needing a 20-spell chain.  
- **Trade-offs:** 6 CMC is heavy; you want it when you’re about to go off, not on curve. Doesn’t trigger “when you cast” (copies are not cast).  
- **Verdict:** **Strong include** if you want to “do damage” more decisively. Fits the spell-slinger plan and makes short chains lethal. Cut: a high-CMC card that doesn’t multiply (e.g. **Caldera Pyremaw** if you want to lean more into burn than combat) or a single ramp slot if you’re comfortable at 9 ramp.

### Other Damage / Spell-Leverage Options

| Card | CMC | Effect | Why it helps |
|------|-----|--------|--------------|
| **Firebending Lesson** | 1 | Lesson. 2 damage to creature; kicked 5. Flashback {1}. | Repeatable burn + removal; every cast/trigger counts; scales with Iroh. |
| **Longshot, Rebel Bowman** | 3 | Noncreature spells cost {1} less; 2 damage to each opponent per noncreature spell. | Cost reduction + extra 2 damage per spell; stacks with Guttersnipe. |
| **Sentinel Tower** | 4 | Whenever you cast instant/sorcery, deal damage equal to number of instants/sorceries in gy to any target. | Scales with graveyard; every spell in the chain adds to next trigger. |
| **Aetherflux Reservoir** | 4 | Gain 1 life per spell cast; pay 50 life to deal 50 to any target. | Life gain from spells; one-shot kill once you’ve cast enough. |
| **Bonus Round** | 3 | Copy each instant/sorcery you cast this turn (once). | One-turn multiplier; doubles damage from triggers and storm count. |

From the high-synergy list, **Longshot** and **Firebending Lesson** are the most on-theme and budget-friendly; **Thousand-Year Storm** is the biggest damage multiplier.

---

## Part 4.5: Lesson Cards That Fix Draw and Damage (Archetype Priority)

Since Iroh gives **every Lesson in your graveyard flashback {1}**, prioritizing Lesson cards for draw and damage fixes:

- Increases the number of spells you can replay for {1} each turn.
- Feeds **Gran-Gran** (cost reduction with 3+ Lessons in gy) and **Chakra Meditation** (no discard with 3+ Lessons in gy).
- Keeps the deck’s identity and power concentrated in the Lesson package.

Below are Lesson options that directly address draw or damage, plus how they compare to non-Lesson options.

### Lesson Options for Draw

| Card | CMC | Effect | Why it helps draw | Lesson-first? |
|------|-----|--------|-------------------|---------------|
| **Boomerang Basics** | 1 | Sorcery — Lesson. Return target nonland permanent to owner’s hand. If you controlled it, draw a card. | Cheapest Lesson that can draw; flashback {1} = repeatable bounce + cantrip when you bounce your own permanent (e.g. re-trigger ETB). Can also bounce an opponent’s threat without drawing. | **Yes** — better than Consider/Opt here: it’s a Lesson (flashback {1}), grows Lesson count, and is a 1 CMC play. |
| **Energybending** | 2 | Instant — Lesson. Lands you control gain all basic land types until EOT. Draw a card. | Fixes mana and draws; flashback {1} lets you fix again or just draw. Already in high-synergy list. | **Yes** — good if you want a second “draw + fix” Lesson; slightly redundant with land base but strong with Iroh. |
| **Introduction to Prophecy** | 3 | Sorcery — Lesson. Scry 2, then draw a card. | Already in deck. Reliable filter + draw; flashback {1} for repeatable scry+draw. | Keep. |
| **Waterbending Lesson** | 2 | Instant — Lesson. Target creature can’t be blocked this turn. Draw a card. | Already in deck. Cantrip + evasion; flashback {1}. | Keep. |

**True Ancestry (correction):** True Ancestry is **not** a pump spell. Correct text: **True Ancestry** — {1}{G} Sorcery — Lesson. “Return up to one target permanent card from your graveyard to your hand. Create a Clue token.” So it’s a Lesson that recurs a permanent and gives delayed draw (Clue: pay 2, sacrifice to draw). It already helps draw (via Clue) and is a Lesson with flashback {1}. The swap **True Ancestry → Boomerang Basics** is therefore a trade between two Lesson draw options: True Ancestry = 2 CMC, recursion + Clue (draw later for 2); Boomerang Basics = 1 CMC, bounce + **immediate** draw when you control the target, and more “cast a spell” triggers per mana. Prefer Boomerang if you want cheaper, immediate draw and more triggers; keep True Ancestry if you value graveyard recursion and the Clue more.

**Recommendation (draw, Lesson-first):** Add **Boomerang Basics** as the cheap Lesson cantrip. Optionally add **Energybending** if you want more draw + fixing and are happy to cut a non-Lesson draw/fixer.

### Lesson Options for Damage

| Card | CMC | Effect | Why it helps damage | Lesson-first? |
|------|-----|--------|----------------------|---------------|
| **Firebending Lesson** | 1 | Instant — Lesson. Kicker {4}. Deal 2 damage to target creature; if kicked, 5 instead. | Repeatable removal/burn; flashback {1} = 2 or 5 damage every time from gy. Triggers magecraft and pings. | **Yes** — best Lesson burn for Iroh; already in original swap table. |
| **Combustion Technique** | 2 | Instant — Lesson. Deals 2 + (Lessons in gy) to target creature; exile if it would die. | Already in deck. Scales with Lesson count; flashback {1}. | Keep. |
| **Iroh's Demonstration** | 2 | Sorcery — Lesson. Choose one: 1 to each opponent’s creature, or 4 to target creature. | Already in deck. Flexible; flashback {1}. | Keep. |
| **Reckless Blaze** | 5 | Sorcery — Lesson. Reckless Blaze deals 5 damage to each creature. Whenever a creature you control that was dealt damage this way dies this turn, add {R}. | Board wipe + mana when your creatures die. Flashback {1} = second sweep from gy. | **Situational** — strong when behind on board or when you have few creatures; bad when you’re ahead with many pingers. Optional add, not a replacement for Firebending Lesson. |

**Recommendation (damage, Lesson-first):** Add **Firebending Lesson** (keep in swap table). **Reckless Blaze** is an optional include for a second Lesson-based board wipe; cut only if you want a 5 CMC Lesson and can afford to lose your own creatures sometimes.

### Summary: Lesson vs Non-Lesson in the Swap Table

- **Cheap draw slot:** **Boomerang Basics** (Lesson) is a **better** option than Consider or Manamorphose when prioritizing the Lesson archetype: 1 CMC, flashback {1}, and grows Lesson count for Gran-Gran/Chakra Meditation.
- **Mana fix + draw:** **Energybending** (Lesson) can replace or supplement Manamorphose if you prefer a Lesson that fixes and draws and has flashback {1}; Manamorphose is still better for storm count and instant-speed mana in a chain.
- **Damage:** **Firebending Lesson** is already the best Lesson burn; keep it. **Reckless Blaze** is an optional Lesson for board wipe + damage when that’s desirable.
- **Non-Lesson keeps:** **Secrets of the Dead** and **Chakra Meditation** have no Lesson equivalents (they reward casting from gy and casting spells with 3+ Lessons). **Thousand-Year Storm** and **Longshot** remain the best non-Lesson damage multipliers; no Lesson does the same.

---

## Part 5: Suggested Fixes (Prioritized)

### A. Fix Draw Inconsistency

1. **Add 1 cheap unconditional draw or filter**  
   - **Consider** or **Opt** — early dig, fills gy for Iroh.  
   - **Faithless Looting** — draw 2 discard 2, flashback; fills gy and digs.  
   - **Manamorphose** — cantrip + mana fix + spell for triggers.

2. **Add draw that rewards casting from graveyard**  
   - **Secrets of the Dead** — draw on every flashback/escape. Best single card for “draw when I’m doing my Iroh thing.”  
   - **Chakra Meditation** — draw on every instant/sorcery (and ETB recursion); with 3+ Lessons in gy, no discard.

3. **Optional: Archmage of Runes**  
   - Cost reduction + draw per spell; more spells = more draw and more damage.

**Suggested adds (draw):** Secrets of the Dead, Chakra Meditation, and either Manamorphose or Consider.  
**Suggested cuts (for draw):** One conditional burst draw (e.g. **Teachings of the Archaics** if it often whiffs) or **Shared Roots** if you add both Chakra Meditation and Secrets of the Dead.

### B. Fix Damage Output

1. **Add a multiplier**  
   - **Thousand-Year Storm** — copy each instant/sorcery for each prior one this turn; makes short chains lethal.

2. **Add more “per spell” damage or reusable burn**  
   - **Longshot, Rebel Bowman** — cost reduction + 2 damage per noncreature spell.  
   - **Firebending Lesson** — Lesson, 2/5 damage, flashback {1}; repeatable burn.

3. **Optional: Sentinel Tower or Bonus Round**  
   - Tower scales with gy; Bonus Round doubles one turn.

**Suggested adds (damage):** Thousand-Year Storm, Longshot, Firebending Lesson.  
**Suggested cuts (for damage):** One ramp (e.g. **Rampant Growth** or **Fellwar Stone**), and optionally **Stormcatch Mentor**.

### C. Combined Swap Table (Draw + Damage)

Two versions: **Lesson-prioritized** (maximize Lesson count and flashback {1}) and **original** (mix of Lesson and non-Lesson). Prefer the Lesson table when you want to lean into the Lesson archetype.

#### C1. Lesson-Prioritized Swap Table (recommended when prioritizing Lessons)

| Cut | Add | Focus | Why this over original |
|-----|-----|--------|-------------------------|
| **Shared Roots** | **Secrets of the Dead** | Draw when casting from gy. | Same as original; no Lesson alternative. |
| **Teachings of the Archaics** or **Basic Conjuration** | **Chakra Meditation** | Draw + recursion; 3+ Lessons = no discard. | Same as original; Chakra rewards Lesson count. |
| **True Ancestry** or **Basic Conjuration** | **Boomerang Basics** | Cheap Lesson cantrip; bounce + draw when you control target; flashback {1}. | **Better for archetype:** 1 CMC vs True Ancestry’s 2; immediate draw when bouncing your own permanent vs True Ancestry’s Clue (pay 2 later). See *True Ancestry correction* below. |
| **Stormcatch Mentor** | **Archmage of Runes** | Cost reduction + draw per spell. | Same as original. |
| **Rampant Growth** | **Longshot, Rebel Bowman** | Damage per spell + cost reduction. | Same; no Lesson replacement for Longshot. |
| **Fellwar Stone** | **Firebending Lesson** | Reusable Lesson burn, flashback {1}. | Same; Firebending is the key Lesson damage add. |
| **Caldera Pyremaw** or 1 ramp | **Thousand-Year Storm** | Copy spells; damage multiplier. | Same; no Lesson copy effect. |
| *(Optional)* **Cycle of Renewal** or **Illuminate History** | **Energybending** | Lesson: fix lands + draw; flashback {1}. | Adds another Lesson that draws; optional if you want more Lesson density over a burst draw. |

**Lesson-prioritized picks:** Secrets of the Dead, Chakra Meditation, **Boomerang Basics** (instead of Manamorphose/Consider), Archmage of Runes, Longshot, Firebending Lesson, Thousand-Year Storm. Optional: Energybending, Reckless Blaze.

#### C2. Original Swap Table (non-Lesson options for cheap draw)

| Cut | Add | Focus |
|-----|-----|--------|
| **Shared Roots** | **Secrets of the Dead** | Draw when casting from gy (Iroh flashback). |
| **Teachings of the Archaics** or **Basic Conjuration** | **Chakra Meditation** | Draw + recursion; Lesson synergy. |
| **Consider** (if not in list) or **Basic Conjuration** | **Manamorphose** | Cantrip + mana + spell count. |
| **Stormcatch Mentor** | **Archmage of Runes** | Cost reduction + draw per spell. |
| **Rampant Growth** | **Longshot, Rebel Bowman** | Damage per spell + cost reduction. |
| **Fellwar Stone** | **Firebending Lesson** | Reusable Lesson burn, flashback {1}. |
| **Caldera Pyremaw** or 1 ramp | **Thousand-Year Storm** | Copy spells; big damage multiplier. |

#### Evaluation: When to Use Which Table

- **Use C1 (Lesson-prioritized)** when you want to: maximize Lesson count for Gran-Gran and Chakra Meditation, have more spells with flashback {1}, and keep the deck’s Lesson identity strong. **Boomerang Basics** replaces Manamorphose/Consider in the “cheap draw” slot; you trade instant-speed mana fixing (Manamorphose) for a Lesson that’s reusable for {1} and supports the rest of the Lesson package.
- **Use C2 (original)** when you want: maximum storm/chain potential from **Manamorphose** (instant, adds 2 mana + draw) or the simplest early dig from **Consider**. You still add Firebending Lesson and the other non-Lesson pieces (Secrets of the Dead, Chakra Meditation, Longshot, Thousand-Year Storm).
- **Hybrid:** Use C1 but add **Manamorphose** in place of another low-impact card (e.g. Reenact the Crime or a second burst draw) if you want both the Lesson package and one strong storm cantrip.

You don’t have to do all swaps; pick by priority:

- **Draw first (Lesson):** Secrets of the Dead, Chakra Meditation, **Boomerang Basics** (or Manamorphose if not prioritizing Lessons).  
- **Damage first:** Thousand-Year Storm, Longshot, Firebending Lesson.  
- **High-synergy bundle:** Archmage of Runes, Chakra Meditation, Secrets of the Dead, **Boomerang Basics** or Manamorphose, Thousand-Year Storm, Longshot, Firebending Lesson, with the cuts above.

---

## Part 6: Summary

- **Draw inconsistency** comes from: no early unconditional draw, repeatable draw that only works after you’re casting, and no draw that specifically rewards casting from graveyard (flashback/escape).  
  **Fixes:** Secrets of the Dead, Chakra Meditation, and either **Boomerang Basics** (Lesson-prioritized) or Manamorphose/Consider.

- **Damage struggle** comes from: damage being linear (one spell = one trigger), no copy effect, and ramp taking slots that could be damage.  
  **Fixes:** Thousand-Year Storm, Longshot, Firebending Lesson (and optionally Reckless Blaze or Sentinel Tower / Bonus Round).

- **Lesson archetype:** When prioritizing Lessons, use **Part 4.5** and **Table C1**. Prefer **Boomerang Basics** over Consider/Manamorphose for the cheap-draw slot; consider **Energybending** and **Reckless Blaze** as optional Lesson adds. Non-Lesson keeps: Secrets of the Dead, Chakra Meditation, Thousand-Year Storm, Longshot.

Adding **Archmage of Runes, Chakra Meditation, Secrets of the Dead**, **Boomerang Basics** (or Manamorphose), plus **Thousand-Year Storm**, **Longshot**, and **Firebending Lesson**, with the suggested cuts, will make draw more consistent when you’re flashing back and will make your spell chains deal significantly more damage. Use the Lesson-prioritized table (C1) when you want to maximize the Lesson package.
