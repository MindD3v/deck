# Commander deck workspace

A personal Magic: The Gathering Commander (EDH) workspace: decklists, the card collection, and Python scripts that score each deck, goldfish it thousands of times and propose swaps from cards already owned. Script usage is in [`scripts/README.md`](scripts/README.md); conventions for Claude are in [`CLAUDE.md`](CLAUDE.md).

## Current decks

The sleeved set as of **2026-12-21**. Each deck file matches its ManaBox export in `manabox/` (checked 2026-12-22; the Choco export also carries a 49-card maybeboard).

| Deck | Commander | Colors | Deck file | ManaBox export | Rules bracket | Goldfish win (median turn, won by turn 12) |
| --- | --- | --- | --- | --- | --- | --- |
| Y'shtola v6 | Y'shtola, Night's Blessed | Esper (W U B) | [`yshtola-nights-blessed-v6.md`](yshtola-nights-blessed/yshtola-nights-blessed-v6/yshtola-nights-blessed-v6.md) | `Scions and spellcraft v6.txt` | 4: Exquisite Blood combos | 11, 78% |
| Food and Fellowship v3 | Frodo, Adventurous Hobbit + Sam, Loyal Attendant | Abzan (W B G) | [`food-and-fellowship-v3.md`](food-and-fellowship/food-and-fellowship-v3/food-and-fellowship-v3.md) | `Food and fellowship v3.txt` | 4: Exquisite Blood + Sanguine Bond | 11, 73% |
| Choco v3 | Choco, Seeker of Paradise | Bant (W U G) | [`chocobo-budget-v3.md`](chocobo/chocobo-budget-v3/chocobo-budget-v3.md) | `Choco Budget v3.txt` | 4: four Game Changers, no combo | 10, 94% |
| Iroh v4 | Iroh, Grand Lotus | Temur (U R G) | [`iroh-grand-lotus-deck-budget-storm-v4.md`](iroh-grand-lotus/iroh-grand-lotus-budget-storm-v4/iroh-grand-lotus-deck-budget-storm-v4.md) | `Uncle Iroh (budget-storm) v4 (1).txt` | 4: Dualcaster combo | over 12, 49% |
| Aang v3 | Avatar Aang // Aang, Master of Elements | Five colors | [`aang-master-of-elements-v3.md`](aang-master-of-elements/aang-master-of-elements-v3/aang-master-of-elements-v3.md) | `Aang, master of elements v3 (1).txt` | 4: combo | over 12, 47% |

