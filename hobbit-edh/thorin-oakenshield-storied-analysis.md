# Thorin Oakenshield — Boros Equipment / Kindred Analysis

Source list: [`thorin-oakenshield-storied.md`](thorin-oakenshield-storied.md)  
Framework: [`deck-analysis-boros-equipment-kindred.md`](../deck-analysis/deck-analysis-boros-equipment-kindred.md)

Analysis date: 2026-08-20. Counts treat buy-list cards as present in the 100.

---

## 1. Executive Summary

**Viability:** Solid Bracket 3 go-wide list — theme-coherent and buildable, with clear structural holes in **card flow**, **evasion**, and **pillowfort answers**.

| | |
| --- | --- |
| **Primary substyle** | Go-wide kindred (Dwarves) |
| **Secondary** | Legends / Storied core + Equipment force-multiplier |
| **Power (1–10)** | **5** (focused casual / upgraded precon) |
| **Bracket** | **3** (0 Game Changers; no mass land denial) |

**Strengths**

- Storied turns on easily (~44 nonland enablers: artifacts ∪ legends ∪ Sagas).
- Creature count (28) sits in the go-wide band; Dwarf density is real.
- Attach package is adequate once buys land (`Bruenor`, `Sigarda's Aid`, `Dwalin`, `Dáin Ironfoot`, `Forge Anew`, `Dwarven Mattock`).
- Curve is correct for aggro (printed avg MV **2.56**; 36 cards at MV ≤2).
- Modal wipe (`Cleansing Nova`) instead of a blind symmetric wrath.

**Weaknesses**

- Thorin draws nothing; card flow leans on a few engines (`Skullclamp`, `Giott`, `Balin`, `The Arkenstone`) plus combat-contingent pieces.
- Evasion is thin for go-wide — boards stall against single large blockers / pillowfort.
- Enchantment answers to `Ghostly Prison` / `Propaganda` are sparse.
- Mana base still tapland-heavy after dual buys; Secret Lair rocks help but dual density is only three untapped duals + Path.
- `Colossus Hammer` (equip {8}) is a trap without free attach online.

**Pregame bracket statement:** Bracket 3 — 0 Game Changers — no Armageddon / mass land denial — wins by combat, not combo.

---

## 2. Detailed Breakdown

Targets are **go-wide kindred** from the Quick Reference.

| Criterion | Count | Target | Grade | Notes |
| --- | --- | --- | --- | --- |
| Lands | 36 | 35–37 | Pass | Correct total; quality uneven (see §4) |
| Creatures (incl. commander) | 28 | 26–34 | Pass | Critical mass for anthems / Shared Animosity |
| Equipment | 11 | 8–14 | Pass | Quality mostly good; Hammer is the outlier |
| Other artifacts | 8 | 8–12 | Pass | Rocks + legend tools; SL swaps improve this |
| Total artifacts | 19 | 20–28 | **Low** | One short of the community floor; SL Thought Vessel / Torque help |
| Enchantments | 7 | 3–7 | Pass | Forge Anew, Flowering, Shared Animosity, Sigarda's Aid, etc. |
| Instants + sorceries | 10 | 10–18 | Pass (floor) | Tight; little room for interaction density |
| Ramp sources | ~10 | 8–11 | Pass | Sol Ring, Signet, Fellwar, Boulder, Bauble, Map, Magda/Dori/Lannery Treasures, Mines |
| Card draw (real) | ~7–8 | 9–12 | **Low** | At the hard floor; see §3 |
| Attach enablers | 5–6 | 3–5 | Pass | Bruenor, Sigarda's Aid, Dwalin, Dáin Ironfoot, Dwarven Mattock, Forge Anew |
| Anthems / multipliers | 5 | 4–7 | Pass | Shared Animosity, Flowering, Arkenstone, Fíli (story), Celebrate / Company effects |
| Dedicated removal | 7 | 7–10 | Pass | Path, Swords, Abrade, Stroke, Thorin's Last Stand, Pinecone absent — Abrade/Stroke/Path/Swords/Last Stand + Glóin adventure |
| Board wipes | 1 | 1–2 | Pass | Cleansing Nova only (modal — correct choice) |
| Protection effects | 3–4 | 2–4 | Pass | Greaves, Boots, Unbreakable Formation, Boromir sac; Thorin ward {1} **not** counted as protection |
| Tutors | 2–3 | 2–4 | Pass | Open the Armory, Cloud, Arkenstone adventure (legend); Magda as Treasure tutor-adjacent |
| Legendary permanents (nonland) | ~29 | 18–30 (legends-matter) | Pass | Flowering / Mirror / Mines are live |
| Avg MV (printed, nonlands) | 2.56 | 2.4–2.9 | Pass | Aggro-shaped |
| Game Changers | 0 | ≤3 for B3 | Pass | Headroom for Enlightened Tutor / Teferi's Protection later |

