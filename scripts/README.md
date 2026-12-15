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
| `enrichment-diff.md` | `enrich_collection.py` |
| `ManaBox_Collection.csv.bak` | first `enrich_collection.py` run |
| `commander-edhrec-rankings.csv` | `rank_collection_commanders.py` |
