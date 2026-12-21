# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal Magic: The Gathering Commander (EDH) workspace. Most of it is markdown: decklists, deck analyses, swap plans and solitaire-test reports. A small set of Python scripts in `scripts/` enriches the card collection export and tests decks. It is not a git repository, and there is no build, lint or test suite.

## Commands

Run every script from the repo root (paths to data files are resolved from there). Python 3 standard library only; Scryfall and EDHREC calls need network access. `scripts/README.md` documents each script in more detail.

```bash
python3 scripts/enrich_collection.py --dry-run   # report what enrichment would change
python3 scripts/enrich_collection.py             # rewrite ManaBox_Collection.csv in place, write enrichment-diff.md
python3 scripts/calibrate_tags.py [tag]          # precision/recall of tagging_rules.py vs archive/Collection-enriched.csv
python3 scripts/solitaire_test.py path/to/deck.md [--seed N --runs N --opening-hands N --output path]
python3 scripts/verify_deck.py [path/to/deck.md] # Boros Hobbit list vs binder-only ownership (default: Giott)
python3 scripts/rank_collection_commanders.py    # owned legends ranked by EDHREC deck count
```

## Data model

- **`ManaBox_Collection.csv`** is the source of truth for owned cards. It is a ManaBox app export plus enriched columns (`Effect`, `Type_Line`, `Card_Type`, `Card_Subtypes`, `Functional_Tags`, `CMC`, `Mana_Cost`, `Color_Identity`, `Keywords`). Older exports live in git history; replace this file with each new export and rerun `enrich_collection.py`.
- **`Binder Type`** matters: `binder` rows are free to use; `deck` rows are cards already sleeved in another deck (`Binder Name` names the deck, e.g. "Scions and spellcraft v5" is the Y'shtola deck). "Owned" for swap suggestions usually means binder-only, as `verify_deck.py` enforces.
- **`Functional_Tags`** come from, in order (first match wins): curated tags in `archive/Collection-enriched.csv`, hand overrides in `manual_tags.json` (keyed by exact card name), then regex rules in `scripts/tagging_rules.py`. Tag names must be in `VOCABULARY` in `tagging_rules.py`. When a rule mistags a card, add it to `manual_tags.json` rather than bending the regex for one card.
- **`scryfall_cache.json`** caches Scryfall card JSON by name (`scryfall_fetch.py`). `solitaire_test.py` reads oracle data only from this cache and fails on names missing from it, so run an enrich (or fetch) first when a deck adds new cards.

## Deck folders

Each commander has a folder (`yshtola-nights-blessed/`, `iroh-grand-lotus/`, `aang-master-of-elements/`, `food-and-fellowship/`, `chocobo/`, `hobbit-edh/`) with one subfolder per version (`<deck>-v1`, `-v2`, ...). Only the current version of each deck is kept in the working tree; older versions live in git history (commit `31b3077`), and some current files still link to them. The `manabox/` folder holds ManaBox exports of the sleeved decks, which should match the current deck files. A version folder holds the deck file `<deck>-vN.md` plus companion files (`-analysis.md`, swap/upgrade plans, `-solitaire-test.md`, sometimes a plain `decklist.txt`).

The deck markdown format is parsed by the scripts, so keep its structure:

- `# <Deck name> EDH Deck — vN` title, then an intro naming what it replaces, and a changelog of `**Old card** → **New card**` swaps vs the previous version.
- `## Commander` with a `**Card Name**` line (required by `solitaire_test.py`).
- `## Card Table`: `| Name of the Card | Quantity | CMC | Card Type | Effects | Price (TCGPlayer) |`. The script reads CMC from column 3.
- `## Import list` with a fenced block of `1 Card Name` lines for Archidekt/Moxfield. It must total 100 including the commander, and names must match Scryfall exactly (double-faced cards as `Front // Back`).

## Analysis frameworks

`deck-analysis/deck-analysis.md` is the base instruction set for analyzing a deck: Phase 0 card familiarization (look up any unknown card on Scryfall), scored criteria, and a fixed output format (Executive Summary, Detailed Breakdown, Recommendations, Power Level & Bracket with a one-line pregame bracket statement, Red Flags). The other files in `deck-analysis/` adapt it per archetype (Esper control, spell-slinger, Orzhov aristocrats, Abzan food, Boros equipment, Bant landfall, Temur Iroh lessons). Deck files link the framework they were analyzed with; use that one when re-analyzing. Bracket statements count Game Changers and disclose two-card combos.
