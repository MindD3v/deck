# Goldfish: Y'shtola, Night's Blessed EDH Deck — v5

Generated 2026-12-17 by `scripts/goldfish.py` from [yshtola-nights-blessed-v5.md](yshtola-nights-blessed-v5.md) with plan [yshtola-nights-blessed-v5-plan.json](yshtola-nights-blessed-v5-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: one held interaction spell per turn cycle, cast with leftover mana as if a target showed up (its triggers fire; its effect on opponents is ignored).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 72% |
| Mulligans taken (0 / 1 free / 2 / 3) | 72% / 20% / 6% / 2% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 85% / 66% |
| Missing a color, turn 3 / turn 5 | 13% / 5% |
| Mana available, turn 4 / turn 6 (average) | 4.3 / 5.9 |
| Commander cast turn (median, worst 10%) | 4, 6 (cast by turn 12 in 100%) |
| Dead cards in hand at turn 6 (average) | 0.35 |
| Exquisite Blood combo online (median, worst 10%) | 11, >12 (reached in 65%) |
| Drain engine online (median, worst 10%) | 7, >12 (reached in 87%) |
| One opponent dead (median, worst 10%) | 10, 12 (reached in 94%) |
| Win: table dead or winning combo (median, worst 10%) | 11, >12 (reached in 77%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn 11.
- That is slower than Bracket 3 speed.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Exquisite Blood combo (median) | Drain engine (median) | Win (median, reached) |
| --- | --- | --- | --- | --- |
| normal | 4 | 11 | 7 | 11, 77% |
| commander removed | 4 | 12 | 8 | 12, 61% |
| wipe | 4 | >12 | 8 | >12, 48% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Dig Through Time | 6% |
| Treasure Cruise | 5% |
| Sanguine Bond | 3% |
| Exquisite Blood | 3% |
| Murderous Rider // Swift End | 2% |
| Fandaniel, Telophoroi Ascian | 2% |
| Archmage Emeritus | 2% |
| Helm of the Ghastlord | 1% |
| Circle of Power | 1% |
| Alphinaud Leveilleur | 1% |
| Ophidian Eye | 1% |
| Emet-Selch of the Third Seat | 1% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): Anguished Unmaking, Counterspell, Cyclonic Rift, Damn, Dismember, Feed the Swarm, Negate, Observed Stasis, Prismatic Ending, Rewind, Snuff Out, Sublime Epiphany, Suspended Sentence, Swords to Plowshares, Toxic Deluge, Unwind, Vindicate, Void Rend.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.

**Plan goals:**

- Exquisite Blood combo (combo): Assumes a life gain trigger follows (Y'shtola, Papalymo, Kambal or Krile).
- Drain engine (engine): Y'shtola on the battlefield with a card that turns her drain into cards.
- Damage (damage)
