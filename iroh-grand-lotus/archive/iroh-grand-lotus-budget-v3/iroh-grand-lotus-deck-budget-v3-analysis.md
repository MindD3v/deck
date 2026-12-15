# Iroh, Grand Lotus Budget V3 — Spell-slinger Deck Analysis

This document applies the **Spell-slinger Archetype** analysis criteria from `deck-analysis-spell-slinger.md` to the Iroh Grand Lotus Budget V3 deck.

---

## 1. Executive Summary

**Overall viability: Good (7/10 for a budget spell-slinger).** The deck is coherent, commander-synergistic, and fits the spell-slinger template with a clear plan: cost reduction + “per spell” payoffs (damage, draw, treasures) and graveyard recursion via Iroh’s flashback. Strengths include a solid land base, strong ramp mix, many damage triggers, and recursion (Iroh, Underworld Breach, Secrets of the Dead). Weaknesses are **low counterspell count** (3 vs. typical 6–10), **instant+sorcery count at the low end** (37 vs. 35–50+), and **average CMC** slightly above the 2.0–2.8 target. The deck can win via storm (Grapeshot/Brain Freeze), incremental burn (Guttersnipe-style triggers), or Thousand-Year Storm copies, with a hybrid proactive/reactive style.

**Key strengths:** Commander synergy, Lesson + flashback engine, multiple cost reducers, good ramp and draw count, recursion and protection.

**Key weaknesses:** Few counterspells, no cheap unconditional cantrips (e.g. Opt/Consider), and interaction slightly light for a reactive game.

---

## 2. Detailed Breakdown

### Phase 0: Card Set Familiarization (Summary)

- **Commander:** Iroh, Grand Lotus (4 CMC, GUR). Firebending 2; during your turn, non-Lesson instants/sorceries in graveyard have flashback equal to mana cost; Lesson cards in graveyard have flashback {1}. Central to the plan: enables recursion and makes Lessons very efficient.
- **Deck identity:** Temur (GUR). Wins via storm, burn triggers, and/or copied spells. Payoff creatures (Guttersnipe, Archmage Emeritus, Storm-Kiln Artist, Coruscation Mage, etc.) pair with high instant/sorcery count and cost reducers (Baral, Goblin Electromancer, Gran-Gran, Longshot, Archmage of Runes, Ral).
- **Spell packages:** Lessons (flashback {1} with Iroh), storm (Brain Freeze, Grapeshot), wheels (Windfall, Wheel of Misfortune), recursion (Underworld Breach, Secrets of the Dead, Chakra Meditation), tutors (Elemental Teachings).
- **Archetype:** Spell-slinger, **hybrid** — some reactive (counters, removal) and strong proactive turns (chain spells, storm, Thousand-Year Storm).

---

### 1. Mana Base Analysis

| Metric | Result | Target (Spell-slinger) | Notes |
|--------|--------|------------------------|-------|
| Land count | **37** | 34–37 | In range. |
| Basics | 21 (7 Forest, 6 Island, 8 Mountain) | Enough for fetches/tutors | Good for Nature's Lore, Three Visits, Farseek. |
| Dual/fixing | 16 nonbasic | — | Breeding Pool, Stomping Ground, Ketria Triome, Rejuvenating Springs, Spire Garden, Training Center, Command Tower, Exotic Orchard, pain/slow lands (Shivan Reef, Yavimaya Coast, Karplusan Forest, Willowrush/Thornspire/Riverpyre Verge). |
| Utility lands | 2 | — | Alchemist's Refuge (flash), Cephalid Coliseum (threshold draw/discard). |

**Verdict:** Mana base is **solid**. Color access supports GUR; utility lands support spell-heavy play. No issues.

---

### 2. Mana Ramp Assessment

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Ramp sources | **9** | 8–11 | In range. |
| At 2 CMC | 6 of 9 | Majority at 2 | Farseek, Nature's Lore, Three Visits, Arcane Signet, Talisman of Creativity, Talisman of Curiosity. |
| At 1 CMC | 1 | — | Sol Ring. |
| At 3 CMC | 2 | — | Basalt Monolith, Environmental Sciences (Lesson, finds basic). |

