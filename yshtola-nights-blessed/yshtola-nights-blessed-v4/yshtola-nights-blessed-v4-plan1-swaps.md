# Y'shtola Night's Blessed v4 — Plan 1 Swap Recommendations

**Commander:** [Y'shtola, Night's Blessed](https://scryfall.com/search?q=Y%27shtola%2C+Night%27s+Blessed)  
**Format:** Commander (EDH): 100 cards including your commander; at most one copy of each nonbasic card (basics are unrestricted).

**Sources:** Baseline list — [../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3.md](../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3.md). Archetype review — [../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3-analysis.md](../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3-analysis.md). Strategic direction — [../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3-win-rate-plans.md](../yshtola-nights-blessed-v3/yshtola-nights-blessed-v3-win-rate-plans.md) (Plan 1 — Curiosity burn engine). EDHRec-style stats — [../yshtola-nights-blessed-v3/edhrec_yshtola.csv](../yshtola-nights-blessed-v3/edhrec_yshtola.csv) (columns **Synergy**, **Decks**, **Inclusion**, **Potential Decks** where cited).

---

## Methodology

v3 already controls well but closes slowly: MV3+ noncreature spells drain **2 per opponent**, and backup wins are split across **Exsanguinate**, **Entreat the Angels**, and combat payoffs without a shared closing turn. Plan 1 compresses that grind into a **Curiosity burn engine**: enchant **Y'shtola** (or another evasive body), cast MV3+ instants and sorceries to **drain**, **draw**, and set up **Exsanguinate**.

Swaps below favor:

1. **Plan 1 payoffs** — **Curiosity**, **Helm of the Ghastlord**, **Risky Shortcut**, and **Vito, Thorn of the Dusk Rose** (drain doubling; light overlap with Plan 2).
2. **Higher EDHRec synergy** on adds vs. cuts on the v3 slots (see CSV).
3. **Lower curve** — remove 5–7 CMC combat and redundant draw; add cantrips and cheap engine creatures.
4. **Singleton legality** — each row is a **1-for-1** exchange so the 99 remains valid.

**Synergy** scores come from the Y'shtola EDHRec export. They are **heuristic**, not proof of power in your meta.

---

## Primary swap table (8 swaps)

| Remove | Add | Why cut | Why add | CSV Synergy (add) |
|--------|-----|---------|---------|-------------------|
| Summon: Good King Mog XII | [Curiosity](https://scryfall.com/search?q=Curiosity) | 5 CMC saga combat; **0.07** synergy in Y'shtola data; slow token plan that does not close games. | Top missing staple: each MV3+ spell on **Y'shtola** can draw up to three cards; pairs with **Ophidian Eye**. | 0.54 |
| Thancred Waters | [Helm of the Ghastlord](https://scryfall.com/search?q=Helm+of+the+Ghastlord) | 5 CMC combat guard; **0.14** synergy; indestructible line is narrow when the deck wins on spells. | Third Curiosity-style draw if **Y'shtola** attacks; lifelink and evasion on the enchanted creature. | 0.41 |
| Hraesvelgr of the First Brood | [Risky Shortcut](https://scryfall.com/search?q=Risky+Shortcut) | 5 CMC dragon; **0.13** synergy; unblockable pump does not advance the life-total clock. | One MV3+ sorcery can trigger **both** commander abilities (drain + end-step draw setup). | 0.26 |
| Entreat the Angels | [Vito, Thorn of the Dusk Rose](https://scryfall.com/search?q=Vito%2C+Thorn+of+the+Dusk+Rose) | Miracle angel swarm is an unfocused backup; not in the Y'shtola CSV export. | Doubles life loss from drain; stacks with **Papalymo** and **Exsanguinate** setup. | 0.23 |
| Torrential Gearhulk | [Stormscape Familiar](https://scryfall.com/search?q=Stormscape+Familiar) | 6 CMC one-shot recursion; **0.14** synergy; competes with commander and finishers. | Reduces cost of white/blue spells; helps turn-3 **Y'shtola** and chaining MV3+ spells. | 0.11 |
| Into the Story | [Tandem Lookout](https://scryfall.com/search?q=Tandem+Lookout) | 7 CMC conditional draw; **0.11** synergy; graveyard clause is inconsistent. | Curiosity-style draw on a cheap body; backup target for **Helm** / **Ophidian Eye**. | 0.13 |
| Inspiring Refrain | [Ponder](https://scryfall.com/search?q=Ponder) | 5 CMC suspend draw; recurring value overlaps **Ophidian Eye** and **Lock and Load**. | Low-CMC cantrip; fixes hands for auras and MV3+ chains (overlap with Plan 5 velocity). | — |
| Tome of Legends | [Brainstorm](https://scryfall.com/search?q=Brainstorm) | Commander-attack-gated draw; **0.06** synergy. | Instant-speed dig for **Curiosity**, interaction, and drain spells. | -0.07 |

### CSV reference (Decks / Inclusion for adds)

| Add | Decks | Inclusion | Notes |
|-----|-------|-----------|--------|
| Curiosity | 25,623 | ~63% | 25,623 / 40,679 potential decks |
| Helm of the Ghastlord | 18,697 | ~46% | |
| Risky Shortcut | 12,446 | ~31% | |
| Vito, Thorn of the Dusk Rose | 12,479 | ~31% | |
| Stormscape Familiar | 5,479 | ~13% | |
| Tandem Lookout | 6,068 | ~15% | |
| Brainstorm | 3,992 | ~10% | Negative global synergy; still strong cantrip |
| Ponder | — | — | Not in `edhrec_yshtola.csv`; included for curve per Plan 1 / velocity |

### CSV reference (cuts — synergy on v3 slots)

| Remove | Synergy (Y'shtola CSV) |
|--------|-------------------------|
| Summon: Good King Mog XII | 0.07 |
| Thancred Waters | 0.14 |
| Hraesvelgr of the First Brood | 0.13 |
| Torrential Gearhulk | 0.14 |
| Into the Story | 0.11 |
| Tome of Legends | 0.06 |
| Entreat the Angels | (not in export) |
| Inspiring Refrain | (not in export) |

---

## Guardrails: what not to cut lightly

From v3 analysis and Plan 1 intent:

- **Ophidian Eye**, **Papalymo Totolymo**, **Transpose**, **Circle of Power** — core drain and draw loops.
- **Exsanguinate** — primary X-spell closer; tutor with **Demonic Tutor** when the table is low.
- Premium interaction — **Cyclonic Rift**, **Toxic Deluge**, **Anguished Unmaking**, **Silence**, counter package.
- **Lyse Hext**, **Alisaie Leveilleur**, **Archmage Emeritus**, **Emet-Selch** — spell discount and magecraft payoffs.

After these eight swaps, the creature count drops from **16 to 12**. That is below the hybrid spell-slinger target (8–15) but still creature-supported; if the deck feels light on blockers, prefer trimming another draw spell before cutting **Krile Baldesion** or **Urianger Augurelt**.

---

## Optional next steps

- Apply this table to a full [yshtola-nights-blessed-v4.md](yshtola-nights-blessed-v4.md) deck table and `decklist.txt` when you want a frozen v4.1 list.
- Layer **Plan 3** from the win-rate doc (**Narset's Reversal** / **Twincast** on **Exsanguinate**) if one-turn closes are still missing.
- Re-run spell-slinger analysis on the v4 99 with the template gap checklist (finisher density, copy effects, cantrip floor).