### Mana base

- **36 lands** with 20 basics (10 Plains / 10 Mountain), 4 buy duals/utility (`Sacred Foundry`, `Clifftop Retreat`, `Battlefield Forge`, `Path of Ancestry`), plus Hobbit utility (`Iron Hills`, `Mines of Moria`, `Hobbit Hole`, `Dragon-Cursed Halls`).
- **Color:** Double-white and double-red exist (`Flowering`, `Thorin's Last Stand`, `Balin`, `Bifur`'s hybrid). Pain/shock/check help; still light on untapped duals vs a tuned Boros shell.
- **Untapped estimate:** ~60–70% of sources enter untapped on curve (basics + Foundry + Forge + Tower + Dragon-Cursed Halls + early Starting Town + conditional Clifftop/Path/Mines). Taplands (`Fields of Strife`, `Iron Hills`, `Sun-Blessed Peak`, `Wind-Scarred Crag`, `Rabanastre`) are the tempo tax.
- **Utility:** `Dragon-Cursed Halls` (Treasure on connect), `Mines of Moria` (legend-conditional + Treasures), `Hobbit Hole` (basic fetch), `Dalkovan Encampment` (attack tokens) — on-plan. `Starting Town` is filler colorless.

### Ramp

Sol Ring, Arcane Signet, Fellwar Stone, Giant's Boulder, Wayfarer's Bauble, Thrór's Map (basic to hand), Magda / Captain Lannery Storm / Dori Treasures, Mines activation. **~10** sources — on target. Equip-cost audit: average printed equip cost ≈ **2.4**, dragged up hard by Colossus Hammer ({8}). Without Bruenor/Sigarda online, Hammer is often a brick.

### Card draw (critical)

| Source | Type | Notes |
| --- | --- | --- |
| Skullclamp | Equipment draw | Best card in the deck once tokens/`Fíli` exist |
| Giott, King of the Dwarves | Loot on Dwarf/Equipment ETB | Closest thing to a Giott-commander engine in the 99 |
| Balin, Loremaster | Wheel on Dwarf ETB | High variance; needs enduring story for the burn half |
| The Arkenstone | End-step draw + anthem | Legendary artifact; also Storied enabler |
| Mirror of Galadriel | Activated draw (cheaper with legends) | Slow without a wide legend board |
| Cut a Deal / Big Score | Instant-speed / impulse | Real cards; Big Score is five mana |
| Buster Sword / Sword of Truth and Justice / Óin | Combat-contingent or loot | Discount ~30% per guideline |
| Thrór's Map | Loot | Selection, not advantage |

**Real sources ≈ 7–8** after discounting combat-only draw — **at the hard floor of 7**, short of the 9–12 go-wide target. Thorin himself adds zero cards. Vs the Giott-commander benchmark, this list is clearly behind on flow.

### Interaction

- **Spot:** Swords, Path, Abrade, Stroke of Midnight, Thorin's Last Stand — fine density.
- **Wipe:** Cleansing Nova only — correct for go-wide (modal artifact/enchantment mode is the pillowfort/hate piece).
- **Pillowfort answers:** Abrade (artifacts), Stroke (any nonland), Nova's second mode, Thorin's Last Stand — **thin**. No Wear // Tear, Generous Gift, or dedicated enchantment exile. **Flagged.**
- **Protection:** Greaves, Boots, Unbreakable Formation, Boromir — enough for B3 go-wide; not Voltron-dense.
- **No Armageddon** — Bracket 3 safe.

### Win conditions

1. **Go-wide combat** with Shared Animosity + Flowering / Fíli / Arkenstone.
2. **Equipment-suited legends** (Thorin, Bruenor, Magda, Smaug) as secondary clocks.
3. **Balin** burn on Dwarf ETBs once storied (finisher, not primary plan).

---

## 3. Equipment Engine Assessment

### Bodies

- **28 creatures** — pass.
- Rebuild after wrath: `Fíli` tokens, `Dáin Ironfoot` Axe + double strike, `Adeline` attack tokens, `Blacksmith's Talent` Sword token, Magda Treasures → bodies via Dwarf casting. **Adequate, not great** — no pure living-weapon suite.
- Can threaten by turn 3 without Equipment: yes (Dwarven Mauler, Magda, Giott, Thorin, Óin, Dwalin).

### Equipment (quality bar)

| Card | Clears bar? | Role |
| --- | --- | --- |
| Skullclamp | Yes | Card flow |
| Lightning Greaves / Swiftfoot Boots | Yes | Protection / haste |
| Umezawa's Jitte | Yes | Combat supremacy |
| Blade of Selves | Yes* | Myriad go-wide (*legend rule: weak on legendary carriers — prefer nonlegend or tokens) |
| Sword of Truth and Justice | Yes | Connect value / counters |
| Buster Sword | Yes | Connect cascade |
| Dwarven Mattock | Yes | Auto-attach / theme |
| The Black Arrow / Long-Lost Lances | Soft yes | On-theme; lower power |
| Colossus Hammer | **Conditional** | Huge swing only with free equip; otherwise equip {8} fails the bar |

**Filler tally:** 0–1 true filler; Hammer is “conditional brick,” not +1/+1 chaff.

### Attach efficiency

- **Enablers (5–6):** Bruenor (free equip + pump), Sigarda's Aid (flash/free), Dwalin (hone on enter/attack), Dáin Ironfoot (Axe token + double strike to equipped), Dwarven Mattock (auto-attach pattern), Forge Anew (instant-speed equip + recursion).
- **Ratio:** ~11 Equipment / ~5 enablers ≈ **2.2 Equipment per enabler** — acceptable (target 3–5 enablers for 8–14 sticks).
- **Engine-online turn:** Turn 3–4 with rock + Bruenor/Sigarda or Dwalin + cheap Equipment; Storied often on by the same window from rock + legend + Equipment.

### Card flow pillar

**Weakest pillar.** Without Skullclamp or Giott early, the deck plays “hope to win before they draw cards.” Balin is powerful but expensive and risky. Planned SL Thought Vessel helps hand size after wheels, not card advantage itself.

---

## 4. Curve Reality Check

| Metric | Value |
| --- | --- |
| Printed avg MV (nonlands) | **2.56** |
| MV 1–2 count | **36** / 64 nonlands |
| MV 5+ | **5** (`Balin`, `Iron Hills Stalwart`, `Arkenstone`, `Big Score`, `Cleansing Nova`) + Bifur at 6 |
| Effective curve (first equip) | ~**3.0–3.2** if paying equip tax; closer to printed with Bruenor/Sigarda |
| Untapped land share | ~**65%** early-game (estimate) |

Top-end is controlled. Bifur at six is the slowest on-theme payoff — fine in the 99, wrong as commander (already decided).

---

## 5. Damage Math (go-wide)

**Illustrative turn-8 board** (reasonable, not goldfish perfect):

- 6 Dwarves / tokens at ~3 power average after Flowering / hone ≈ **18 power**.
- Shared Animosity with 6 attackers of the same type: each gets +5 ≈ **+30** → ~**48** power across the table if unblocked.
- Split three ways ≈ **16** per opponent per swing — closes from healthy life totals in **2 combat steps** once Animosity + board exist.

**Thorin Voltron line (secondary):** 3 power + Hammer/Jitte/Swords can threaten 21 commander damage, but the list is not built for it (low evasion, Blade of Selves anti-synergy with legends). Treat Voltron as accidental, not the plan.

**Can it close by turn 10?** Yes, when Animosity or Fíli/Adeline tokens come together. **Fails** when draw misses and the board is chump-blocked — exactly the evasion/flow red flags.

---

## 6. Recommendations

### Add (priority order)

| Add | Why |
| --- | --- |
| 1. Thought Vessel *(ordered SL)* | Already planned; cleaner than Giant's Boulder |
| 2. Liquimetal Torque *(ordered SL)* | Already planned; rock + artifact utility |
| 3. Wear // Tear or Generous Gift | Pillowfort / sticky enchantment answer |
| 4. Shadowspear or Rogue's Passage | Evasion / lifelink finisher |
| 5. Puresteel Paladin or Mask of Memory | Card flow + attach (Puresteel) or Equipment draw |
| 6. Spectator Seating / Sundown Pass | Untapped dual density |
| 7. Hammer of Nazahn | Auto-attach makes Hammer/Colossus real |
| 8. Teferi's Protection *(GC)* | Wrath insurance if pushing top of B3 |

### Cut (priority order)

| Cut | Why |
| --- | --- |
| 1. Giant's Boulder | Plan: → Thought Vessel |
| 2. Dwarven Castle Guard | Plan: → Liquimetal Torque; low impact body |
| 3. Starting Town | Colorless tap/pain land; replace with dual or Passage |
| 4. Colossus Hammer | Until Hammer of Nazahn / denser free equip; equip {8} fails often |
| 5. Blacksmith's Talent | Slow class; slot for Wear // Tear or Mask of Memory |
| 6. Blade of Selves | Legend-rule friction on primary carriers; better as token Equipment elsewhere |
| 7. Iron Hills Stalwart | Five-mana vanilla-ish; curve clog |
| 8. Big Score | Expensive; Cut a Deal + Skullclamp cover the role better |

### Keep despite temptation to cut

- **Bombur stays out** unless Company completion matters more than power.
- **Cleansing Nova** — do not replace with Day of Judgment.
- **Balin / Bifur** — expensive but on-theme finishers; cut only if curve feels awful in practice.

---

## 7. Power Level & Bracket

| Scale | Rating |
| --- | --- |
| Power 1–10 | **5** (capable B3; below optimized Boros Equipment 7–8) |
| Commander Bracket | **3** |
| Game Changers | **0** |
| Mass land denial | **None** |
| Extra-combat loops | **None** |

**Pregame line:** “Bracket 3 Thorin — Storied Dwarves and Equipment, zero Game Changers, wins by attacking.”

Compared to substyle targets: body count, attach count, and curve match; **draw and evasion are below** optimized go-wide; artifact total is a hair low until SL swaps.

---

## 8. Red Flags

1. **Card flow at the hard floor** — miss Skullclamp/Giott and the deck sputters; Thorin does not help.
2. **Pillowfort vulnerability** — too few clean enchantment answers for Ghostly Prison / Propaganda.
3. **Evasion thin** — go-wide stalls; need Passage, Shadowspear, or more trample/menace.
4. **Colossus Hammer without reliable free equip** — tempo sink.
5. **Blade of Selves + legendary tribal** — diminished returns; not a build-breaker but a soft miss.
6. **Tapland cluster** — after Foundry/Clifftop/Forge, remaining duals often enter tapped; aggro tax.
7. **Ward {1} is not protection** — do not lean on Thorin's storied reward as a shield.

No accidental Bracket 4 levers detected (no GC pile, no Armageddon, no infinite combat loop).

---

## Summary scorecard

| Pillar | Score (1–5) |
| --- | --- |
| Bodies | 4 |
| Equipment quality | 3.5 |
| Attach efficiency | 4 |
| Card flow | 2.5 |
| Mana / duals | 3 |
| Interaction | 3 |
| Win consistency | 3.5 |
| Theme / Storied | 5 |
| **Overall** | **~3.5 / 5 → power 5, Bracket 3** |

Next iterative step after Secret Lair lands: perform the two planned swaps, then prioritize **one pillowfort answer** and **one evasion piece** from the add list before chasing more on-theme dwarves.
