# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal Magic: The Gathering Commander (EDH) workspace: decklists, the card collection, and Python scripts that enrich the collection, score each deck, goldfish it thousands of times and propose swaps from owned cards. Two static HTML pages present the results. It is a git repository (remote `origin` on GitHub); there is no build, lint or test suite.

[`README.md`](README.md) is the reference for the **current decks**, the evaluation method, decisions and open items; read it first and keep it current. [`scripts/README.md`](scripts/README.md) documents every script and the plan file format.

## Commands

Run every script from the repo root (paths to data files are resolved from there). Python 3 standard library only; Scryfall, EDHREC and Commander Spellbook calls need network access and are cached.

```bash
python3 scripts/enrich_collection.py [--dry-run]   # enrich ManaBox_Collection.csv in place, write enrichment-diff.md
python3 scripts/calibrate_tags.py [tag]            # precision/recall of tagging_rules.py vs archive/Collection-enriched.csv
python3 scripts/deck_scorecard.py path/to/deck.md [--refresh]   # Layer 1: rules bracket, roles, curve, colors, combos
python3 scripts/goldfish.py path/to/deck.md        # Layer 2: Monte Carlo goldfish, reads <deck>-vN-plan.json
python3 scripts/propose_swaps.py path/to/deck.md [--source binder|any --max-price 10 --max-swaps 5]   # Layer 3
python3 scripts/build_dashboard.py                 # deck-dashboard.html from the reports
python3 scripts/build_report.py                    # deck-evaluation-report.html from the reports
python3 scripts/rank_collection_commanders.py      # owned legends ranked by EDHREC deck count
```

Each scorecard, goldfish and proposal run writes a markdown report next to the deck and appends a line to `deck-metrics.jsonl`. Results are deterministic for a given seed (default 20261216); compare versions on the same seed. Never hand-edit numbers in reports or HTML; regenerate them.

## Data model

- **`ManaBox_Collection.csv`** is the source of truth for owned cards: a ManaBox export plus enriched columns (`Effect`, `Type_Line`, `Card_Type`, `Card_Subtypes`, `Functional_Tags`, `CMC`, `Mana_Cost`, `Color_Identity`, `Keywords`). Replace it with each new export, rerun `enrich_collection.py`, and update `decks.json`.
- **`decks.json`** maps every ManaBox `Binder Name` to `tracked` (with its deck file), `precon` or `binder`. Only `binder` cards are free for swaps; precons stay intact. An unknown binder name stops `propose_swaps.py`. When a deck is re-sleeved before a new export, point its old binder name at the new deck file.
- **`Functional_Tags`** come from, in order (first match wins): curated tags in `archive/Collection-enriched.csv`, hand overrides in `manual_tags.json` (keyed by exact card name), then regex rules in `scripts/tagging_rules.py`. Tag names must be in `VOCABULARY`. When a rule mistags a card, add it to `manual_tags.json` rather than bending the regex.
- **`scryfall_cache.json`** caches Scryfall card JSON by name. The evaluation scripts read oracle data only from it and stop on unknown names, so enrich (or fetch) first when a deck adds new cards.
- **`bracket_rules.json`** holds the December 14, 2026 bracket limits and fast-mana Game Changers; the Game Changer list itself comes from Scryfall (`gamechangers.json`).

## Deck folders

Each commander has a folder (`yshtola-nights-blessed/`, `iroh-grand-lotus/`, `aang-master-of-elements/`, `food-and-fellowship/`, `chocobo/`, plus the untracked `hobbit-edh/`) with one subfolder per version (`<deck>-vN`). Keep only the current version in the working tree; older versions live in git history. The current versions are listed in `README.md`.

A version folder holds the deck file `<deck>-vN.md`, its plan file `<deck>-vN-plan.json` (goals, effects and protected cards for the goldfish; format in `scripts/README.md`), and the generated `-scorecard.md`, `-goldfish.md` and `-proposal.md`. A new version copies the previous plan file. `manabox/` holds ManaBox exports of the sleeved decks; the sleeved deck is the source of truth when a deck file and its export disagree.

The deck markdown format is parsed by the scripts, so keep its structure:

- `# <Deck name> EDH Deck — vN` title, then an intro naming what it replaces, and a changelog of `**Old card** → **New card**` swaps vs the previous version.
- `## Commander` with a `**Card Name**` line.
- `## Card Table`: `| Name of the Card | Quantity | CMC | Card Type | Effects | Price (TCGPlayer) |`. CMC is read from column 3.
- `## Import list` with a fenced block of `1 Card Name` lines for Archidekt/Moxfield. It must total 100 including the commander, and names must match Scryfall exactly (double-faced cards as `Front // Back`).

## HTML pages

`deck-dashboard.html` and `deck-evaluation-report.html` are generated from `scripts/dashboard_template.html` and `scripts/report_template.html`; edit the templates and builders, not the output. `PRODUCT.md` (who the pages are for, principles) and `DESIGN.md` (visual system) guide any page change. Fonts in `assets/fonts/` are inlined so the pages open offline.

## Legacy

`deck-analysis/` (prompt-based analysis frameworks) and `scripts/solitaire_test.py` predate the measured evaluation and are due to move to `archive/`. Use the scorecard, goldfish and proposal scripts for new evaluations. Bracket statements count Game Changers and disclose two-card combos.
