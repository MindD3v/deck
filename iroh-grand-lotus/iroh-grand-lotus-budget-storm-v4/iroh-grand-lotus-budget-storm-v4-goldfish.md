# Goldfish: Iroh, Grand Lotus EDH Deck — Budget Storm V4

Generated 2026-12-17 by `scripts/goldfish.py` from [iroh-grand-lotus-deck-budget-storm-v4.md](iroh-grand-lotus-deck-budget-storm-v4.md) with plan [iroh-grand-lotus-budget-storm-v4-plan.json](iroh-grand-lotus-budget-storm-v4-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: one held interaction spell per turn cycle, cast with leftover mana as if a target showed up (its triggers fire; its effect on opponents is ignored).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 73% |
| Mulligans taken (0 / 1 free / 2 / 3) | 75% / 19% / 4% / 1% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 90% / 76% |
| Missing a color, turn 3 / turn 5 | 20% / 10% |
| Mana available, turn 4 / turn 6 (average) | 4.2 / 5.8 |
| Commander cast turn (median, worst 10%) | 6, 9 (cast by turn 12 in 98%) |
| Dead cards in hand at turn 6 (average) | 0.25 |
| Dualcaster combo online (median, worst 10%) | >12, >12 (reached in 16%) |
| Lesson engine online (median, worst 10%) | >12, >12 (reached in 30%) |
| Free Lessons online (median, worst 10%) | 9, >12 (reached in 76%) |
| One opponent dead (median, worst 10%) | 10, 12 (reached in 93%) |
| Win: table dead or winning combo (median, worst 10%) | >12, >12 (reached in 49%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn >12.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Dualcaster combo (median) | Lesson engine (median) | Free Lessons (median) | Win (median, reached) |
| --- | --- | --- | --- | --- | --- |
| normal | 6 | >12 | >12 | 9 | >12, 49% |
| commander removed | 6 | >12 | >12 | 10 | >12, 36% |
| wipe | 6 | >12 | >12 | 11 | >12, 26% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Dualcaster Mage | 3% |
| Mana Geyser | 2% |
| Archmage Emeritus | 2% |
| Veyran, Voice of Duality | 1% |
| Expressive Iteration | 1% |
| Twinflame | 1% |
| Storm-Kiln Artist | 1% |
| Past in Flames | 1% |
| Goblin Electromancer | 1% |
| Mystical Tutor | 1% |
| Faithless Looting | 1% |
| Frantic Search | 1% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): Arcane Denial, Beast Within, Blasphemous Act, Boomerang Basics, Combustion Technique, Counterspell, Firebending Lesson, Iroh's Demonstration, It'll Quench Ya!, Mizzix's Mastery, Nature's Claim, Octopus Form, Origin of Metalbending, Swan Song.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.

**Plan goals:**

- Dualcaster combo (combo): Both pieces in hand with 5 mana available: infinite hasty Dualcaster copies.
- Lesson engine (engine): Iroh on the battlefield with three or more Lessons in the graveyard to flash back.
- Free Lessons (engine): Iroh on the battlefield with a cost reducer, so Lesson flashback costs nothing.
- Damage (damage)
