# Solitaire Test Results — Iroh, Grand Lotus EDH Deck — Budget Storm V4

> **Note:** the Solitaire Test method doc linked below was removed from the working tree. It exists in the repo history (commit `31b3077`).

Deck list: [iroh-grand-lotus-deck-budget-storm-v4.md](iroh-grand-lotus-deck-budget-storm-v4.md)

Method: [Commander Solitaire Test](../../solidaite-test/Commander_Solitaire_Test_Analysis.md). The commander started in the command zone and was not in the shuffled 99. A Sol Ring appears in a hand only when the shuffle dealt it.

## Setup

- Commander: **Iroh, Grand Lotus** {3}{G}{U}{R} (CMC 6). Tax adds {2} per earlier cast from the command zone.
- Library: 99 cards. Seed: `20261001`. Velocity, removal, and wipe runs reuse that seed. Closing runs use `20261051`.
- Opening sample: 10 sevens. Game runs: 5.
- On the play: turn 1 does not draw.
- Battlebond lands enter untapped (two or more opponents). Shock lands enter untapped (pay 2 life).
- Exotic Orchard adds one commander color in this sim and is still opponent-dependent at a real table.
- Mana Geyser, Windfall, and targeted interaction are not cast into an empty table. Mana held for an instant in hand is not unused mana.
- Scry and surveil cantrips draw the top card. That understates Ponder, Preordain, and Brainstorm.
- Identity turn for this list: the first turn that casts a Lesson or casts two or more spells.
- Destroy follows CR 701.8a. The commander moves to the command zone under CR 903.9a, and the next cast pays CR 903.8.

Mana-cost notes:
- The deck table lists Iroh, Grand Lotus at CMC 5. Scryfall mana cost is {3}{G}{U}{R} (CMC 6). This run casts the Scryfall cost.
- Stormcatch Mentor: table CMC 3, Scryfall CMC 2 ({U}{R}).

## Summary

| Test | Result |
| --- | --- |
| 1. Opening hand | 8 of 10 sevens kept |
| 2. First five turns | 5 of 5 reached a Lesson or a two-spell turn by turn 4 |
| 3. Commander removal | 3 of 4 kept casting after the commander left; not cast in 1 |
| 4. Board wipe | 5 of 5 cast a spell on the recovery turn |
| 5. Closing | 0 of 5 boards could name a lethal line |
| 6. Interaction | 4 of 5 turn-5 states held a counter, a removal spell, or protection |

## Test 1: The Opening Hand

Each row is a shuffled seven. The keep rule is the one in the solitaire write-up: usable colors, a path to early land drops, and one action that does not wait on the commander. The next card was not looked at.

**Hand 1.** Keep: two lands with cheap selection and a path to the next land; colors GRU

Secrets of the Dead (cmc 3), Gitaxian Probe (cmc 1), Sol Ring (cmc 1), Coruscation Mage (cmc 2), Blasphemous Act (cmc 9), Breeding Pool (land), Stomping Ground (land)

Sol Ring was in the seven that were dealt.

**Hand 2.** Keep: 3 lands and an early play (Talisman of Curiosity); colors GRU

Talisman of Curiosity (cmc 2), Rejuvenating Springs (land), Hinterland Harbor (land), Karplusan Forest (land), Dualcaster Mage (cmc 3), It'll Quench Ya! (cmc 2), Opt (cmc 1)

**Hand 3.** Keep: Sol Ring was in the seven, with a land that casts it; colors GRU

Origin of Metalbending (cmc 2), Rejuvenating Springs (land), Windfall (cmc 3), Shivan Reef (land), Iroh's Demonstration (cmc 2), Sol Ring (cmc 1), Seething Song (cmc 3)

Sol Ring was in the seven that were dealt.