**Breakdown:**
- **Artifact (5):** Sol Ring, Arcane Signet, Basalt Monolith, Talisman of Creativity, Talisman of Curiosity.
- **Spell (4):** Farseek, Nature's Lore, Three Visits, Environmental Sciences.

**Verdict:** Ramp is **good**. Mostly 2 CMC rocks and land tutors; no creature ramp, which fits spell-slinger. Helps cast Iroh on curve and chain spells later.

---

### 3. Card Draw & Card Advantage

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Draw/advantage sources | **~12–14** | 10–14 | In range. |

**Repeatable / engine:**
- Archmage Emeritus (magecraft: draw per instant/sorcery cast or copy).
- Chakra Meditation (draw then discard per instant/sorcery unless 3+ Lessons in graveyard; ETB rebuy instant/sorcery from graveyard).
- Secrets of the Dead (draw whenever you cast a spell from graveyard — Iroh flashback, Underworld Breach).

**Burst / one-shot:**
- Accumulate Wisdom (2–3 cards if you control a Lesson).
- Windfall, Wheel of Misfortune (wheels).
- Frantic Search (draw 2, discard 2, untap 3 lands).
- Illuminate History (discard any number, draw that many; optional Spirit if 7+ in graveyard).
- Introduction to Prophecy (scry 2, draw 1).
- Solstice Revelations (exile until nonland, may cast if MV < Mountains; flashback {6}{R}).

**Cantrips / filter:**
- Abandon Attachments, Energybending, Waterbending Lesson (draw a card).
- Boomerang Basics (draw if you controlled the permanent).
- Veil of Summer (conditional draw).

**Tutor:** Elemental Teachings (instant or sorcery to hand).

**Verdict:** Draw count is **good**. Mix of engines (Archmage Emeritus, Chakra Meditation, Secrets of the Dead), burst, and cantrips. Lack of 1 CMC unconditional cantrips (Opt/Consider) is a known trade-off; wheels and Lessons help refill.

---

### 4. Interaction & Removal

| Metric | Result | Target | Notes |
|--------|--------|--------|-------|
| Counterspells | **3** | 6–10 | **Low.** Counterspell, Negate, Swan Song. |
| Targeted removal | **8+** | — | Abandon Attachments, Combustion Technique, Firebending Lesson, Introduction to Annihilation, Iroh's Demonstration, Nature's Claim, Zuko's Exile, Boomerang Basics. |
| Board wipes | **1** | 2–4 | Blasphemous Act only. |
| Artifact/enchantment | 2+ | — | Abandon Attachments, Nature's Claim. |

