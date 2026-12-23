# Goldfish: Thorin, King of Durin's Folk EDH Deck — v3

Generated 2026-12-22 by `scripts/goldfish.py` from [thorin-king-of-durins-folk-v3.md](thorin-king-of-durins-folk-v3.md) with plan [thorin-king-of-durins-folk-v3-plan.json](thorin-king-of-durins-folk-v3-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: held, never cast (no targets in a goldfish).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 75% |
| Mulligans taken (0 / 1 free / 2 / 3) | 75% / 19% / 4% / 1% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 84% / 64% |
| Missing a color, turn 3 / turn 5 | 7% / 4% |
| Mana available, turn 4 / turn 6 (average) | 3.9 / 5.2 |
| Commander cast turn (median, worst 10%) | 5, 10 (cast by turn 12 in 97%) |
| Dead cards in hand at turn 6 (average) | 0.68 |
| Treasure engine online (median, worst 10%) | 9, >12 (reached in 63%) |
| One opponent dead (median, worst 10%) | 8, 10 (reached in 99%) |
| Win: table dead or winning combo (median, worst 10%) | 11, >12 (reached in 79%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn 11.
- That is slower than Bracket 3 speed.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Treasure engine (median) | Win (median, reached) |
| --- | --- | --- | --- |
| normal | 5 | 9 | 11, 79% |
| commander removed | 5 | 10 | 12, 64% |
| wipe | 5 | 11 | >12, 21% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Ori, Plate Stacker | 9% |
| Bifur, Melodic Rider | 6% |
| Goldspan Dragon | 4% |
| Dáin of the Ancient Halls | 4% |
| The Arkenstone // Seek the Heart | 4% |
| Thorin, Company's Leader | 3% |
| Balin, Loremaster | 3% |
| An Unexpected Party // At the Door | 3% |
| Smaug the Magnificent | 3% |
| Thorin, Mountain-king | 3% |
| Big Score | 2% |
| Fíli the Pathfinder | 2% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): Blasphemous Act, Boros Charm, Flawless Maneuver, Path to Exile, Reprieve, Swords to Plowshares, Thorin's Last Stand, Unbreakable Formation, Vandalblast.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.

**Plan goals:**

- Treasure engine (engine): Thorin on the battlefield with a second card that makes Treasure or Dwarves every turn.
- Damage (damage)
