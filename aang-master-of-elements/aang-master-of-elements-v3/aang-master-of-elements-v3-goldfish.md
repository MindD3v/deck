# Goldfish: Aang, Master of Elements EDH Deck — v3

Generated 2026-12-20 by `scripts/goldfish.py` from [aang-master-of-elements-v3.md](aang-master-of-elements-v3.md) with plan [aang-master-of-elements-v3-plan.json](aang-master-of-elements-v3-plan.json).
Seed 20261216: 2,000 normal games, 500 per stress mode, 5,000 opening hands. On the play, three opponents who do nothing, up to turn 12.

Interaction: held, never cast (no targets in a goldfish).

## Summary

| Metric | Result |
| --- | --- |
| Opening 7 is a keep | 72% |
| Mulligans taken (0 / 1 free / 2 / 3) | 71% / 22% / 5% / 2% |
| Land drops hit, turns 1 / 2 / 3 / 4 | 100% / 100% / 91% / 80% |
| Missing a color, turn 3 / turn 5 | 49% / 20% |
| Mana available, turn 4 / turn 6 (average) | 4.3 / 6.2 |
| Commander cast turn (median, worst 10%) | 5, 9 (cast by turn 12 in 97%) |
| Dead cards in hand at turn 6 (average) | 0.58 |
| Aang transformed online (median, worst 10%) | >12, >12 (reached in 41%) |
| Appa combo online (median, worst 10%) | >12, >12 (reached in 18%) |
| Searing Touch combo online (median, worst 10%) | >12, >12 (reached in 0%) |
| Ally engine online (median, worst 10%) | 12, >12 (reached in 52%) |
| One opponent dead (median, worst 10%) | 9, 12 (reached in 95%) |
| Win: table dead or winning combo (median, worst 10%) | >12, >12 (reached in 47%) |

## Speed against the brackets

Wizards expects about 7 turns of setup before losing in Bracket 3 and about 5 in Bracket 4. A goldfish has no opponents interacting, so real games run longer; treat this as a rough guide.

- Median goldfish win: turn >12.

## Stress modes

- **Commander removed:** the commander is removed at the end of the turn it first resolves.
- **Board wipe:** all creatures, tokens and auras on creatures die after turn 5.

| Mode | Commander cast (median) | Aang transformed (median) | Appa combo (median) | Searing Touch combo (median) | Ally engine (median) | Win (median, reached) |
| --- | --- | --- | --- | --- | --- | --- |
| normal | 5 | >12 | >12 | >12 | 12 | >12, 47% |
| commander removed | 5 | >12 | >12 | >12 | >12 | >12, 28% |
| wipe | 5 | >12 | >12 | >12 | >12 | >12, 7% |

## Dead cards at turn 6

Cards still in hand at the end of turn 6 that the available mana could not cast. Interaction held for targets does not count.

| Card | Games |
| --- | --- |
| Appa, Steadfast Guardian | 5% |
| Katara, Water Tribe's Hope | 4% |
| Iroh, Grand Lotus | 4% |
| Fire Lord Zuko | 3% |
| The Legend of Roku // Avatar Roku | 3% |
| Crashing Wave | 3% |
| Spirit Water Revival | 3% |
| Aang, at the Crossroads // Aang, Destined Savior | 2% |
| Toph, the First Metalbender | 2% |
| Sokka, Tenacious Tactician | 2% |
| Katara, the Fearless | 2% |
| Sun Warriors | 1% |

## How cards are modeled

- **Held** (interaction, cast only in one-per-turn mode; other X spells never): An Offer You Can't Refuse, Avatar's Wrath, Counterspell, Day of Black Sun, Enter the Avatar State, Generous Gift, Heroic Intervention, It'll Quench Ya!, Origin of Metalbending, Return to Nature, Swords to Plowshares.
- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, cost reducers, X drain spells.
- **From the plan file:** goals; triggers on casting, entering, landfall, attacking, combat damage, tokens, life gain, bending and end step; Food, Clue and Treasure tokens; token and life gain replacements; anthems; activations paid with leftover mana; graveyard casting; effect overrides. The plan's `_comment` lists what it leaves out.
- **Not modeled:** scry and surveil (they draw nothing), untap effects, opponents' turns, and anything the plan doesn't describe.

**Plan goals:**

- Aang transformed (flag): Avatar Aang flipped: all four bending types in one turn, or Moonmist.
- Appa combo (combo): Appa and another airbender airbend each other for free while Aang's back face reduces costs: unbounded Ally tokens, enters and casts.
- Searing Touch combo (combo): With Aang flipped, Searing Touch with buyback costs nothing: unbounded damage at instant speed.
- Ally engine (engine): Two of the Ally payoffs on the battlefield.
- Damage (damage)