**Drafted, not sleeved:** Thorin (Thorin, King of Durin's Folk, Boros R W), built from [the build plan](thorin-king-of-durins-folk/thorin-king-of-durins-folk-build-plan.md) and [the Bracket 3 upgrade path](thorin-king-of-durins-folk/thorin-king-of-durins-folk-bracket-3-path.md). All three are rules bracket 1 (fits 3), with no Game Changers or combos.

| Version | What it is | Binder / buy | Goldfish win (median turn, won by turn 12) |
| --- | --- | --- | --- |
| [v1](thorin-king-of-durins-folk/thorin-king-of-durins-folk-v1/thorin-king-of-durins-folk-v1.md) | first draft | 76 / 24 (about $34) | 12, 67% |
| [v2](thorin-king-of-durins-folk/thorin-king-of-durins-folk-v2/thorin-king-of-durins-folk-v2.md) | v1 + stage 1 (6 swaps) | 70 / 30 (about $48) | 11, 73% |
| [v3](thorin-king-of-durins-folk/thorin-king-of-durins-folk-v3/thorin-king-of-durins-folk-v3.md) | v2 + stage 2 (7 swaps) | 64 / 36 (about $178) | 11, 79% |

v1 and v2 stay in the working tree until the Thorin folder is committed. Add the sleeved version to the table above and `decks.json` once it is exported.

Choco, Food and Y'shtola were each sleeved with exactly the binder-only package from their 2026-12-20 proposal. Iroh and Aang did not change.

| Deck | Before | Predicted | Measured after sleeving |
| --- | --- | --- | --- |
| Y'shtola v5 → v6 | 10.79 | 10.72 | 10.71 (average win turn) |
| Food and Fellowship v2 → v3 | 11.32 | 11.22 | 11.23 |
| Choco v2 → v3 | 10.05 | 9.87 | 9.89 |

The goldfish agrees with itself: each sleeved deck measured within 0.02 turns of its prediction. The binders have nothing left that speeds these three decks up.

**Collection export lag.** `ManaBox_Collection.csv` is the 2026-12-20 export. It still names the sleeved binders "Scions and spellcraft v5", "Food and fellowship v2" and "Choco Budget", and it lists the cards just sleeved as binder cards (and the cards just cut as sleeved). `decks.json` points those old binder names at the v6/v3 deck files for now. With the next export, rename the keys in `decks.json` to the new binder names.

**Precons** (kept intact, never a source of free cards): Counter Blitz (Bant, Tidus / Yuna), Limit Break (Naya, Cloud / Tifa), Revival Trance (Mardu, Terra / Celes), The Hosts of Mordor (Grixis, Sauron / Saruman), Riders of Rohan (Jeskai, Aragorn / Éowyn), Elven Council (blue-green), Red-White and Blue-Black (partial).

## Long-term goals

One deck of my own for each three-color combination (precons don't count): 4 of 10 done. Status, candidate commanders and next steps are in [`long-term-goals.md`](long-term-goals.md).

## How decks are evaluated

Measured and repeatable: fixed seed (20261216), same shuffles, so versions compare directly. This replaced the prompt-based analyses in `deck-analysis/`, whose scores were opinions.

### Power target

Brackets follow the **December 14, 2026 Commander Brackets update**. Decks aim for **Bracket 4 (High-Power)**; decks without two-card combos may sit at the top of Bracket 3. Stay out of Bracket 5.

| # | Name | Game Changers | Two-card combos | Setup turns |
| --- | --- | --- | --- | --- |
| 3 | Clash | up to 3, no fast mana | none | about 7 |
| 4 | High-Power | up to 6, at most 3 fast mana | allowed | about 5 |
| 5 | Unlimited | no limit | no limit | not given |

Brackets 1 to 3 differ only by Game Changers and intent. Tutors are no longer a bracket rule. Limits and the 12 fast-mana Game Changers live in `bracket_rules.json`; **recheck when Wizards updates (next check-in March 8, 2027)**. Arguable two-card combos count as two-card, because the official rule has no exception.

### The three layers

1. **Scorecard** (`deck_scorecard.py`): rules bracket with reasons, role counts against templates and EDHREC average decks, mana curve, colored pips against sources, combos one card away (and whether adding the missing card changes the bracket).
2. **Goldfish** (`goldfish.py`): 2,000 games alone plus two stress modes (commander removed on its first cast; board wipe on turn 5 or 6), 5,000 opening hands, up to turn 12. London mulligan with a free first mulligan; keep 2 to 5 lands plus a castable play of mana value 3 or less. Each deck's `-plan.json` says what "engine online" and "win" mean and models effects oracle text can't.
3. **Swap proposal** (`propose_swaps.py`): pairs cut candidates with incoming cards, tests each swap alone, then the best together.

### Swap rules

- **Cut candidates:** EDHREC inclusion under 5% and synergy at or below 0, or not on the commander's EDHREC page. Cards in the plan file's `protected` list or goal pieces are never cut. A plan file can set its own cut line (Iroh: inclusion under 15%, synergy at or below +0.10).
- **Add candidates:** positive EDHREC synergy, in color identity, legal, and not pushing the rules bracket out of target. Ranked by EDHREC inclusion. Usually the same role as the cut card; a slot may move from a role the deck has more of than EDHREC's average decks to one it has fewer of.
- **Lands:** the top 5 binder lands and top 5 lands to buy are each tested in place of the most common basic of their colors, whether or not a land is a cut candidate.
- **Sources:** binder cards first; with `--source any`, singles up to `--max-price` ($10). Precons and other tracked decks are not used.
- **Keep rule:** a swap stays when the goldfish win turn is not slower (paired test on the same shuffles, within two standard errors) and EDHREC favors the incoming card. At most 5 swaps (Iroh used 10); any swap the package is better without is dropped.
- **Two packages:** binder only (the default recommendation) and with buying, built from the same tests and compared on the same shuffles with the cost.
- **Known bias:** ranking ignores price, and the goldfish rewards mana fixing but can't value interaction. So most cards to buy are lands, and a small speed gain can justify a $9 land. Only Iroh's buying package was clearly worth it (−0.27 turns for $14.01).

### Decisions worth keeping

- The sleeved deck is the source of truth when a deck file and its ManaBox export disagree.
- Interaction mode: `one_per_turn` for decks whose engine triggers on casting spells (Y'shtola, Iroh); `hold` for the rest (Food, Choco, Aang).
- A swapped card takes the old card's place in the list, so the same seed gives the same shuffle with only that card changed.
- Iroh runs a Lesson-focused plan (about 20 Lessons, flashed back for {1}). Uncle Iroh tested slower in every slot and stays out; the rituals stay.
- Food's partner Sam starts in the command zone; commander tax, commander damage and stress modes apply to Frodo only.
- Aang's plan follows EDHREC's optimized decks: flip with Moonmist, win with the Appa loop or Searing Touch.

### What the goldfish leaves out

- No opponents: nothing is blocked, countered or removed outside the stress modes, so real games run longer. Speeds compare decks and versions; they don't place a deck in a bracket.
- Removal, counterspells and protection are held (or cast once a turn), so swaps among them rest on EDHREC.
- Cards that work on opponents' turns (Seedborn Muse, Tataru Taru's Treasure) look worse than they are.
- Scry, surveil and untap effects do nothing. Each plan file's `_comment` lists what else it leaves out.

### Data sources

| Source | Used for | Notes |
| --- | --- | --- |
| Scryfall | Card data (`scryfall_cache.json`), prices, `is:gamechanger` list | Needs `User-Agent` and `Accept` headers; 2 requests a second for search. |
| EDHREC `json.edhrec.com/pages/commanders/<slug>.json` | Inclusion (`num_decks / potential_decks`), synergy, average decks | Unofficial. Slug: lowercase, drop apostrophes and commas, spaces to hyphens, front face only. A wrong slug returns 403. Uses the old `upgraded` and `optimized` pages pooled until EDHREC publishes pages for the new brackets. |
| Commander Spellbook `find-my-combos`, `estimate-bracket` | Combos in the deck and one card away; combo flags | Unknown names are dropped silently. Its bracket letter predates the December 2026 brackets, so it's a second opinion only. |

All requests use a generic User-Agent. Caches: `edhrec_cache.json` and `spellbook_cache.json` (30 days, or `--refresh`), `gamechangers.json` (7 days). Every run appends a line to `deck-metrics.jsonl`.

## Workflow

**New collection export:** replace `ManaBox_Collection.csv`, run `python3 scripts/enrich_collection.py`, and add any new binder name to `decks.json` (an unknown name stops `propose_swaps.py`).

**Next version of a deck:**

1. `python3 scripts/propose_swaps.py <deck.md> --source any --max-price 10`
2. Pick swaps, write `<deck>-vN+1/` (deck file plus a copied plan file), sleeve it, export it to `manabox/`, and point `decks.json` at the new file.
3. Rerun `deck_scorecard.py` and `goldfish.py` on the new deck.

## Open items

- **Aang v4:** the Moonmist package (Momo → Moonmist $2.35, Return to Nature → Searing Touch $2.08, Gran-Gran → Toph, Hardheaded Teacher $0.95, Barrels of Blasting Jelly → Redirect Lightning from the binder) saves 0.34 turns, against 0.16 for the best binder proposal.
- **Iroh v5:** binder-only swaps take the average win turn from 11.49 to 10.70; buying (Teachings of the Archaics, Reliquary Tower, Training Center, $14.01) takes it to 10.43.
- **Swap tool:** weigh price in the buying package (a minimum gain per card bought, or a cap on bought lands), and let it test cards the plan file names (such as Moonmist) when no role matches.
- **Not done from the original rollout:** review the draft plan files (Food, Choco, Aang, Iroh); fix tag misses in `manual_tags.json` (Sleight of Hand, Accumulate Wisdom); calibrate the cut cutoffs against real games; archive `deck-analysis/` and `scripts/solitaire_test.py`.
- **Sources not built:** cards from other tracked decks and precons, with the donor's loss shown.
