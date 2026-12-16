# Solitaire Test Results — Y'shtola, Night's Blessed EDH Deck — v5

> **Note:** the Solitaire Test method doc linked below was removed from the working tree. It exists in the repo history (commit `31b3077`).

Deck list: [yshtola-nights-blessed-v5.md](yshtola-nights-blessed-v5.md)

Method: [Commander Solitaire Test](../../solidaite-test/Commander_Solitaire_Test_Analysis.md). The commander started in the command zone and was not in the shuffled 99. A Sol Ring appears in a hand only when the shuffle dealt it.

## Setup

- Commander: **Y'shtola, Night's Blessed** {1}{W}{U}{B} (CMC 4). Tax adds {2} per earlier cast from the command zone.
- Library: 99 cards. Seed: `20261001`. Velocity, removal, and wipe runs reuse that seed. Closing runs use `20261051`.
- Opening sample: 10 sevens. Game runs: 5.
- On the play: turn 1 does not draw.
- Battlebond lands enter untapped (two or more opponents). Shock lands enter untapped (pay 2 life).
- Exotic Orchard and Fellwar Stone add one commander color in this sim and are still opponent-dependent at a real table.
- Mana Geyser, Windfall, X spells, and targeted interaction are not cast into an empty table. Mana held for an instant in hand is not unused mana.
- Scry and surveil cantrips draw the top card. That understates Ponder, Preordain, and Brainstorm.
- Identity turn for this list: the first turn that casts a noncreature spell of mana value 3 or more. Two cheap cantrips do not count.
- Destroy follows CR 701.8a. The commander moves to the command zone under CR 903.9a, and the next cast pays CR 903.8.

Mana-cost notes:
- Exquisite Blood: table CMC 6, Scryfall CMC 5 ({4}{B}).
- Unwind: table CMC 2, Scryfall CMC 3 ({2}{U}).

## Summary

| Test | Result |
| --- | --- |
| 1. Opening hand | 9 of 10 sevens kept |
| 2. First five turns | 1 of 5 reached a mana-value-3-or-greater noncreature spell by turn 4 |
| 3. Commander removal | 3 of 4 kept casting after the commander left; not cast in 1 |
| 4. Board wipe | 4 of 5 cast a spell on the recovery turn |
| 5. Closing | 2 of 5 boards could name a lethal line |
| 6. Interaction | 4 of 5 turn-5 states held a counter, a removal spell, or protection |

## Test 1: The Opening Hand

Each row is a shuffled seven. The keep rule is the one in the solitaire write-up: usable colors, a path to early land drops, and one action that does not wait on the commander. The next card was not looked at.

**Hand 1.** Mulligan: fewer than two lands and no Sol Ring

Suspended Sentence (cmc 4), Hermes, Overseer of Elpis (cmc 4), Swords to Plowshares (cmc 1), Dig Through Time (cmc 8), Choked Estuary (land), Curiosity (cmc 1), Talisman of Hierarchy (cmc 2)

**Hand 2.** Keep: 3 lands and an early play (Transpose); colors BUW

Transpose (cmc 3), Sunken Hollow (land), Kambal, Consul of Allocation (cmc 3), Path of Ancestry (land), Emet-Selch of the Third Seat (cmc 4), Painful Truths (cmc 3), Shineshadow Snarl (land)

**Hand 3.** Keep: 4 lands and an early play (Void Rend); colors BUW

Skycloud Expanse (land), Sunken Hollow (land), Void Rend (cmc 3), Swamp (land), Krile Baldesion (cmc 2), Swords to Plowshares (cmc 1), Swamp (land)

**Hand 4.** Keep: 3 lands and an early play (Risky Shortcut); colors BUW

Risky Shortcut (cmc 3), Plains (land), Watery Grave (land), Talisman of Dominance (cmc 2), Damn (cmc 2), Dismember (cmc 3), Skycloud Expanse (land)

