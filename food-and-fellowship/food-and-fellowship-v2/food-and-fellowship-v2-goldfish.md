# Goldfish: Food and Fellowship EDH Deck — v2

Generated 2026-12-20 by `scripts/goldfish.py` from [food-and-fellowship-v2.md](food-and-fellowship-v2.md) with plan [food-and-fellowship-v2-plan.json](food-and-fellowship-v2-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: held, never cast (no targets in a goldfish).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 79% |
| Mulligans taken (0 / 1 free / 2 / 3) | 79% / 17% / 4% / 1% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 90% / 75% |
| Missing a color, turn 3 / turn 5 | 14% / 5% |
| Mana available, turn 4 / turn 6 (average) | 4.2 / 5.8 |
| Commander cast turn (median, worst 10%) | 4, 5 (cast by turn 12 in 100%) |
| Dead cards in hand at turn 6 (average) | 0.27 |
| Exquisite Blood combo online (median, worst 10%) | >12, >12 (reached in 8%) |
| Food engine online (median, worst 10%) | 7, >12 (reached in 76%) |
| Drain engine online (median, worst 10%) | 8, >12 (reached in 75%) |
| One opponent dead (median, worst 10%) | 9, 10 (reached in 99%) |
| Win: table dead or winning combo (median, worst 10%) | 11, >12 (reached in 72%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn 11.
- That is slower than Bracket 3 speed.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Exquisite Blood combo (median) | Food engine (median) | Drain engine (median) | Win (median, reached) |
| --- | --- | --- | --- | --- | --- |
| normal | 4 | >12 | 7 | 8 | 11, 72% |
| commander removed | 4 | >12 | 8 | 9 | 12, 64% |
| wipe | 4 | >12 | >12 | 10 | >12, 11% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Sanguine Bond | 4% |
| Witch of the Moors | 4% |
| Exquisite Blood | 3% |
| Blossoming Bogbeast | 2% |
| Treebeard, Gracious Host | 2% |
| Gyome, Master Chef | 1% |
| Mirkwood Bats | 1% |
| Bilbo, Birthday Celebrant | 1% |
| Well of Lost Dreams | 1% |
| Merry, Warden of Isengard | 1% |
| Samwise Gamgee | 1% |
| Nadier's Nightblade | 1% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): Anguished Unmaking, Banquet Guests, Defile, Farmer Cotton, Fumigate, Heroic Intervention, Mortify, Nature's Claim, Path to Exile, Prismatic Ending, Swords to Plowshares, Toxic Deluge.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.
- **Partner:** Sam, Loyal Attendant starts in the command zone and is cast like any other card; commander tax, commander damage and the stress modes apply only to Frodo, Adventurous Hobbit.

**Plan goals:**

- Exquisite Blood combo (combo): Assumes a life gain or drain follows, which this deck does nearly every turn.
- Food engine (engine): Sam on the battlefield with a second steady Food maker.
- Drain engine (engine): A card that turns life gain or token churn into opponents' life loss.
- Damage (damage)
