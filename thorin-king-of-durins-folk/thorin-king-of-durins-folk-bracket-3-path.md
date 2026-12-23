# Thorin, King of Durin's Folk: upgrade path to a real Bracket 3

What it takes to move [Thorin v1](thorin-king-of-durins-folk-v1/thorin-king-of-durins-folk-v1.md) from a deck that is *allowed* in Bracket 3 to one that *plays* like Bracket 3. Written 2026-12-22. Prices are Scryfall's cached TCGplayer market prices from the same day.

## Bottom line

- **The rules already allow Bracket 3.** v1 has no Game Changers, no two-card combos, no extra turns and no mass land denial. The scorecard prints "Bracket 1" only because that is the lowest bracket the list fits, and Brackets 1 to 3 differ only by Game Changers and intent.
- **What it lacks is speed and staying power.** Bracket 3 (Clash) assumes about 7 turns of setup. v1's goldfish wins around turn 10 to 12 and almost never recovers from a turn-5 board wipe.
- **The path has three stages.** Stage 1 costs $15 for 6 cards. Stage 2 costs $130 for 7 more. Together they take the average win from turn 10.23 to 9.47, and wins by turn 12 from 87% to 95%. Stage 3 adds three Game Changers for $150. The goldfish can't measure what they do, so it is optional: buy it for real games, not for speed.
- **No stage adds a combo.** Commander Spellbook finds none at any stage, so the deck stays clear of Bracket 4.

## Bracket 3 checklist

| Check | Bracket 3 limit | v1 | After stage 2 | After stage 3 |
| --- | --- | --- | --- | --- |
| Game Changers | up to 3, no fast mana | 0 | 0 | 3 (Smothering Tithe, Teferi's Protection, Jeska's Will) |
| Two-card combos | none | 0 | 0 | 0 |
| Extra-turn cards | at most 1 | 0 | 0 | 0 |
| Mass land denial | none | 0 | 0 | 0 |
| Setup turns (goldfish win, median) | about 7 | 10 | 9 | 9 |