**Hand 5.** Keep: 2 lands and an early play (Murderous Rider // Swift End); colors BW

Dig Through Time (cmc 8), Isolated Chapel (land), Murderous Rider // Swift End (cmc 3), Alisaie Leveilleur (cmc 3), Lyse Hext (cmc 3), Swamp (land), Krile Baldesion (cmc 2)

**Hand 6.** Keep: 3 lands and an early play (Talisman of Progress); colors BUW

Swamp (land), Talisman of Progress (cmc 2), Plains (land), Propaganda (cmc 3), Swords to Plowshares (cmc 1), Snuff Out (cmc 4), Island (land)

**Hand 7.** Keep: 3 lands and an early play (Transpose); colors BUW

Sublime Epiphany (cmc 6), Helm of the Ghastlord (cmc 4), Swamp (land), Circle of Power (cmc 4), Plains (land), Transpose (cmc 3), Island (land)

**Hand 8.** Keep: 2 lands and an early play (Papalymo Totolymo); colors BW

Papalymo Totolymo (cmc 2), Void Rend (cmc 3), Swamp (land), Plains (land), Negate (cmc 2), Transpose (cmc 3), Exsanguinate (cmc 2)

**Hand 9.** Keep: Sol Ring was in the seven, with a land that casts it; colors BUW

Observed Stasis (cmc 4), Sol Ring (cmc 1), Anguished Unmaking (cmc 3), Mind Stone (cmc 2), Rewind (cmc 4), Shineshadow Snarl (land), Command Tower (land)

Sol Ring was in the seven that were dealt.

**Hand 10.** Keep: 4 lands and an early play (Risky Shortcut); colors BU

Choked Estuary (land), Risky Shortcut (cmc 3), Sygg, River Cutthroat (cmc 2), Evolving Wilds (land), Drowned Catacomb (land), Cyclonic Rift (cmc 2), Swamp (land)

1 sevens failed the keep. Those are mulligans, not hopeful keeps.

## Test 2: The First Five Turns

Five shuffles, played through turn 5 with no opponent. One slow run is a story. Four slow runs are a list problem.

### Run 1

Opening (7 cards): Feed the Swarm (cmc 2), Island (land), Lyse Hext (cmc 3), Risky Shortcut (cmc 3), Stormscape Familiar (cmc 2), Transpose (cmc 3), Swamp (land)

Keep: 2 lands and an early play (Feed the Swarm); colors BU

- Turn 1: Island. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Swamp. Spells: Stormscape Familiar. Unused mana: 0. Hand: 5.
- Turn 3: missed land drop. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Sunken Hollow. Spells: Risky Shortcut. Unused mana: 0. Hand: 5.
- Turn 5: Desolate Mire. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 5.

Identity turn: turn 4. Commander cast: turn 5.

### Run 2

Opening (5 cards): Island (land), Mind Stone (cmc 2), Swamp (land), Demonic Tutor (cmc 2), Darkwater Catacombs (land)

Mulligan to 5. Keep: 3 lands and an early play (Mind Stone); colors BU

- Turn 1: Darkwater Catacombs. Spells: (none). Unused mana: 1. Hand: 4.
- Turn 2: Island. Spells: Mind Stone. Unused mana: 1. Hand: 3.
- Turn 3: Swamp. Spells: Sygg, River Cutthroat · Demonic Tutor; finds Sanguine Bond. Unused mana: 0. Hand: 2.
- Turn 4: missed land drop. Spells: (none). Unused mana: 4. Hand: 3.
- Turn 5: missed land drop. Spells: (none). Unused mana: 4. Hand: 4.

Identity turn: not reached. Commander cast: not cast.

### Run 3

Opening (7 cards): Arcane Sanctum (land), Suspended Sentence (cmc 4), Alisaie Leveilleur (cmc 3), Isolated Chapel (land), Demonic Tutor (cmc 2), Prismatic Ending (cmc 1), Godless Shrine (land)

Keep: 3 lands and an early play (Alisaie Leveilleur); colors BUW

- Turn 1: Godless Shrine. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Isolated Chapel. Spells: Demonic Tutor; finds Path of Ancestry. Unused mana: 0. Hand: 6.
- Turn 3: Arcane Sanctum (tapped). Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Swamp. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Turn 5: Path of Ancestry (tapped). Spells: Curiosity · Risky Shortcut. Unused mana: 0. Hand: 4.

Identity turn: turn 5. Commander cast: turn 4.

### Run 4

Opening (7 cards): Drowned Catacomb (land), Ash Barrens (land), Vito, Thorn of the Dusk Rose (cmc 3), Helm of the Ghastlord (cmc 4), Observed Stasis (cmc 4), Glacial Fortress (land), Rewind (cmc 4)

Keep: 3 lands and an early play (Vito, Thorn of the Dusk Rose); colors BUW

- Turn 1: Drowned Catacomb. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: Enlightened Tutor; tops Exquisite Blood. Unused mana: 1. Hand: 5.
- Turn 3: Ash Barrens. Spells: Vito, Thorn of the Dusk Rose. Unused mana: 0. Hand: 4.
- Turn 4: missed land drop. Spells: (none). Unused mana: 3. Hand: 5.
- Turn 5: missed land drop. Spells: (none). Unused mana: 3. Hand: 6.

Identity turn: not reached. Commander cast: not cast.

### Run 5

Opening (7 cards): Glacial Fortress (land), Scavenger Grounds (land), Hallowed Fountain (land), Ophidian Eye (cmc 3), Desolate Mire (land), Counterspell (cmc 2), Shineshadow Snarl (land)

Keep: 5 lands and an early play (Ophidian Eye); colors BUW

- Turn 1: Desolate Mire. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 3: Hallowed Fountain. Spells: (none). Unused mana: held for an instant. Hand: 6.
- Turn 4: Command Tower. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Turn 5: Scavenger Grounds. Spells: Ophidian Eye. Unused mana: held for an instant. Hand: 5.

Identity turn: turn 5. Commander cast: turn 4.

## Test 3: Commander Removal

Same seeds as Test 2, played through turn 6 so the turn after a turn-5 cast is visible. The first time the commander is cast, it returns to the command zone before the next turn and the commander tax applies to the recast. A later recast is allowed to stay.

### Run 1

Keep: 2 lands and an early play (Feed the Swarm); colors BU

- Turn 1: Island. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Swamp. Spells: Stormscape Familiar. Unused mana: 0. Hand: 5.
- Turn 3: missed land drop. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Sunken Hollow. Spells: Risky Shortcut. Unused mana: 0. Hand: 5.
- Turn 5: Desolate Mire. Spells: Y'shtola, Night's Blessed (removed, tax now +2). Unused mana: 0. Hand: 5.
- Turn 6: missed land drop. Spells: Transpose · Enlightened Tutor; tops Exquisite Blood. Unused mana: 0. Hand: 4.
- Turn 5: commander cast and returned to the command zone before the next turn.

### Run 2

Mulligan to 5. Keep: 3 lands and an early play (Mind Stone); colors BU

- Turn 1: Darkwater Catacombs. Spells: (none). Unused mana: 1. Hand: 4.
- Turn 2: Island. Spells: Mind Stone. Unused mana: 1. Hand: 3.
- Turn 3: Swamp. Spells: Sygg, River Cutthroat · Demonic Tutor; finds Sanguine Bond. Unused mana: 0. Hand: 2.
- Turn 4: missed land drop. Spells: (none). Unused mana: 4. Hand: 3.
- Turn 5: missed land drop. Spells: (none). Unused mana: 4. Hand: 4.
- Turn 6: Evolving Wilds. Spells: (none). Unused mana: 4. Hand: 4.

### Run 3

Keep: 3 lands and an early play (Alisaie Leveilleur); colors BUW

- Turn 1: Godless Shrine. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Isolated Chapel. Spells: Demonic Tutor; finds Path of Ancestry. Unused mana: 0. Hand: 6.
- Turn 3: Arcane Sanctum (tapped). Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Swamp. Spells: Y'shtola, Night's Blessed (removed, tax now +2). Unused mana: 0. Hand: 6.
- Turn 5: Path of Ancestry (tapped). Spells: Risky Shortcut. Unused mana: 1. Hand: 5.
- Turn 6: missed land drop. Spells: Alisaie Leveilleur · Curiosity. Unused mana: 1. Hand: 4.
- Turn 4: commander cast and returned to the command zone before the next turn.

### Run 4

Keep: 3 lands and an early play (Vito, Thorn of the Dusk Rose); colors BUW

- Turn 1: Drowned Catacomb. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: Enlightened Tutor; tops Exquisite Blood. Unused mana: 1. Hand: 5.
- Turn 3: Ash Barrens. Spells: Vito, Thorn of the Dusk Rose. Unused mana: 0. Hand: 4.
- Turn 4: missed land drop. Spells: (none). Unused mana: 3. Hand: 5.
- Turn 5: missed land drop. Spells: (none). Unused mana: 3. Hand: 6.
- Turn 6: Darkwater Catacombs. Spells: Y'shtola, Night's Blessed (removed, tax now +2). Unused mana: 0. Hand: 6.
- Turn 7: Port Town (tapped). Spells: Helm of the Ghastlord. Unused mana: 0. Hand: 5.
- Turn 6: commander cast and returned to the command zone before the next turn.

### Run 5

Keep: 5 lands and an early play (Ophidian Eye); colors BUW

- Turn 1: Desolate Mire. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 3: Hallowed Fountain. Spells: (none). Unused mana: held for an instant. Hand: 6.
- Turn 4: Command Tower. Spells: Y'shtola, Night's Blessed (removed, tax now +2). Unused mana: 0. Hand: 6.
- Turn 5: Scavenger Grounds. Spells: (none). Unused mana: held for an instant. Hand: 6.
- Turn 6: Godless Shrine. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Turn 4: commander cast and returned to the command zone before the next turn.

## Test 4: Board Wipe Recovery

Same seeds as Test 2. At the end of turn 5 every creature is destroyed (CR 701.8a). The commander may move from the graveyard to the command zone (CR 903.9a). Turn 6 is the recovery turn, played from the permanents the wipe actually left. This is a destroy test. An exile wipe would not fill the graveyard.

### Run 1

- Turn 1: Island. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Swamp. Spells: Stormscape Familiar. Unused mana: 0. Hand: 5.
- Turn 3: missed land drop. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Sunken Hollow. Spells: Risky Shortcut. Unused mana: 0. Hand: 5.
- Turn 5: Desolate Mire. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 5.
- Wipe: commander destroyed and moved to the command zone. Next command-zone cast costs +2 (CR 903.8).
- Wipe destroyed: Stormscape Familiar, Y'shtola, Night's Blessed.
- Turn 6: missed land drop. Spells: Transpose · Enlightened Tutor; tops Exquisite Blood. Unused mana: 0. Hand: 4.
- Recovery turn cast a spell from the post-wipe state.

### Run 2

- Turn 1: Darkwater Catacombs. Spells: (none). Unused mana: 1. Hand: 4.
- Turn 2: Island. Spells: Mind Stone. Unused mana: 1. Hand: 3.
- Turn 3: Swamp. Spells: Sygg, River Cutthroat · Demonic Tutor; finds Sanguine Bond. Unused mana: 0. Hand: 2.
- Turn 4: missed land drop. Spells: (none). Unused mana: 4. Hand: 3.
- Turn 5: missed land drop. Spells: (none). Unused mana: 4. Hand: 4.
- Wipe destroyed: Sygg, River Cutthroat.
- Turn 6: Evolving Wilds. Spells: (none). Unused mana: 4. Hand: 4.
- Recovery turn cast nothing. The wipe ended the goldfish.

### Run 3

- Turn 1: Godless Shrine. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Isolated Chapel. Spells: Demonic Tutor; finds Path of Ancestry. Unused mana: 0. Hand: 6.
- Turn 3: Arcane Sanctum (tapped). Spells: (none). Unused mana: 2. Hand: 6.
- Turn 4: Swamp. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Turn 5: Path of Ancestry (tapped). Spells: Curiosity · Risky Shortcut. Unused mana: 0. Hand: 4.
- Wipe: commander destroyed and moved to the command zone. Next command-zone cast costs +2 (CR 903.8).
- Wipe destroyed: Y'shtola, Night's Blessed.
- Turn 6: missed land drop. Spells: Alisaie Leveilleur. Unused mana: held for an instant. Hand: 4.
- Recovery turn cast a spell from the post-wipe state.

### Run 4

- Turn 1: Drowned Catacomb. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: Enlightened Tutor; tops Exquisite Blood. Unused mana: 1. Hand: 5.
- Turn 3: Ash Barrens. Spells: Vito, Thorn of the Dusk Rose. Unused mana: 0. Hand: 4.
- Turn 4: missed land drop. Spells: (none). Unused mana: 3. Hand: 5.
- Turn 5: missed land drop. Spells: (none). Unused mana: 3. Hand: 6.
- Wipe destroyed: Vito, Thorn of the Dusk Rose.
- Turn 6: Darkwater Catacombs. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Recovery turn cast a spell from the post-wipe state.

### Run 5

- Turn 1: Desolate Mire. Spells: (none). Unused mana: 1. Hand: 6.
- Turn 2: Glacial Fortress. Spells: (none). Unused mana: 2. Hand: 6.
- Turn 3: Hallowed Fountain. Spells: (none). Unused mana: held for an instant. Hand: 6.
- Turn 4: Command Tower. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 6.
- Turn 5: Scavenger Grounds. Spells: Ophidian Eye. Unused mana: held for an instant. Hand: 5.
- Wipe: commander destroyed and moved to the command zone. Next command-zone cast costs +2 (CR 903.8).
- Wipe destroyed: Y'shtola, Night's Blessed.
- Turn 6: Godless Shrine. Spells: Y'shtola, Night's Blessed. Unused mana: 0. Hand: 5.
- Recovery turn cast a spell from the post-wipe state.

## Test 5: Closing the Game

Five further shuffles, played through turn 7 with no removal and no wipe. The board is the one the list actually drew, not a hand assembled by searching for the combo.

### Run 1

Keep: 3 lands and an early play (Talisman of Hierarchy); colors BUW

Commander cast: turn 4. Busiest turn: 4 spells. Ping damage to one opponent: 0.

This board wins by doing X:

- Exquisite Blood and Sanguine Bond are both on the battlefield or in hand.

### Run 2

Keep: 2 lands and an early play (Vindicate); colors UW

Commander cast: turn 4. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board does not yet win:

- Combo is incomplete on this board. Present: Vito, Thorn of the Dusk Rose.

### Run 3

Keep: 3 lands and an early play (Krile Baldesion); colors BUW

Commander cast: turn 4. Busiest turn: 1 spells. Ping damage to one opponent: 0.

This board does not yet win:

- No finisher was drawn. The plan is waiting on a card still in the library.

### Run 4

Keep: 4 lands and an early play (Mind Stone); colors BUW

Commander cast: turn 5. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board wins by doing X:

- Exquisite Blood and Sanguine Bond are both on the battlefield or in hand.

### Run 5

Mulligan to 6. Keep: 3 lands and an early play (Thought Vessel); colors BUW

Commander cast: turn 4. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board does not yet win:

- No finisher was drawn. The plan is waiting on a card still in the library.

## Test 6: Interaction

Scored from the Test 2 boards at the end of turn 5. A card still in the library does not count. This is the boundary of goldfishing: the empty table cannot show how three opponents will sequence their answers.

| Run | Stop a wipe or a combo | Remove a threat | Protect the engine |
| --- | --- | --- | --- |
| 1 | — | Damn, Feed the Swarm | — |
| 2 | — | — | — |
| 3 | Negate | Prismatic Ending, Suspended Sentence | Negate |
| 4 | Rewind | — | Rewind |
| 5 | Counterspell, Rewind | Anguished Unmaking | Counterspell, Rewind |

## Red Flags

- First five turns: 4 of 5 runs had not reached the deck's role by turn 4.

## Findings

Change at most three cards, then rerun this same seed so the next report is a comparison. The comparison is not a win-rate forecast.

1. 4 of 5 runs had not cast a noncreature spell of mana value 3 or more by turn 4. The early turns are lands, rocks, and small creatures, and the commander often arrives before the spell that makes her drain. Look at the density of those mana-value-3 spells before adding another engine piece.

Cards the sim refuses to treat as failures: Mana Geyser (no opposing tapped lands), Windfall (no opposing hands), and Exotic Orchard (no opposing lands). They can still be wrong in a pod. This goldfish does not show that.