**Hand 4.** Keep: 3 lands and an early play (Nature's Claim); colors GRU

Nature's Claim (cmc 1), Lightning Greaves (cmc 2), Yavimaya Coast (land), Steam Vents (land), Cephalid Coliseum (land), Counterspell (cmc 2), Origin of Metalbending (cmc 2)

**Hand 5.** Keep: 3 lands and an early play (Coruscation Mage); colors RU

Coruscation Mage (cmc 2), Guttersnipe (cmc 3), Island (land), Abandon Attachments (cmc 2), Island (land), Shivan Reef (land), Iroh's Demonstration (cmc 2)

**Hand 6.** Keep: Sol Ring was in the seven, with a land that casts it; colors R

Shared Roots (cmc 2), Storm-Kiln Artist (cmc 4), Manamorphose (cmc 2), Mountain (land), Sol Ring (cmc 1), Past in Flames (cmc 4), Grapeshot (cmc 2)

Sol Ring was in the seven that were dealt.

**Hand 7.** Mulligan: fewer than two lands and no Sol Ring

Pyretic Ritual (cmc 2), Gamble (cmc 1), Shivan Reef (land), Boomerang Basics (cmc 1), Mana Geyser (cmc 5), Talisman of Curiosity (cmc 2), Goblin Electromancer (cmc 2)

**Hand 8.** Mulligan: fewer than two lands and no Sol Ring

Izzet Signet (cmc 2), Windfall (cmc 3), Sleight of Hand (cmc 1), Mizzix's Mastery (cmc 4), Island (land), Talisman of Curiosity (cmc 2), Farseek (cmc 2)

**Hand 9.** Keep: two lands with cheap selection and a path to the next land; colors U

Island (land), Ponder (cmc 1), Aetherflux Reservoir (cmc 4), Island (land), Mystical Tutor (cmc 1), Opt (cmc 1), Brain Freeze (cmc 2)

**Hand 10.** Keep: two lands with cheap selection and a path to the next land; colors GRU

Blasphemous Act (cmc 9), Nature's Claim (cmc 1), Solstice Revelations (cmc 3), Exotic Orchard (land), Desperate Ritual (cmc 2), Cascade Bluffs (land), Seething Song (cmc 3)

2 sevens failed the keep. Those are mulligans, not hopeful keeps.

## Test 2: The First Five Turns

Five shuffles, played through turn 5 with no opponent. One slow run is a story. Four slow runs are a list problem.

### Run 1

Opening (7 cards): Flooded Grove (land), Gran-Gran (cmc 1), Island (land), Nature's Claim (cmc 1), Preordain (cmc 1), Talisman of Curiosity (cmc 2), Shared Roots (cmc 2)

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Island. Spells: Gran-Gran. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Talisman of Curiosity · Preordain. Unused mana: 0. Hand: 4. Lessons in graveyard: 0.
- Turn 3: Cephalid Coliseum. Spells: Shared Roots; finds Mountain tapped. Unused mana: 2. Hand: 3. Lessons in graveyard: 1.
- Turn 4: Flooded Grove. Spells: Consider · Energybending. Unused mana: 2. Hand: 3. Lessons in graveyard: 2.
- Turn 5: Rejuvenating Springs. Spells: Iroh, Grand Lotus · Shared Roots (flashback); finds Breeding Pool tapped. Unused mana: 0. Hand: 3. Lessons in graveyard: 1.

Identity turn: turn 2. Commander cast: turn 5.

### Run 2

Opening (7 cards): Coruscation Mage (cmc 2), Steam Vents (land), Command Tower (land), Octopus Form (cmc 1), Island (land), Island (land), Stormcatch Mentor (cmc 2)

Keep: 4 lands and an early play (Coruscation Mage); colors GRU

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Coruscation Mage. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 3: Island. Spells: (none). Unused mana: held for an instant. Hand: 5. Lessons in graveyard: 0.
- Turn 4: Steam Vents. Spells: Sol Ring · Stormcatch Mentor. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Iroh, Grand Lotus. Unused mana: 1. Hand: 3. Lessons in graveyard: 0.

Identity turn: turn 4. Commander cast: turn 5.

### Run 3

Opening (7 cards): Alchemist's Refuge (land), Secrets of the Dead (cmc 3), Abandon Attachments (cmc 2), Guttersnipe (cmc 3), Command Tower (land), Mountain (land), Forest (land)

Keep: 4 lands and an early play (Abandon Attachments); colors GRU

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Forest. Spells: Abandon Attachments. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Island. Spells: Secrets of the Dead. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: Mountain. Spells: Guttersnipe. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Breeding Pool. Spells: Gamble; tutors Brainstorm, discards Mystical Tutor · Brainstorm. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 1.

Identity turn: turn 2. Commander cast: not cast.

### Run 4

Opening (7 cards): Desperate Ritual (cmc 2), Archmage Emeritus (cmc 4), Veyran, Voice of Duality (cmc 3), Gamble (cmc 1), Island (land), Forest (land), Mystical Tutor (cmc 1)

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Spire Garden. Spells: Veyran, Voice of Duality. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: missed land drop. Spells: Chakra Meditation; returns Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Energybending · Gamble; tutors Brainstorm, discards Brainstorm. Unused mana: 1. Hand: 5. Lessons in graveyard: 1.

Identity turn: turn 2. Commander cast: not cast.

### Run 5

Opening (7 cards): Forest (land), Octopus Form (cmc 1), Frantic Search (cmc 3), Island (land), Consider (cmc 1), Brainstorm (cmc 1), Opt (cmc 1)

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Brainstorm. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 3: Cascade Bluffs. Spells: Consider. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 4: Forest. Spells: Opt · Frantic Search · Mystical Tutor; tops Grapeshot. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Stomping Ground. Spells: Nature's Lore; finds Breeding Pool untapped · Aetherflux Reservoir. Unused mana: 0. Hand: 2. Lessons in graveyard: 1.

Identity turn: turn 4. Commander cast: not cast.

## Test 3: Commander Removal

Same seeds as Test 2, played through turn 6 so the turn after a turn-5 cast is visible. The first time the commander is cast, it returns to the command zone before the next turn and the commander tax applies to the recast. A later recast is allowed to stay.

### Run 1

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Island. Spells: Gran-Gran. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Talisman of Curiosity · Preordain. Unused mana: 0. Hand: 4. Lessons in graveyard: 0.
- Turn 3: Cephalid Coliseum. Spells: Shared Roots; finds Mountain tapped. Unused mana: 2. Hand: 3. Lessons in graveyard: 1.
- Turn 4: Flooded Grove. Spells: Consider · Energybending. Unused mana: 2. Hand: 3. Lessons in graveyard: 2.
- Turn 5: Rejuvenating Springs. Spells: Iroh, Grand Lotus (removed, tax now +2). Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 2.
- Turn 6: missed land drop. Spells: (none). Unused mana: held for an instant. Hand: 4. Lessons in graveyard: 2.
- Turn 5: commander cast and returned to the command zone before the next turn.

### Run 2

Keep: 4 lands and an early play (Coruscation Mage); colors GRU

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Coruscation Mage. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 3: Island. Spells: (none). Unused mana: held for an instant. Hand: 5. Lessons in graveyard: 0.
- Turn 4: Steam Vents. Spells: Sol Ring · Stormcatch Mentor. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Iroh, Grand Lotus (removed, tax now +2). Unused mana: 1. Hand: 3. Lessons in graveyard: 0.
- Turn 6: missed land drop. Spells: Goblin Electromancer. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 0.
- Turn 5: commander cast and returned to the command zone before the next turn.

### Run 3

Keep: 4 lands and an early play (Abandon Attachments); colors GRU

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Forest. Spells: Abandon Attachments. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Island. Spells: Secrets of the Dead. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: Mountain. Spells: Guttersnipe. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Breeding Pool. Spells: Gamble; tutors Brainstorm, discards Mystical Tutor · Brainstorm. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 1.
- Turn 6: Mountain. Spells: Iroh, Grand Lotus (removed, tax now +2). Unused mana: 0. Hand: 3. Lessons in graveyard: 1.
- Turn 7: missed land drop. Spells: Archmage Emeritus. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 1.
- Turn 6: commander cast and returned to the command zone before the next turn.

### Run 4

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Spire Garden. Spells: Veyran, Voice of Duality. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: missed land drop. Spells: Chakra Meditation; returns Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Energybending · Gamble; tutors Brainstorm, discards Brainstorm. Unused mana: 1. Hand: 5. Lessons in graveyard: 1.
- Turn 6: Island. Spells: Mystical Tutor; tops Brain Freeze. Unused mana: held for an instant. Hand: 4. Lessons in graveyard: 1.

### Run 5

Keep: two lands with cheap selection and a path to the next land; colors GU

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Brainstorm. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 3: Cascade Bluffs. Spells: Consider. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 4: Forest. Spells: Opt · Frantic Search · Mystical Tutor; tops Grapeshot. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Stomping Ground. Spells: Nature's Lore; finds Breeding Pool untapped · Aetherflux Reservoir. Unused mana: 0. Hand: 2. Lessons in graveyard: 1.
- Turn 6: missed land drop. Spells: Iroh, Grand Lotus (removed, tax now +2). Unused mana: 0. Hand: 3. Lessons in graveyard: 1.
- Turn 7: missed land drop. Spells: Sleight of Hand. Unused mana: held for an instant. Hand: 4. Lessons in graveyard: 1.
- Turn 6: commander cast and returned to the command zone before the next turn.

## Test 4: Board Wipe Recovery

Same seeds as Test 2. At the end of turn 5 every creature is destroyed (CR 701.8a). The commander may move from the graveyard to the command zone (CR 903.9a). Turn 6 is the recovery turn, played from the permanents the wipe actually left. This is a destroy test. An exile wipe would not fill the graveyard.

### Run 1

- Turn 1: Island. Spells: Gran-Gran. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Talisman of Curiosity · Preordain. Unused mana: 0. Hand: 4. Lessons in graveyard: 0.
- Turn 3: Cephalid Coliseum. Spells: Shared Roots; finds Mountain tapped. Unused mana: 2. Hand: 3. Lessons in graveyard: 1.
- Turn 4: Flooded Grove. Spells: Consider · Energybending. Unused mana: 2. Hand: 3. Lessons in graveyard: 2.
- Turn 5: Rejuvenating Springs. Spells: Iroh, Grand Lotus · Shared Roots (flashback); finds Breeding Pool tapped. Unused mana: 0. Hand: 3. Lessons in graveyard: 1.
- Wipe: commander destroyed and moved to the command zone. Next command-zone cast costs +2 (CR 903.8).
- Wipe destroyed: Gran-Gran, Iroh, Grand Lotus.
- Turn 6: missed land drop. Spells: Iroh, Grand Lotus. Unused mana: 0. Hand: 4. Lessons in graveyard: 1.
- Recovery turn cast a spell from the post-wipe state.

### Run 2

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Coruscation Mage. Unused mana: 0. Hand: 5. Lessons in graveyard: 0.
- Turn 3: Island. Spells: (none). Unused mana: held for an instant. Hand: 5. Lessons in graveyard: 0.
- Turn 4: Steam Vents. Spells: Sol Ring · Stormcatch Mentor. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Iroh, Grand Lotus. Unused mana: 1. Hand: 3. Lessons in graveyard: 0.
- Wipe: commander destroyed and moved to the command zone. Next command-zone cast costs +2 (CR 903.8).
- Wipe destroyed: Coruscation Mage, Stormcatch Mentor, Iroh, Grand Lotus.
- Turn 6: missed land drop. Spells: Goblin Electromancer. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 0.
- Recovery turn cast a spell from the post-wipe state.

### Run 3

- Turn 1: Command Tower. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Forest. Spells: Abandon Attachments. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Island. Spells: Secrets of the Dead. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: Mountain. Spells: Guttersnipe. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Breeding Pool. Spells: Gamble; tutors Brainstorm, discards Mystical Tutor · Brainstorm. Unused mana: held for an instant. Hand: 3. Lessons in graveyard: 1.
- Wipe destroyed: Guttersnipe.
- Turn 6: Mountain. Spells: Iroh, Grand Lotus. Unused mana: 0. Hand: 3. Lessons in graveyard: 1.
- Recovery turn cast a spell from the post-wipe state.

### Run 4

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 1.
- Turn 3: Spire Garden. Spells: Veyran, Voice of Duality. Unused mana: 0. Hand: 5. Lessons in graveyard: 1.
- Turn 4: missed land drop. Spells: Chakra Meditation; returns Energybending. Unused mana: 0. Hand: 6. Lessons in graveyard: 0.
- Turn 5: Mountain. Spells: Energybending · Gamble; tutors Brainstorm, discards Brainstorm. Unused mana: 1. Hand: 5. Lessons in graveyard: 1.
- Wipe destroyed: Veyran, Voice of Duality.
- Turn 6: Island. Spells: Mystical Tutor; tops Brain Freeze. Unused mana: held for an instant. Hand: 4. Lessons in graveyard: 1.
- Recovery turn cast a spell from the post-wipe state.

### Run 5

- Turn 1: Forest. Spells: (none). Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 2: Island. Spells: Brainstorm. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 3: Cascade Bluffs. Spells: Consider. Unused mana: 1. Hand: 6. Lessons in graveyard: 0.
- Turn 4: Forest. Spells: Opt · Frantic Search · Mystical Tutor; tops Grapeshot. Unused mana: 1. Hand: 4. Lessons in graveyard: 1.
- Turn 5: Stomping Ground. Spells: Nature's Lore; finds Breeding Pool untapped · Aetherflux Reservoir. Unused mana: 0. Hand: 2. Lessons in graveyard: 1.
- Turn 6: missed land drop. Spells: Iroh, Grand Lotus. Unused mana: 0. Hand: 3. Lessons in graveyard: 1.
- Recovery turn cast a spell from the post-wipe state.

## Test 5: Closing the Game

Five further shuffles, played through turn 7 with no removal and no wipe. The board is the one the list actually drew, not a hand assembled by searching for the combo.

### Run 1

Keep: 2 lands and an early play (Iroh's Demonstration); colors GR

Commander cast: not cast. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board does not yet win:

- No finisher was drawn. The plan is waiting on a card still in the library.

### Run 2

Keep: two lands with cheap selection and a path to the next land; colors GRU

Commander cast: not cast. Busiest turn: 2 spells. Ping damage to one opponent: 0.

This board does not yet win:

- Brain Freeze is in hand. The busiest turn cast 2 spells, which is not a storm kill.
- Recursion on the board or in hand: Underworld Breach.

### Run 3

Keep: two lands with cheap selection and a path to the next land; colors GRU

Commander cast: turn 4. Busiest turn: 6 spells. Ping damage to one opponent: 0.

This board does not yet win:

- Brain Freeze is in hand. The busiest turn cast 6 spells, which is not a storm kill.

### Run 4

Keep: 3 lands and an early play (Opt); colors GU

Commander cast: turn 7. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board does not yet win:

- Combo is incomplete on this board. Present: Dualcaster Mage.

### Run 5

Keep: 3 lands and an early play (Faithless Looting); colors R

Commander cast: turn 5. Busiest turn: 3 spells. Ping damage to one opponent: 0.

This board does not yet win:

- No finisher was drawn. The plan is waiting on a card still in the library.

## Test 6: Interaction

Scored from the Test 2 boards at the end of turn 5. A card still in the library does not count. This is the boundary of goldfishing: the empty table cannot show how three opponents will sequence their answers.

| Run | Stop a wipe or a combo | Remove a threat | Protect the engine |
| --- | --- | --- | --- |
| 1 | — | Combustion Technique, Nature's Claim | — |
| 2 | — | Iroh's Demonstration | Octopus Form |
| 3 | — | Nature's Claim | — |
| 4 | Swan Song | — | — |
| 5 | — | — | — |

## Red Flags

- Closing: none of the turn-7 boards had Dualcaster and Twinflame together, a lethal ping total, or a Reservoir activation.

## Findings

Change at most three cards, then rerun this same seed so the next report is a comparison. The comparison is not a win-rate forecast.

1. The goldfish built resources and did not convert them. Dualcaster Mage plus Twinflame is one win method, and it was not assembled by turn 7 in these runs. Pinger damage and storm count stayed short of a kill. That is the conversion problem: another setup card does not give the board a sentence of the form "this board wins by doing X." Do not cut Mana Geyser or Windfall for failing this goldfish; both need opponents the sim does not have.

Cards the sim refuses to treat as failures: Mana Geyser (no opposing tapped lands), Windfall (no opposing hands), and Exotic Orchard (no opposing lands). They can still be wrong in a pod. This goldfish does not show that.