**Verdict:** **Weak spot.** Only 3 counterspells (spell-slinger often wants 6–10) and 1 board wipe. Targeted removal is fine; adding 2–3 more counters (e.g. Negate #2, Dispel, Arcane Denial) and one more wipe (e.g. Chain Reaction, Blasphemous Act backup) would improve resilience and protection for key turns.

---

### 5. Win Conditions & Game Plan Coherence

| Element | Result |
|---------|--------|
| Primary win | **Storm / burn** — Grapeshot, Brain Freeze (storm); Guttersnipe, Firebrand Archer, Coruscation Mage, Kessig Flamebreather, Longshot (per-spell damage). |
| Multiplier | Thousand-Year Storm (copy each instant/sorcery for each prior one this turn). |
| Backup | Mascot Exhibition (tokens); Overwhelming Victory / True Ancestry (big creature); Balmor + trample. |
| Plan A vs B | Plan A: cost reduction + chain spells + storm or pings. Plan B: grind with recursion (Iroh, Underworld Breach), wheels, and value. |
| Combat | Secondary; tokens and pumped creatures can close. |

**Verdict:** **Coherent.** Multiple paths (storm, incremental burn, copies, tokens/combat). Game plan matches a spell-slinger hybrid.

---

### 6. Synergy & Card Quality

| Element | Result |
|---------|--------|
| Commander synergy | **High.** Most nonlands are instants/sorceries or payoff creatures; Lessons get flashback {1}; Iroh’s flashback feeds Secrets of the Dead and Chakra Meditation. |
| Internal synergy | Cost reducers (Baral, Goblin Electromancer, Gran-Gran, Longshot, Archmage of Runes, Ral) + high spell count; magecraft (Archmage Emeritus, Storm-Kiln Artist, Veyran) + cast triggers; storm and Thousand-Year Storm with cheap spells. |
| “Dead” cards | Few; Overwhelming Victory / True Ancestry are situational but fine as finishers. |
| Tutors | Elemental Teachings (instant/sorcery); no combo tutor. |

**Verdict:** **Strong** commander and internal synergy. Card quality is good for a budget list.

---

### 7. Mana Curve Distribution

Approximate **nonland** CMC breakdown (using CMC from deck list; Fractal Summoning as X+2, treated as ~3 for average):

| CMC | Count | Cards (examples) |
|-----|-------|-------------------|
| 1 | 7 | Sol Ring, Gran-Gran, Nature's Claim, Swan Song, Veil of Summer, Firebending Lesson, Boomerang Basics |
| 2 | 23 | Most ramp, counters, cantrips, pingers, Talismans, etc. |
| 3 | 18 | Accumulate Wisdom, Frantic Search, Ral, Underworld Breach, Windfall, Wheel, etc. |
| 4 | 5 | Archmage Emeritus, Elemental Teachings, Illuminate History, Longshot, Storm-Kiln Artist |
| 5 | 4 | Archmage of Runes, Introduction to Annihilation, Overwhelming Victory, True Ancestry |
| 6 | 1 | Thousand-Year Storm |
| 7 | 1 | Mascot Exhibition |
| 9 | 1 | Blasphemous Act |

- **Average CMC (nonland):** ~**(7×1 + 23×2 + 18×3 + 5×4 + 4×5 + 6 + 7 + 9) / 60 ≈ 2.82.**
- **Target (spell-slinger):** 2.0–2.8 — **slightly above** but acceptable; many 2–3 CMC spells.
- **Top end:** Thousand-Year Storm, Mascot Exhibition, Blasphemous Act are appropriate finishers/answers.

**Verdict:** Curve is **good**. Slightly high average due to a few 5–9 CMC cards; density at 1–3 CMC supports chaining.

---

### 8. Card Type Balance (Spell-slinger Specific)

| Type | Count | Target (Spell-slinger) | Notes |
|------|-------|------------------------|-------|
| Creatures | **13** | 5–18 | In range (Iroh + 12 others). Mix of payoff (Guttersnipe, Archmage Emeritus, Storm-Kiln Artist, Veyran) and enablers (Baral, Goblin Electromancer, Gran-Gran, Longshot, Archmage of Runes, Ral). |
| Instants | **15** | 15–25+ | At low end. |
| Sorceries | **22** | 15–25+ | In range. |
| **Instant + Sorcery** | **37** | 35–50+ | At low end of range; could add 3–5 more for triggers and chains. |
| Artifacts | **7** | 8–15 | Slightly low; mostly ramp and boots. |
| Enchantments | **4** | 3–8 | In range (Chakra Meditation, Secrets of the Dead, Thousand-Year Storm, Underworld Breach). |

**Verdict:** Balance is **acceptable**. Instant+sorcery count is at the minimum for the archetype; adding a few more instants (e.g. cantrips or counters) would strengthen the deck without losing focus.

---

### 9. Resilience & Protection

| Element | Result |
|---------|--------|
| Commander protection | Lightning Greaves, Swiftfoot Boots; Veil of Summer vs blue/black; 3 counterspells. |
| Graveyard use | Iroh (flashback), Underworld Breach (escape), Chakra Meditation (ETB rebuy), Secrets of the Dead (draw on cast from graveyard). |
| Recursion | Strong; recovery from wipes possible via recursion and wheels. |
| Redundancy | Multiple cost reducers and damage triggers; two storm finishers. |

**Verdict:** **Good** recursion and protection; **counterspell count** is the main gap for protecting combo/storm turns.

---

### 10. Power Level Assessment

| Factor | Assessment |
|--------|------------|
| Budget | Budget-conscious; some reprints (e.g. Underworld Breach, Ketria Triome) are higher end. |
| Power level | **~5–6 / 10** (focused, budget spell-slinger). Can win turn 6–8+ with a good draw; not tuned for turn 4–5. |
| Meta | Good into slower and midrange tables; light on counters for heavy stack wars. |
| Salt | Storm and wheels can feel strong; no extra turns or hard stax. |

---

## 3. Recommendations

### Add (priority)

1. **2–3 more counterspells** (target 5–6 total). Examples: **Dispel**, **Arcane Denial**, **Negate** (second copy if allowed), **An Offer You Can't Refuse**, or **Red Elemental Blast** / **Pyroblast** in meta with blue.
2. **1–2 cheap cantrips** (1 CMC). **Consider** or **Opt** for smoothing and storm count without losing card count.
3. **1 more board wipe** (optional). **Chain Reaction** or second **Blasphemous Act**-style effect for creature-heavy metas.

### Consider adding (optional)

- **Manamorphose** — Cantrip, fixes mana, adds storm count (as in draw-and-damage analysis).
- **More instants** — To push instant+sorcery count toward 40+ and improve trigger density.

### Consider cutting (if adding above)

- **Overwhelming Victory** or **True Ancestry** — One is enough as a combat finisher; the other could become a counter or cantrip.
- **Seismic Sense** — Conditional; fine if you want the Lesson count, otherwise a slot for interaction or draw.

### Keep

- Land count (37), ramp (9), draw engines (Archmage Emeritus, Chakra Meditation, Secrets of the Dead), Lesson package, Thousand-Year Storm, storm finishers, and recursion suite.

---

## 4. Power Level

**Estimated power level: 5–6 / 10** (focused, budget spell-slinger).

- **Justification:** Strong commander synergy, clear win conditions (storm, burn, copies), good ramp and draw, and recursion. Held back by few counterspells, instant+sorcery count at the low end, and average CMC a bit above ideal. Fits casual to focused tables; can win in a reasonable window and recover from disruption via graveyard and wheels.

---

## 5. Red Flags

1. **Only 3 counterspells** — One counter per key turn is often not enough; combo/storm turns are easier to disrupt. **Mitigation:** Add 2–3 more counters (see recommendations).
2. **Only 1 board wipe** — If the table goes wide, you have a single Blasphemous Act. **Mitigation:** Add one more wipe if your meta is creature-heavy.
3. **No 1 CMC unconditional cantrips** — Early turns can be awkward when you need to dig. **Mitigation:** Consider and/or Opt improve consistency and storm count.
4. **Average CMC ~2.82** — Slightly above 2.0–2.8 target; not critical but limits how many spells you can chain on a single turn. **Mitigation:** Optional trim of a 4–5 CMC card for a 1–2 CMC spell.

None of these are deck-breaking; they are clear levers to tune the list toward more interaction and consistency.

---

## Spell-slinger Quick Reference vs This Deck

| Criterion | Typical Range | This Deck |
|-----------|----------------|-----------|
| Lands | 34–37 | **37** ✓ |
| Ramp sources | 8–11 | **9** ✓ |
| Card draw/advantage | 10–14 | **~12–14** ✓ |
| Interaction/removal | 10–14 | **~12** (counters low) |
| Creatures | 5–18 | **13** ✓ |
| Instants + Sorceries | 35–50+ | **37** (low end) |
| Counterspells | 6–10 | **3** ✗ |
| Avg CMC (nonlands) | 2.0–2.8 | **~2.82** (slightly high) |
