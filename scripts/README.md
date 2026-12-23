# Scripts

Collection and deck helpers for this repo. Run them from the **repo root** so
data files (`ManaBox_Collection.csv`, `manual_tags.json`, deck folders) resolve
correctly:

```bash
python3 scripts/enrich_collection.py --dry-run
```

Python 3 only; no extra packages. Scryfall and EDHREC calls need network access.

## Collection enrichment

These modules turn a ManaBox export into a tagged collection CSV.

| Script | Role |
| --- | --- |
| [`enrich_collection.py`](enrich_collection.py) | Main entry point. Re-derives oracle/type/mana columns from Scryfall and fills `Functional_Tags`. |
| [`card_fields.py`](card_fields.py) | Library. Maps a Scryfall card JSON object to the objective CSV columns. |
| [`scryfall_fetch.py`](scryfall_fetch.py) | Library. Batched `POST /cards/collection` lookups, cached in `scryfall_cache.json`. |
| [`tagging_rules.py`](tagging_rules.py) | Library. Regex rules that derive `Functional_Tags` from oracle text. |
| [`calibrate_tags.py`](calibrate_tags.py) | Scores `tagging_rules.py` against `archive/Collection-enriched.csv`. |

**Tag source order** (first match wins): curated tags in
`archive/Collection-enriched.csv` → hand overrides in `manual_tags.json` →
oracle-text rules.

```bash
python3 scripts/enrich_collection.py            # enrich ManaBox_Collection.csv in place
python3 scripts/enrich_collection.py --dry-run  # report only
python3 scripts/calibrate_tags.py               # precision / recall table
python3 scripts/calibrate_tags.py removal       # misses and false hits for one tag
```

The first enrich run copies `ManaBox_Collection.csv.bak`. Each successful run
writes `enrichment-diff.md` at the repo root.

## Deck evaluation

Method, decisions and current decks: [`README.md`](../README.md).

| Script | Role |
| --- | --- |
| [`deck_scorecard.py`](deck_scorecard.py) | Layer 1. Writes `<deck>-vN-scorecard.md` next to the deck: rules bracket, roles, curve, colors, combos, EDHREC comparison. Appends a line to `deck-metrics.jsonl`. |
| [`goldfish.py`](goldfish.py) | Layer 2. Monte Carlo goldfish (2,000 games plus two stress modes). Writes `<deck>-vN-goldfish.md`, reads the optional `<deck>-vN-plan.json`, appends to `deck-metrics.jsonl`. Supports partner commanders. |
| [`propose_swaps.py`](propose_swaps.py) | Layer 3. Pairs cut candidates with binder cards (or singles to buy) that EDHREC favors, goldfishes each swap alone on the same shuffles, then the best ones together. With `--source any` it builds a binder-only package and a package that may buy singles from the same tests, and says whether buying is faster than binder only and at what cost. Writes `<deck>-vN-proposal.md` (swaps, before and after, import lists) and appends to `deck-metrics.jsonl`. Never edits deck files. Needs every ManaBox binder name in `decks.json`. |
| [`build_dashboard.py`](build_dashboard.py) | Reads every tracked deck's goldfish and proposal reports, plus binder quantities, and writes `deck-dashboard.html`: one self-contained page with charts, the swap packages side by side, a buy list and a pull list by binder. The page layout lives in `dashboard_template.html`. Rerun after new goldfish or proposal runs. |
| [`build_report.py`](build_report.py) | Writes `deck-evaluation-report.html`. The top of the page answers what to do: a summary of each deck now, binder only and binder + buy; the swaps of each package with copyable import lists; and a paste-ready buy list (TCGplayer Mass Entry). Below that come per-deck detail, the Aang plan, the pull list, method, timeline, blind spots and open decisions. Reads the same reports as `build_dashboard.py` plus each plan file's "Not modeled" note. Layout and the written story live in `report_template.html`; fonts in `assets/fonts` are inlined so the page opens offline. |
| [`mana.py`](mana.py) | Library. Reads costs, mana abilities, enters-tapped rules, draw, tutors and reducers from oracle text. |
| [`deck_io.py`](deck_io.py) | Library. Deck markdown parser, oracle lookup by name, per-name tags, binder ownership. |
| [`edhrec_fetch.py`](edhrec_fetch.py) | Library. EDHREC commander pages and average decks, cached in `edhrec_cache.json` (30 days). |
| [`spellbook_fetch.py`](spellbook_fetch.py) | Library. Commander Spellbook combos and bracket flags, cached in `spellbook_cache.json` (30 days). |
| [`web.py`](web.py) | Library. JSON over HTTP with a generic User-Agent, and the dated cache. |