The goldfish has no opponents, so real games run longer than it says. Compare it with the other decks' goldfish, not with the bracket's turn count. After stage 2, Thorin's goldfish is about as fast as Choco v3's (median turn 10, run on the repo's model).

## How the numbers were measured

The repo's goldfish spends every Treasure the turn it is made and throws away what's left at end of turn. It counts Thorin's pump as a flat +1. That misses this deck's main idea, which is to **hold Treasure so every other Dwarf hits harder**. It also hides the value of Treasure-making cards: on the repo's model, The Reaver Cleaver and Thorin, Company's Leader look useless.

So every stage was run twice on seed 20261216 (2,000 games, plus 500 per stress mode):

- **Repo model:** `goldfish.py` as it is, with plan entries added for the new cards.
- **Treasure-holding model (headline numbers):** unspent Treasure carries over to the next turn, on the assumption that lands are tapped before Treasure. At combat, Thorin gives the other attackers +1/+0 for each artifact token held (Treasure, Food and Clues). This replaces the flat +1.

A third, scratch-only measure, **wipe answered**, cancels the turn-5 wipe when a team-protection card is in hand and payable. Free ones, like Flawless Maneuver with Thorin out, always count.

Both models still leave out equipment bonuses and equip costs, double strike, haste, Storied, Bifur's trigger doubling and evasion. The test script is `/private/tmp/claude-502/s/553745224948/scratchpad/thorin_b3_path.py` (a scratch copy, not in the repo). Rerun it from the repo root with `python3 -I <script> hold` or `repo`.

## Results by stage

Stages are cumulative. "Change" is the paired change in average win turn against v1 on the same shuffles; negative is faster. Every change is well outside two standard errors.

**Treasure-holding model**

| | v1 | Stage 1 | Stage 2 | Stage 3 |
| --- | --- | --- | --- | --- |
| Cost (cumulative) | $0 | $14.65 | $144.22 | $294.41 |
| Average win turn | 10.23 | 9.94 | 9.47 | 9.51 |
| Change vs v1 | — | −0.30 | −0.77 | −0.72 |
| Win (median turn, by turn 12) | 10, 87% | 10, 91% | 9, 95% | 9, 94% |
| One opponent dead (median) | 8 | 7 | 7 | 7 |
| Mana on turn 6 (average) | 6.9 | 6.9 | 7.0 | 6.9 |
| Win by turn 12, commander removed | 78% | 85% | 90% | 90% |
| Win by turn 12, board wipe turn 5 | 41% | 51% | 66% | 68% |
| Same, wipe answered when possible | 42% | 54% | 71% | 72% |
| Rules bracket | 1 (fits 3) | 1 (fits 3) | 1 (fits 3) | 3 |

**Repo model** (for comparison with the other decks' reports)

| | v1 | Stage 1 | Stage 2 | Stage 3 |
| --- | --- | --- | --- | --- |
| Average win turn | 11.52 | 11.30 | 10.99 | 11.11 |
| Win (median turn, by turn 12) | 12, 67% | 11, 73% | 11, 79% | 11, 75% |
| Win by turn 12, commander removed | 46% | 55% | 64% | 60% |
| Win by turn 12, board wipe turn 5 | 6% | 12% | 24% | 25% |

## Stage 1: cheap fixes ($14.65, 6 cards)

These replace the weakest cards in v1, the ones with low EDHREC inclusion or no effect. Each swap tested faster on the Treasure-holding model.

| Out | In | Price | EDHREC inclusion | Change alone | Why |
| --- | --- | --- | --- | --- | --- |
| Dwarven Provisioner | Hammers of Moradin | $0.52 | 34% | −0.05 | Dwarf; myriad attacks every opponent and taps blockers |
| Colossus Hammer | Goldvein Pick | $0.27 | 25% | −0.09 | Equip {1}, Treasure on hit; the Hammer's equip {8} rarely happens |
| Iron Hills Stalwart | Gimli of the Glittering Caves | $6.36 | 73% | −0.08 | Top missing card on EDHREC; double strike, Treasure on hit |
| Ori, Keeper of Songs | Depala, Pilot Exemplar | $0.32 | 25% | −0.05 | Other Dwarves +1/+1 instead of a vanilla 3-drop |
| The Black Arrow | Boros Charm | about $0.50 | 48% | −0.02 | Indestructible for the board against a wipe, or double strike, or 4 to the face |
| Plains | Minas Tirith | $6.68 | 52% | −0.03 | Draws a card after attacking with two creatures |

Gimli of the Glittering Caves is sleeved in Riders of Rohan, which stays intact, so buy a copy.

**Tested and dropped:** Bearded Axe for Key to the Side-Door (+0.01), Dwarven Recruiter for Bombur (+0.04) and Treasure Vault for a Mountain (+0.02) were each slower. EDHREC likes the first two, but the goldfish can't value an equipment bonus or stacking the library, so they stay out under the repo's keep rule.

## Stage 2: core upgrades ($129.57, 7 cards)

The expensive cards EDHREC's Thorin decks run, which v1 left out on cost.

| Out | In | Price | EDHREC inclusion | Change alone | Why |
| --- | --- | --- | --- | --- | --- |
| Thrór's Map | Academy Manufactor | $8.62 | 50% | −0.25 | Each Treasure becomes Treasure, Food and Clue: three artifact tokens for Thorin's pump, plus Clue draws |
| Sting, Bilbo's Sword | The Reaver Cleaver | $21.14 | 67% | −0.14 | Trample, and a Treasure for each point of combat damage |
| Nori, Teller of Tales | Dáin of the Ancient Halls | $38.03 | 62% | −0.05 | Haste; each attack deals damage equal to your Dwarf count to every opponent |
| Dwarven Mauler | Thorin, Company's Leader | $18.74 | 56% | −0.05 | Two Treasures for each Dwarf that connects |
| Dwarven Shortsword | Goldspan Dragon | $12.38 | 46% | −0.04 | Flying, haste; Treasure on attack, and each Treasure taps for two |
| The Eagles Are Coming! | Flawless Maneuver | $7.84 | 27% | −0.03 | Free with Thorin out: the whole team survives a wipe |
| Vow to Erebor | Mithril Coat | $22.82 | 48% | +0.03 | Indestructible Thorin, flashed in at instant speed (see below) |

**Mithril Coat tests slightly slower**, because the goldfish never removes Thorin with a destroy effect. It is the one protection piece aimed at the weakest spot in the build plan: Thorin is a five-mana commander with no protection of its own. Keep it if real games show Thorin dying to destroy effects. Otherwise put the $23 toward the Game Changers.

**Considered, not tested:** Gleaming Splendor ($34.12, 59%). It needs opponents to draw two cards a turn, which the goldfish can't produce. Its Treasure is free once the table runs card draw, so it is worth a look after Smothering Tithe.

## Stage 3, optional: three Game Changers ($150.19)

Bracket 3 allows up to three Game Changers, but none of the fast-mana ones. These three fit the deck best. The goldfish doesn't reward them, because their value is interaction and resilience in real games.

| Out | In | Price | EDHREC inclusion | Change alone | Why |
| --- | --- | --- | --- | --- | --- |
| Talisman of Conviction | Smothering Tithe | $59.75 | 53% | 0.00 | The most-played Game Changer on Thorin's page; a Treasure each time an opponent draws, doubled by Xorn and multiplied by Academy Manufactor |
| Unbreakable Formation | Teferi's Protection | $49.89 | 21% | +0.03 | The best answer to a wipe or a lethal swing back; Treasure and Equipment phase out too |
| Seize the Spoils | Jeska's Will | $40.55 | 14% | +0.01 | Burst mana plus three cards; turns a held-Treasure turn into a lethal one |

The goldfish has Smothering Tithe making 2 Treasure a round. Opponents who pay {2} make it weaker; opponents who don't make it stronger.

**Alternatives:**

- **The One Ring** ($120.34, 30%): card draw plus a turn of protection.
- **Enlightened Tutor**: owned, but sleeved in Y'shtola.
- **Drannith Magistrate** ($12.76): hate for decks that cast from the command zone.
- **Farewell**: owned, but only in the Counter Blitz precon.

Skip every fast-mana Game Changer (Ancient Tomb, Mox Amber and the rest); any one of them makes the deck Bracket 4.

## Staying in Bracket 3

Bracket 3 allows no two-card combos. The scorecard lists cards that would complete one with what's already in the deck. Don't add any of them:

- **Blasphemous Act** + Fall of Cair Andros (two copies in the binders), Repercussion, or Toralf, God of Fury.
- **Magda, Brazen Outlaw** + Aggravated Assault.
- **Lightning Greaves** + Crackdown Construct.
- **Reprieve** or **Bilbo's Gambit** + Approach of the Second Sun.
- **Vandalblast** + Mycosynth Lattice.

## Buy list

Stages 1 and 2 together, $144.22 (Boros Charm counted at about $0.50, since Scryfall's cache has no price for its printing). TCGplayer Mass Entry:

```
1 Hammers of Moradin
1 Goldvein Pick
1 Gimli of the Glittering Caves
1 Depala, Pilot Exemplar
1 Boros Charm
1 Minas Tirith
1 Academy Manufactor
1 Flawless Maneuver
1 Mithril Coat
1 Thorin, Company's Leader
1 The Reaver Cleaver
1 Dáin of the Ancient Halls
1 Goldspan Dragon
```

Stage 3, $150.19:

```
1 Smothering Tithe
1 Teferi's Protection
1 Jeska's Will
```

## Next steps

1. Sleeve v1 as drafted and play a few games first. The goldfish can't see the deck's interaction, so real games will show whether the gap is speed or staying power.
2. Stage 1 is built as [v2](thorin-king-of-durins-folk-v2/thorin-king-of-durins-folk-v2.md) and stage 2 as [v3](thorin-king-of-durins-folk-v3/thorin-king-of-durins-folk-v3.md), each with its plan file, scorecard and goldfish. Sleeve v2 first if you buy stage 1 alone.
3. Consider building the Treasure-holding model into `goldfish.py` (Treasure carries over between turns; Thorin's pump counts artifact tokens held). Without it, `propose_swaps.py` will keep undervaluing every Treasure card in this deck, and the upkeep Treasure from Smaug and The Misty Mountains Cold is lost before it can be spent.
