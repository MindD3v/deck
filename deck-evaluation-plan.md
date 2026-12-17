# Deck Evaluation Plan

A plan to replace the prompt-based deck analyses with measured, repeatable deck evaluation that ends in a concrete list of swaps. Status: design agreed (2026-12-15). Layers 1 and 2 built (2026-12-16) and run on all five tracked decks (2026-12-17); see [Progress](#progress).

## Goals

- Measure how well a deck works with numbers that are the same every run and comparable between versions (v4 vs v5).
- End every evaluation with a **proposal**: a list of swaps (what goes out, what comes in, where it comes from, and why) and the full proposed card list.
- Prefer cards already owned: binder first, then other tracked decks, then buying singles. Precons are a last resort.
- Keep human judgment for what numbers can't see (theme, fun, playgroup fit), in a short checklist.
- Follow the repo's conventions: Python 3 standard library only, run from the repo root, network results cached as JSON.

## Scope

- **In:** evaluating and improving existing decks. A new brew is handled the same way: write a draft 100-card list, then score it.
- **Out for now:** generating a deck from a commander, opponent interaction beyond the two stress modes, Forge AI games, any HTML dashboard.

## Power target

Brackets follow the **December 14, 2026 update** (Commander Brackets beta). Decks aim for **Bracket 4 (High-Power)**; decks without two-card combos may sit at the top of **Bracket 3 (Clash)**. Stay out of Bracket 5 (Unlimited). This replaces the earlier "high 3 to mid 4" target, which was stated in the old system.

| # | Name | Game Changers | Two-card combos | Extra turns | Mass land denial | Setup turns before losing |
|---|---|---|---|---|---|---|
| 1 | Exhibition | none | none | not multiple | none | about 9 |
| 2 | Battlecruiser | none | none | not multiple | none | about 8 |
| 3 | Clash | up to 3, no fast mana | none | not multiple | none | about 7 |
| 4 | High-Power | up to 6, at most 3 fast mana | allowed | allowed | none | about 5 |
| 5 | Unlimited | no limit | no limit | no limit | no limit | not given |

Old Brackets 4 and 5 merged into the new 5; the new 4 comes from the top of the old 3. Tutors are no longer a bracket rule. Wizards calls the brackets expectations, not hard rules.

The scorecard reports two separate things:

1. **Rules bracket** (1 to 5, with reasons) from `bracket_rules.json`: Game Changer count, fast-mana Game Changer count, two-card combos, more than one extra-turn card, mass land denial. Tutor count is context only.
2. **Speed** from the goldfish: engine and kill turns compared with the official setup turns (about 7 for Bracket 3, about 5 for Bracket 4). A goldfish has no opponents, so this is a rough guide.

## Why replace the current setup

- **`deck-analysis/`** holds 10 prompt files (about 2,700 lines), mostly copies of one base checklist. Each analysis is an opinion with invented scores. Two runs can disagree, and versions can't be compared.
- **`scripts/solitaire_test.py`** is a real goldfish, but it is about 1,700 lines tuned to specific decks, with about 76 hard-coded card names. It plays a handful of games per test, so the results are anecdotes, not statistics.
- **Tag quality** (from `calibrate_tags.py`): precision 0.92, recall 0.82 overall, but `removal` recall is 0.75 and `reanimation` 0.46. The vocabulary has no win condition, engine, payoff, ritual or cost reducer tags.

## Research summary

1. **Ratio templates** (Command Zone template, "8x8"): about 36 to 38 lands, 10 ramp, 10 draw, 8 to 10 removal, 2 to 4 board wipes. A starting point only; even supporters say to playtest past it.
2. **Mana math** (Frank Karsten, Mark Schulze): land counts and colored sources come from probability. Scaling Karsten gives about 37 to 41 lands, fewer with heavy ramp. Monte Carlo simulation handles this directly.
3. **Existing simulators**: Cadiac/goldfisher (60-card combo, ideas only), mtg-mana-simulator (mana only), Forge (Java rules engine with headless Commander games, weak AI). None fits; Forge is a possible later step.
4. **Data sources** (checked against the live endpoints on 2026-12-15):

| Source | What we use | Notes |
| --- | --- | --- |
| Commander Spellbook `POST /find-my-combos` | Combos fully in the deck (`included`) and one card away (`almostIncluded`) | Takes plain card names (JSON or text). Unknown names are dropped silently. Fields: `uses[].card.name`, `produces[].feature.name`, `description`, `manaNeeded`. Follow `next` for paging. |
| Commander Spellbook `POST /estimate-bracket` | Combo flags (`definitelyTwoCard`, `speed`, `extraTurn`, `massLandDenial`) and a letter tag | Returns a letter (R Ruthless, S Spicy, P Powerful, O Oddball, C Core, E Exhibition), not 1 to 5, and no reasons. A test deck with one two-card combo came back "R". The letters predate the December 2026 brackets. Shown as a second opinion only. About 80 requests a minute is safe; credit commanderspellbook.com. |
| EDHREC `json.edhrec.com/pages/commanders/<slug>.json` | Per card: `synergy`, `lift`, `num_decks`, `potential_decks` | Unofficial and undocumented. Inclusion % = `num_decks / potential_decks`. Slug: lowercase, drop apostrophes and commas, spaces to hyphens, front face only for double-faced cards. A wrong slug returns 403. Bracket pages still use the old brackets: `exhibition`, `core`, `upgraded` (old 3), `optimized` (old 4); new-name pages return 403 as of 2026-12-15. Average deck at `/pages/average-decks/<slug>.json`. |
| Scryfall | Card data (existing cache), `game_changer` field, prices | `is:gamechanger` search returns the current list (59 cards, already matching the December 2026 update) in one request. It does not give the Game Changer category, so the 12 fast-mana cards are kept in `bracket_rules.json`. Requires `User-Agent` and `Accept` headers; 2 requests a second for search. |

All requests use a generic User-Agent and send no personal details.

## Design

### Card roles

- Tags are computed **per card name**, not per collection row, using the existing order: curated tags in `archive/Collection-enriched.csv`, then `manual_tags.json`, then the regex rules in `tagging_rules.py`, run on `scryfall_cache.json`. This works for cards not owned. `ManaBox_Collection.csv` is only the source of ownership.
- Tag misses (such as removal) are fixed in `manual_tags.json` when a scorecard shows a card with no role.
- Deck-specific roles (win condition, engine, payoff) live in the deck's plan file, not in global tags.
- Every card name is checked against the Scryfall cache before any network call; an unknown name stops the run.

### Layer 1: Static scorecard

Instant and deterministic. Reports:

- **Role counts**: lands, ramp, draw, removal, board wipes, protection, tutors, and the plan file's roles. Shown next to template ranges and EDHREC averages as context, not pass/fail.
- **Mana curve**: average mana value, count per mana value, nonland cards at 5 or more.
- **Color requirements**: colored pips needed vs colored sources, Karsten style.
- **Rules bracket** (1 to 5) computed by us, with reasons, for example "2 Game Changers, 1 two-card combo: Exquisite Blood + Sanguine Bond". Built from `bracket_rules.json`, the Scryfall Game Changer list and Spellbook's combo flags. Combos Spellbook marks only *arguably* two-card count as two-card, because the official rule ("No two-card combos") has no exception. Spellbook's letter is shown beside it.
- **Combos one card away**: listed with whether the missing card is owned and whether adding it changes the bracket, so a combo is never added by accident.
- **EDHREC comparison** against the old `upgraded` and `optimized` pages combined (closest to the Bracket 4 target), falling back to the all-brackets page. Switch to new bracket pages when EDHREC publishes them.

### Layer 2: Goldfish (Monte Carlo)

Plays the deck alone, thousands of times, with fixed seeds.

- **Mulligan:** London mulligan with the free first mulligan. One generic keep rule: 2 to 5 lands, at least one play by turn 3, colors castable. The plan file may say "this card makes a hand a keep".
- **Modeled effects:** lands; mana rocks, mana creatures and land ramp; card draw (the "draw N" amount); tutors (fetch the missing plan piece); rituals and cost reducers; creature power and tokens with a stated size for damage plans. Everything else is "cast, no effect" unless the plan file gives the card a simple effect ("counts as 2 draw", "creates 3 1/1s").
- **Modes:** normal games, plus two stress modes: commander removed the first time it's cast, and a board wipe on turn 5 or 6. Each reports how much the engine or kill turn slips.
- **Runs:** 2,000 normal games, 500 per stress mode, 5,000 opening hands for keep rate. Fixed default seed; `--runs` and `--seed` override.
- **Code:** a new `goldfish.py`. The reusable mana code from `solitaire_test.py` (cost payment, filters, signets, enters-tapped) moves into a shared module.

Metrics:

| Metric | What it tells you |
| --- | --- |
| Keep rate of the opening 7 | Does the deck start? |
| Land drops hit on turns 1 to 4 | Is the land count right? |
| Missing a color by turn 3 / 5 | Is the fixing enough? |
| Commander cast turn (median, worst 10%) | Speed of the core plan |
| Mana available on turns 4 and 6 | Ramp effectiveness |
| Cards dead in hand by turn 6, per card | Curve and castability; feeds cut candidates |
| Engine online turn per plan goal (median, worst 10%) | Speed vs the power target |
| Damage plans: turn to deal 40 and 120, and commander damage (21) separately | Kill speed |

### Plan file

`<deck>-vN/<deck>-vN-plan.json`, optional. A deck can list several goals; the report shows each and the earliest.

- **combo**: named pieces on the battlefield or in hand, plus the mana to finish.
- **engine**: commander on the battlefield plus N cards from a named list or tag (for example, Iroh with 3 lessons in the graveyard).
- **damage**: attack with everything, unblocked, each turn.

The plan file also holds card effect overrides, keep-hand cards, and protected cards (never cut candidates). A deck without a plan file still gets Layer 1, mana and consistency metrics, and commander cast turn.

### Layer 3: Swap proposal

**Candidates**

- **Cut:** EDHREC inclusion under about 5% and synergy at or below 0, sorted by how often the goldfish leaves the card dead in hand. Plan file cards are never cut. The 5% and 0 cutoffs are first guesses, tuned during calibration.
- **Add:** within color identity, ranked by inclusion % with synergy above 0, lift shown. Usually the incoming card fills the same role as the outgoing one. A swap may move a slot from a crowded role to a short one (for example "removal 6, low compared to EDHREC averages"), and the reason says so.

**Where cards come from** (`--source`, default `binder`)

1. **Binder cards** (all `binder` rows, including the "Food and fellowship deck" binder).
2. **Tracked decks** (`binder+decks`): only when the card is clearly better than the best binder option for that role, isn't in the donor's plan file, the donor gets its own best binder replacement in the same proposal, and the gain outweighs the donor's measured metric loss (shown).
3. **Buying singles** (`any`, and also shown under `binder+decks`): Scryfall USD price from the cache, `--max-price` per card (default $10), with the total cost.
4. **Precons**: only with `--allow-precons`, only when no binder or tracked-deck card fills the role and the single is expensive. Every precon suggestion sits next to its buy-single option. The goal is to keep precons intact.

The tool counts physical copies, so it never puts one copy in two decks. Basic lands are unlimited.

**Testing.** At most 5 swaps by default (`--max-swaps`). Each swap is tested alone with the same shuffles, then the full package together. Swaps that add nothing in the package are dropped.

**Output: `<deck>-vN/<deck>-vN-proposal.md`**

1. Swaps table: Out | In | Source (binder name, donor deck, or "buy $X") | Why.
2. Before/after metrics for the whole package.
3. The full proposed 100-card import list for Archidekt or Moxfield.

Each "why" is one or two plain lines from: the role, the goldfish change, EDHREC inclusion and synergy, and any bracket change. Example: "Ramp. Mana by turn 4 +0.4, dead-in-hand 9% → 3%. EDHREC 41%, synergy +0.22. Bracket unchanged."

The tool never edits or creates deck files. You create vN+1 as today.

### Deck map

`decks.json`, kept by hand, maps each ManaBox `Binder Name` to its kind:

- `tracked`, with the deck file path (for example "Scions and spellcraft v5" to the Y'shtola v5 file);
- `precon` (Counter Blitz, Limit Break, Revival Trance, The Hosts of Mordor, Riders of Rohan, Elven Council, Red-White, Blue-Black);
- `binder`.

An unknown binder name stops the run, so a newly sleeved deck is never treated as free cards.

### Caches and history

| File | Content | Refresh |
| --- | --- | --- |
| `scryfall_cache.json` | Card data (existing) | As today |
| `gamechangers.json` | `is:gamechanger` list with fetch date | Older than 7 days |
| `edhrec_cache.json` | EDHREC commander pages | Older than 30 days, or `--refresh` |
| `spellbook_cache.json` | Spellbook responses per deck list | Older than 30 days, or `--refresh` |
| `deck-metrics.jsonl` | One line per run: deck, version, date, seed, every metric | Appended |

Reports are markdown for you; `deck-metrics.jsonl` is for Claude when comparing versions and suggesting swaps.

## Files (proposed)

| File | Role |
| --- | --- |
| `scripts/deck_io.py` | Deck markdown parser and per-name tagging |
| `scripts/mana.py` | Mana payment code moved from `solitaire_test.py` |
| `scripts/deck_scorecard.py` | Layer 1, writes `<deck>-vN-scorecard.md` |
| `scripts/goldfish.py` | Layer 2 |
| `scripts/propose_swaps.py` | Layer 3, writes `<deck>-vN-proposal.md` |
| `scripts/edhrec_fetch.py`, `scripts/spellbook_fetch.py` | Network clients with caches |
| `decks.json` | Binder name to deck map |
| `bracket_rules.json` | Per-bracket limits and the 12 fast-mana Game Changers, dated 2026-12-14. Edit when Wizards updates (next check-in March 8, 2027). |
| `deck-evaluation.md` | How to read the reports, plus a 6 to 8 item judgment checklist (theme, fun, playgroup fit, salt) |

The deck markdown format stays as it is.

## Rollout

1. **Layer 1** on Y'shtola v5, then all tracked decks. Fix tag misses in `manual_tags.json`.
2. **Layer 2** on Y'shtola v5, compared with its solitaire report; then Iroh v4 as the hardest case (lessons and storm).
3. **Calibrate**: run all tracked decks and compare speeds with the official setup turns (about 7 for Bracket 3, about 5 for Bracket 4). Tune the cut and add cutoffs.
4. **Layer 3** on one real swap decision.
5. **Archive**: move `deck-analysis/` and `scripts/solitaire_test.py` into `archive/` once the new results line up with the old reports. Update `CLAUDE.md` and `scripts/README.md`.
6. **Later, optional**: Forge headless games for interactive testing.

## Progress

### 2026-12-16: Layer 1 on Y'shtola v5

**Built**

| File | What it does |
| --- | --- |
| `scripts/deck_scorecard.py` | The scorecard. `python3 scripts/deck_scorecard.py <deck.md> [--refresh]` |
| `scripts/deck_io.py` | Deck parser, oracle lookup by name, per-name tags, binder ownership |
| `scripts/edhrec_fetch.py` | EDHREC commander pages and average decks, pooled across the `upgraded` and `optimized` pages |
| `scripts/spellbook_fetch.py` | Commander Spellbook `find-my-combos` and `estimate-bracket` |
| `scripts/web.py` | JSON over HTTP and the dated cache |
| `scripts/scryfall_fetch.py` (changed) | Added lookup by card name and the `is:gamechanger` list |
| `bracket_rules.json` | December 14, 2026 bracket limits and the 12 fast-mana Game Changers |
| `deck-metrics.jsonl` | First history line |

Output: [`yshtola-nights-blessed-v5-scorecard.md`](yshtola-nights-blessed/yshtola-nights-blessed-v5/yshtola-nights-blessed-v5-scorecard.md).

**Results**

- **Rules bracket 4 (High-Power), in target.** Exquisite Blood + Vito and Exquisite Blood + Sanguine Bond are two-card combos, so Bracket 3 is out. 3 Game Changers (Cyclonic Rift, Demonic Tutor, Enlightened Tutor), no fast mana. Spellbook's letter: Spicy.
- **Ramp is light:** 9, against 10 to 12 (template) and 13 to 14 (EDHREC average decks).
- **Card draw is heavy:** 20, against 10 to 12 (template) and 16 to 17 (EDHREC).
- **Lands 36, average mana value 2.90, no color shortfall** (white pips 17% vs 32% of land sources; blue and black 42% each vs 33% and 35%).
- **7 cut candidates**, all missing from EDHREC's top ~300 cards for the commander: Ponder, Preordain, Mind Stone, Painful Truths, Feed the Swarm, Prismatic Ending, Suspended Sentence. Several cost under 3, so they don't trigger Y'shtola.
- **13 nonland cards with no role tag**, mostly engines and win conditions (Kambal, Exquisite Blood, Propaganda, Papalymo). These go in the plan file in Layer 2.
- **30 combos one card away;** none of the missing cards are in the binder.
- Top EDHREC cards not in the deck include Deadly Rollick, Reliquary Tower, Rhystic Study, Delney, Smothering Tithe and Fierce Guardianship; none are in the binder.

**Decisions made while building**

- Arguable two-card combos count toward the rules bracket (see Layer 1). Counting only Spellbook's "definitely two-card" combos gave Bracket 3.
- "Not on EDHREC's page" counts as a cut candidate signal, labeled as such, since the page lists only the most-played cards.

**Follow-ups**

- The deck file's pregame statement still says Bracket 3; it should say Bracket 4 under the December 2026 rules.
- Decide whether `edhrec_cache.json`, `spellbook_cache.json` and `gamechangers.json` go in `.gitignore` (like `scryfall_cache.json`); keep `deck-metrics.jsonl` tracked.
- ~~Next: Layer 1 on the other tracked decks, or Layer 2 (goldfish) on Y'shtola.~~ Layer 2 done, see below.

### 2026-12-16: Layer 2 on Y'shtola v5

**Built**

| File | What it does |
| --- | --- |
| `scripts/goldfish.py` | The goldfish. `python3 scripts/goldfish.py <deck.md> [--runs N --stress-runs N --hands N --seed N --interaction hold\|one_per_turn]`. About 2 seconds for the defaults. |
| `scripts/mana.py` | Card model read from oracle text: costs, what lands and rocks tap for, enters-tapped conditions, fetch lands, land ramp, one-shot draw and discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells |
| `yshtola-nights-blessed-v5-plan.json` | First plan file: goals, repeated triggers, effect overrides, interaction mode |
| `scripts/README.md` (changed) | Documents the deck evaluation scripts |
| `deck-metrics.jsonl` | Two goldfish lines, one per interaction mode |

Output: [`yshtola-nights-blessed-v5-goldfish.md`](yshtola-nights-blessed/yshtola-nights-blessed-v5/yshtola-nights-blessed-v5-goldfish.md). Seed 20261216, 2,000 normal games, 500 per stress mode, 5,000 opening hands, on the play, up to turn 12.

**Results**

- **Consistent start.** Keep rate 72% (20% take the free mulligan). Y'shtola is cast on turn 4 at the median and by turn 6 in the worst 10%. 0.35 dead cards in hand at turn 6. A color is missing on turn 3 in 13% of games and on turn 5 in 5%.
- **Light ramp shows.** The fourth land drop is hit by turn 4 in 66% of games; average mana is 4.3 on turn 4 and 5.9 on turn 6.
- **Slow close.** Win (table dead or Exquisite Blood combo) at a median of turn 11, 77% by turn 12. That is slower than Bracket 3 speed (about 7 turns), although the rules bracket is 4.
- **The combo is the slow part.** Exquisite Blood combo by turn 12 in 65% of games (median turn 11). The drain engine (Y'shtola plus a draw-on-drain card) comes online at a median of turn 7, in 87% of games.
- **Fragile to wipes.** Commander removed on the turn she lands: win median turn 12, 61%. Wipe after turn 5: under half the games win by turn 12.
- **Most common dead cards** at turn 6: Dig Through Time (6%), Treasure Cruise (5%), Sanguine Bond and Exquisite Blood (3% each).

**Decisions made while building**

- **Interaction modes.** A goldfish has no targets, so by default removal and counterspells are held and never cast (`hold`). Because Y'shtola's drain triggers on noncreature spells, the plan file can set `one_per_turn`: one held spell is cast each turn cycle with leftover mana, its triggers fire, and its effect on opponents is ignored. Y'shtola's plan uses `one_per_turn` (confirmed 2026-12-17). With `hold`, the win median is turn 12 (62%) and the combo reaches 56%.
- **Keep rule.** Keep 2 to 5 lands plus a play of mana value 3 or less that the hand's own lands can cast, or a card the plan lists in `keep_cards`. Stricter than the old solitaire report, which kept 9 of 10 hands.
- **Combo as a win.** A combo goal with `wins: true` ends the game when assembled; for Exquisite Blood it assumes a life gain trigger follows.
- **Dead cards** exclude held interaction and X drain spells (Exsanguinate), which wait for mana on purpose.

**Not modeled yet** (each likely makes the clock look slower than it is)

- Wizard tokens from Transpose and Circle of Power that ping on noncreature spells.
- Fandaniel, Kambal, Krile and Emet-Selch triggers.
- Scry and surveil; the untap part of Frantic Search, Rewind and Unwind; graveyard casting.

**Follow-ups**

- ~~Confirm the interaction mode for Y'shtola~~ Confirmed 2026-12-17: `one_per_turn` for Y'shtola and other decks whose engine triggers on casting spells; `hold` for the rest. Swap tests compare a deck against itself in the same mode.
- Review the plan file's goals and triggers.
- Model the missing triggers above if the user wants a closer clock.
- ~~Next: Layers 1 and 2 on the other tracked decks~~ Done 2026-12-17, see below.

### 2026-12-17: Layers 1 and 2 on the other tracked decks

**Changed**

| File | Change |
| --- | --- |
| `scripts/deck_io.py`, `scripts/deck_scorecard.py`, `scripts/edhrec_fetch.py` | Partner commanders (Frodo and Sam): both colors, both sent to Spellbook, EDHREC's page for the pair |
| `scripts/deck_scorecard.py` | A deck whose cards allow Bracket 1 or 2 now reads "the cards also fit Bracket 3", since Brackets 1 to 3 differ only by Game Changers and intent |
| `scripts/goldfish.py`, `scripts/mana.py` | Partner in the command zone; a general event system for plan files (see `scripts/README.md`): tokens, life gain, landfall, attack and combat damage triggers, activations, anthems, trigger doubling, bending and transform, graveyard casting, storm damage, your own life total. Y'shtola's results are unchanged. |
| `chocobo-budget-v2.md` | Added the missing `## Import list`, built from its card table (matches the ManaBox export) |
| `food-and-fellowship-v2.md` | Matched to the sleeved deck (ManaBox export): two Forests → The Shire and Exquisite Blood, then Motivated Pony → Witch's Oven at the user's request. Pregame statement now Bracket 4 (Exquisite Blood + Sanguine Bond). Plan file: combo goal, The Shire, Oven loop. |
| Four plan files | Drafts for Food, Chocobo, Aang and Iroh; each `_comment` lists what it leaves out |

**Results** (goldfish, median turn and share of games by turn 12)

| Deck | Rules bracket | Commander | Engine online | One opponent dead | Win | Wipe after turn 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Y'shtola v5 | 4 (combo) | 4 | Drain 7 (87%) | 10 | 11 (77%) | under 50% |
| Food and Fellowship v2 | 4 (combo) | 4 | Food 7 (76%), drain 8 (75%), Exquisite Blood combo 8% | 9 | 12 (70%) | 10% |
| Chocobo v2 | 4 (4 Game Changers) | 4 | Landfall 7 (86%), team pump 6 (92%) | 8 | 10 (93%) | 72% |
| Aang v3 | 4 (combo) | 5 | Transform by turn 12 in 44%, Appa combo 20% | 9 | over 12 (49%) | 9% |
| Iroh v4 | 4 (combo) | 6 | Storm engine 8 (83%), Dualcaster combo 14% | 10 | over 12 (45%) | 28% |

Food's row is after the Witch's Oven swap. Every deck's goldfish win is slower than Bracket 3 speed (about 7 turns). Real games are slower still, so these numbers compare decks and versions; they don't place a deck in a bracket.

**Scorecard notes**

- Chocobo is Bracket 4 only by Game Changer count (Crop Rotation, Cyclonic Rift, Seedborn Muse, Worldly Tutor); cutting one makes it Bracket 3. Card draw 5 (EDHREC average 7).
- Iroh's blue and red are 88% of its colored pips but 66% of its colored land sources; green has a third of the sources for 12% of the pips.
- Aang has 7 card draw sources (EDHREC average 8 to 9). Missing a color on turn 3 in 49% of games is expected for five colors; black is only 2 cards.
- Cards with no role tag: Iroh 11, Aang 15, Chocobo 29, Food 19. Most are engine pieces now in the plan files; a few are tag misses (Sleight of Hand, Accumulate Wisdom).

**Decisions made while building**

- The sleeved deck is the source of truth when a deck file and its ManaBox export disagree (Food and Fellowship, 2026-12-17).
- Food and Fellowship, after aligning: Motivated Pony → Witch's Oven at the user's request. Goldfish win moved from turn 11 (75%) to turn 12 (70%); the Pony's team pump is worth more against a goldfish with no blockers than the Oven loop's 1 drain a turn.
- Iroh uses `interaction: one_per_turn`, like Y'shtola: its Lessons and counterspells are also storm fuel. Food, Chocobo and Aang use `hold`.
- Food's partner Sam starts in the command zone and is cast like any card; commander tax, commander damage and the stress modes apply to Frodo only.
- Aang's waterbend activations are paid with mana only (real waterbend can also tap creatures and artifacts), and Iroh's Lesson flashback isn't modeled in the Aang deck, so Aang's transform rate is a floor.

**Follow-ups**

- Review the four draft plan files.
- Fix the tag misses in `manual_tags.json` (rollout step 1).
- Calibrate (rollout step 3): compare these speeds with how the decks feel in real games, then tune the cut and add cutoffs.
- Then Layer 3, starting with `decks.json`.

## Sources

- [Archidekt Commander deck template](https://archidekt.com/decks/1432712/commander_deck_template)
- [ScrollVault: How to build a Commander deck](https://scrollvault.net/guides/commander-deck-building.html)
- [Nerd Leagues: the 8x8 method](https://www.nerdleagues.com/blog/deck-building-basics-ratios-curves-the-8x8-method)
- [Lenses for EDH deckbuilding (critique)](https://ouifi-dev.pages.dev/posts/edh-deckbuilding-lenses)
- [Schulze: The math of mana bases in Commander](https://medium.com/@schulze.mtg/the-math-of-landbases-in-magic-the-gathering-commander-3f03aadac92c)
- [CoolStuffInc: How many lands should you run](https://coolstuffinc.com/a/markwischkaemper-07262022-commander-mana-bases-how-many-lands-should-you-run)
- [Draftsim: How many lands](https://draftsim.com/mtg-how-many-lands/)
- [Cadiac/goldfisher](https://github.com/Cadiac/goldfisher)
- [mtg-mana-simulator](https://libraries.io/pypi/mtg-mana-simulator)
- [Forge AI wiki (headless sim)](https://github.com/Card-Forge/forge/wiki/ai)
- [Commander Spellbook](https://commanderspellbook.com) and its API schema at `backend.commanderspellbook.com/schema/`
- [EDHREC: How to use Commander Spellbook](https://edhrec.com/guides/how-to-use-commander-spellbook-the-combo-search-engine)
- [EDHREC: From synergy to lift](https://edhrec.com/articles/from-synergy-to-lift-the-math-behind-edhrecs-new-era)
- [Scryfall API docs](https://scryfall.com/docs/api)
- [Wizards: Commander Brackets update, December 14, 2026](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-december-14-2026)
- [Playgroup: Game Changers list](https://playgroup.gg/commander/game-changers)