**Plan files** (`<deck>-vN-plan.json`, next to the deck) describe what oracle-text parsing can't: `goals` (combo, engine, flag, damage), `triggers` (`on`: `noncreature_spell`, `instant_sorcery`, `creature_spell`, `second_spell`, `spell`, `creature_etb`, `token_created`, `token_leaves`, `artifact_enters`, `artifact_dies`, `creature_dies`, `lifegain`, `landfall`, `combat_start`, `attack`, `combat_damage`, `bend`, `graveyard_cast`, `upkeep`, `end_step`), `activations` (paid with leftover mana after combat), `replacements` (extra Food, Food becoming one of each, life gain plus one, trigger doubling), `anthems`, `transform` (the commander flips when every bending type in `needs` happens in one turn; optional `flip_cards` are cast with leftover mana after combat to flip it, `back_reduction` such as `"WUBRG"` lowers costs while flipped, and `stay_for_combo` skips the upkeep flip back while a winning combo goal with `requires_transformed` has every piece in hand or on the battlefield; an `etb` step `{"transform": true}` also flips it), `graveyard_casting`, `effects` (per-card overrides: `draw`, `discard`, `land_ramp` as `[to battlefield, to hand]`, and `etb` steps), `cast_freely`, `cast_last`, `interaction` (`hold` or `one_per_turn`), `protected` (cards `propose_swaps.py` never cuts, along with every goal piece) and `cut_inclusion` / `cut_synergy` (a per-deck cut line for `propose_swaps.py`; defaults 5% and 0). An `engine` goal can also require `graveyard_lessons` (Lesson cards in the graveyard). The five current plan files are the examples.

**`decks.json`** (repo root, kept by hand) maps each ManaBox `Binder Name` to `tracked` (with its deck file), `precon` or `binder`. Only `binder` cards are offered as free swaps; an unknown binder name stops `propose_swaps.py`.

Bracket limits and the fast-mana Game Changers live in `bracket_rules.json`; the Game Changer list comes from Scryfall (`gamechangers.json`, refreshed weekly).

```bash
python3 scripts/deck_scorecard.py yshtola-nights-blessed/yshtola-nights-blessed-v5/yshtola-nights-blessed-v5.md
python3 scripts/deck_scorecard.py path/to/deck.md --refresh   # refetch network data
python3 scripts/goldfish.py yshtola-nights-blessed/yshtola-nights-blessed-v5/yshtola-nights-blessed-v5.md
python3 scripts/goldfish.py path/to/deck.md --interaction hold   # override the plan's interaction mode
python3 scripts/propose_swaps.py path/to/deck.md                 # binder cards only, up to 5 swaps
python3 scripts/propose_swaps.py path/to/deck.md --source any --max-price 10   # binder only vs buying singles, compared
python3 scripts/build_dashboard.py                               # deck-dashboard.html from the reports
python3 scripts/build_report.py                                  # deck-evaluation-report.html from the reports
```

## Other tools

| Script | Role |
| --- | --- |
| [`solitaire_test.py`](solitaire_test.py) | Shuffles a Commander deck's 99, leaves the commander in the command zone, and writes a solitaire-test report (results, red flags, findings). |
| [`verify_deck.py`](verify_deck.py) | Checks a Hobbit Boros decklist markdown against **binder-only** ownership (default: Giott). Pass a path for other lists. |
| [`rank_collection_commanders.py`](rank_collection_commanders.py) | Ranks owned legendary creatures by EDHREC deck count. |
| [`fill_chocobo_effects.py`](fill_chocobo_effects.py) | One-off: add Scryfall oracle text to `chocobo/chocobo-top-cards.csv`. |
| [`add_effect_column.py`](add_effect_column.py) | One-off: add Scryfall oracle text to Iroh storm v4 `top-cards.csv`. |

```bash
python3 scripts/solitaire_test.py path/to/deck.md
python3 scripts/solitaire_test.py path/to/deck.md --seed 20261001 --runs 5
python3 scripts/verify_deck.py
python3 scripts/verify_deck.py hobbit-edh/thorin-oakenshield-storied.md
python3 scripts/rank_collection_commanders.py
python3 scripts/fill_chocobo_effects.py
python3 scripts/add_effect_column.py
```

## Generated files (repo root, not committed as scripts)

| File | Produced by |
| --- | --- |
| `scryfall_cache.json` | `scryfall_fetch.py` |
| `edhrec_cache.json`, `spellbook_cache.json`, `gamechangers.json` | `edhrec_fetch.py`, `spellbook_fetch.py`, `deck_scorecard.py` (not committed) |
| `enrichment-diff.md` | `enrich_collection.py` |
| `ManaBox_Collection.csv.bak` | first `enrich_collection.py` run |
| `commander-edhrec-rankings.csv` | `rank_collection_commanders.py` |
| `deck-dashboard.html` | `build_dashboard.py` |
| `deck-evaluation-report.html` | `build_report.py` |
