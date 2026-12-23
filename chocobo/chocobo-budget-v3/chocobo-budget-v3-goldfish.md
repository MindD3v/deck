# Goldfish: Choco, Seeker of Paradise EDH Deck - Budget v3

Generated 2026-12-21 by `scripts/goldfish.py` from [chocobo-budget-v3.md](chocobo-budget-v3.md) with plan [chocobo-budget-v3-plan.json](chocobo-budget-v3-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: held, never cast (no targets in a goldfish).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 73% |
| Mulligans taken (0 / 1 free / 2 / 3) | 75% / 19% / 5% / 2% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 87% / 73% |
| Missing a color, turn 3 / turn 5 | 13% / 6% |
| Mana available, turn 4 / turn 6 (average) | 4.1 / 6.3 |
| Commander cast turn (median, worst 10%) | 4, 7 (cast by turn 12 in 99%) |
| Dead cards in hand at turn 6 (average) | 0.64 |
| Landfall engine online (median, worst 10%) | 7, >12 (reached in 85%) |
| Team pump online (median, worst 10%) | 6, 11 (reached in 93%) |
| One opponent dead (median, worst 10%) | 8, 9 (reached in 99%) |
| Win: table dead or winning combo (median, worst 10%) | 10, 12 (reached in 94%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn 10.
- That is slower than Bracket 3 speed.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Landfall engine (median) | Team pump (median) | Win (median, reached) |
| --- | --- | --- | --- | --- |
| normal | 4 | 7 | 6 | 10, 94% |
| commander removed | 4 | 8 | 7 | 11, 87% |
| wipe | 4 | 8 | 7 | 12, 76% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Perch Protection | 5% |
| Gwaihir the Windlord | 5% |
| Emeria Angel | 4% |
| Bartz and Boko | 4% |
| Kangee, Sky Warden | 3% |
| Tawnos, the Toymaker | 3% |
| Mirari's Wake | 3% |
| Tatyova, Benthic Druid | 3% |
| Murmuration | 3% |
| Kastral, the Windcrested | 3% |
| Chocobo Racetrack | 3% |
| Seedborn Muse | 3% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): Austere Command, Beast Within, Chocobo Kick, Counterspell, Cyclonic Rift, Dazzling Denial, Heroic Intervention, Mockingbird, Path to Exile, Swords to Plowshares.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.

**Plan goals:**

- Landfall engine (engine): Choco on the battlefield with a card that turns land drops into tokens, counters or cards.
- Team pump (engine): An anthem or attack pump on the battlefield.
- Damage (damage)
