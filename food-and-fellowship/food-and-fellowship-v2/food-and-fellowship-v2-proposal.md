# Swap proposal: Food and Fellowship EDH Deck — v2

Generated 2026-12-20 by `scripts/propose_swaps.py` from [food-and-fellowship-v2.md](food-and-fellowship-v2.md) with plan [food-and-fellowship-v2-plan.json](food-and-fellowship-v2-plan.json).
Source: binder cards, and singles up to $10 compared separately. Goldfish: seed 20261216, 2,000 normal games, 500 per stress mode, interaction `hold`. EDHREC: upgraded, optimized pages (5,017 decks).

A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, so those swaps rest on EDHREC alone. This tool never edits deck files.

## Is buying worth it?

The package with buying against the binder-only package, on the same shuffles: win turn -0.01 (standard error 0.01, no change), for $9.42 (1 card). Against the current deck: binder only -0.10 turns (standard error 0.01, faster); with buying -0.11 turns (standard error 0.01, faster).

The binder-only package is the default. Buying is worth it only when its line says faster, or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.

## Binder-only swaps

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Sidequest: Catch a Fish // Cooking Campsite | Prize Pig | The Hobbit Bulk (Avatar white box) | Ramp. Win turn -0.06 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 54%, synergy +0.45. Out: not on EDHREC's page. Bracket unchanged. |
| Read the Bones | Night's Whisper | The Hobbit Bulk (Avatar white box) | Card draw. Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 36%, synergy +0.23. Out: not on EDHREC's page. Bracket unchanged. |
| Witch of the Moors | Samwise the Stouthearted | Bulk (Chocobo) | Recursion. Win turn -0.01 (faster), mana by turn 4 +0.0, dead in hand 4% → 0%. In: EDHREC 14%, synergy +0.13. Out: not on EDHREC's page. Bracket unchanged. |
| Prismatic Ending | Bilbo, Fellow Conspirator | Scenes (Binder) | Moves a slot from Targeted removal (7, EDHREC average 6) to Ramp (15, EDHREC average 20). Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 60%, synergy +0.51. Out: not on EDHREC's page. Bracket unchanged. |
| Swamp | Scoured Barrens | Bulk (Chocobo) | Land: replaces one Swamp. Win turn -0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 30%, synergy +0.18. Out: basic land. Bracket unchanged. |

## Swaps with buying

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Sidequest: Catch a Fish // Cooking Campsite | Prize Pig | The Hobbit Bulk (Avatar white box) | Ramp. Win turn -0.06 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 54%, synergy +0.45. Out: not on EDHREC's page. Bracket unchanged. |
| Read the Bones | Night's Whisper | The Hobbit Bulk (Avatar white box) | Card draw. Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 36%, synergy +0.23. Out: not on EDHREC's page. Bracket unchanged. |
| Witch of the Moors | Samwise the Stouthearted | Bulk (Chocobo) | Recursion. Win turn -0.01 (faster), mana by turn 4 +0.0, dead in hand 4% → 0%. In: EDHREC 14%, synergy +0.13. Out: not on EDHREC's page. Bracket unchanged. |
| Nature's Claim | Lotho, Corrupt Shirriff | buy $9.42 | Moves a slot from Targeted removal (7, EDHREC average 6) to Ramp (15, EDHREC average 20). Win turn -0.01 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 54%, synergy +0.45. Out: not on EDHREC's page. Bracket unchanged. |
| Prismatic Ending | Bilbo, Fellow Conspirator | Scenes (Binder) | Moves a slot from Targeted removal (7, EDHREC average 6) to Ramp (15, EDHREC average 20). Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 60%, synergy +0.51. Out: not on EDHREC's page. Bracket unchanged. |

## Before and after

Each package against the current deck. Average win turn change: binder only -0.10 turns (standard error 0.01, faster); with buying -0.11 turns (standard error 0.01, faster).

| Metric | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Opening 7 is a keep | 79% | 80% | 80% |
| Land drop hit on turn 4 | 75% | 75% | 75% |
| Missing a color, turn 3 | 14% | 12% | 13% |
| Mana available, turn 4 / turn 6 | 4.2 / 5.8 | 4.3 / 5.9 | 4.3 / 6.0 |
| Commander cast (median) | 4 | 4 | 4 |
| Dead cards in hand at turn 6 | 0.27 | 0.21 | 0.22 |
| Exquisite Blood combo online (median, reached) | >12 (8%) | >12 (8%) | >12 (9%) |
| Food engine online (median, reached) | 7 (76%) | 7 (76%) | 7 (76%) |
| Drain engine online (median, reached) | 8 (75%) | 8 (75%) | 8 (74%) |
| Win (median, reached by turn 12) | 11 (72%) | 11 (74%) | 11 (75%) |
| Average win turn (no win counts as 13) | 11.32 | 11.22 | 11.21 |
| Win, commander removed (median, reached) | 12 (64%) | 12 (66%) | 12 (67%) |
| Win, wipe (median, reached) | >12 (11%) | >12 (10%) | >12 (11%) |
| Rules bracket | 4 (0 Game Changers, 1 two-card combos) | 4 (0 Game Changers, 1 two-card combos) | 4 (0 Game Changers, 1 two-card combos) |
| Cost | $0 | $0.00 | $9.42 |

**Roles** (EDHREC average in parentheses):

| Role | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Ramp (20) | 15 | 16 | 17 |
| Card draw (10) | 9 | 9 | 9 |
| Targeted removal (6) | 7 | 6 | 5 |
| Board wipes (4) | 2 | 2 | 2 |
| Recursion (4) | 3 | 3 | 3 |

## Every swap tested

Each swap alone against the current deck, on the same shuffles. Win turn change is the average change in the turn the deck wins (negative is faster).

| Out | In | Source | Win turn change | Result | Chosen |
| --- | --- | --- | --- | --- | --- |
| Sidequest: Catch a Fish // Cooking Campsite | Prize Pig | The Hobbit Bulk (Avatar white box) | -0.06 ± 0.02 | faster | binder only, with buying |
| Sidequest: Catch a Fish // Cooking Campsite | Elanor Gardner | buy $3.14 | -0.05 ± 0.02 | faster |  |
| Sidequest: Catch a Fish // Cooking Campsite | Lotho, Corrupt Shirriff | buy $9.42 | -0.04 ± 0.01 | faster |  |
| Nature's Claim | Prize Pig | The Hobbit Bulk (Avatar white box) | -0.04 ± 0.02 | faster |  |
| Prismatic Ending | Prize Pig | The Hobbit Bulk (Avatar white box) | -0.03 ± 0.02 | faster |  |
| Sidequest: Catch a Fish // Cooking Campsite | Many Partings | buy $0.28 | -0.03 ± 0.02 | faster |  |
| Sidequest: Catch a Fish // Cooking Campsite | Bag End Banquet | Scenes (Binder) | -0.03 ± 0.01 | faster |  |
| Defile | Prize Pig | The Hobbit Bulk (Avatar white box) | -0.03 ± 0.01 | faster |  |
| Sidequest: Catch a Fish // Cooking Campsite | Bilbo, Fellow Conspirator | Scenes (Binder) | -0.02 ± 0.01 | faster |  |
| Read the Bones | Night's Whisper | The Hobbit Bulk (Avatar white box) | -0.02 ± 0.01 | faster | binder only, with buying |
| Witch of the Moors | Samwise the Stouthearted | Bulk (Chocobo) | -0.01 ± 0.01 | faster | binder only, with buying |
| Nature's Claim | Lotho, Corrupt Shirriff | buy $9.42 | -0.01 ± 0.01 | faster | with buying |
| Prismatic Ending | Lotho, Corrupt Shirriff | buy $9.42 | -0.01 ± 0.01 | no change |  |
| Scavenging Ooze | Prize Pig | The Hobbit Bulk (Avatar white box) | -0.01 ± 0.01 | no change |  |
| Prismatic Ending | Bilbo, Fellow Conspirator | Scenes (Binder) | -0.01 ± 0.01 | no change | binder only, with buying |
| Defile | Lotho, Corrupt Shirriff | buy $9.42 | -0.01 ± 0.01 | no change |  |
| Swamp | Scoured Barrens | Bulk (Chocobo) | -0.00 ± 0.01 | no change | binder only |
| Forest | Bountiful Promenade | buy $4.86 | -0.00 ± 0.01 | no change |  |
| Forest | Horizon Canopy | buy $4.79 | -0.00 ± 0.01 | no change |  |
| Defile | The Battle of Bywater | buy $2.15 | +0.00 ± 0.00 | no change |  |
| Nature's Claim | The Battle of Bywater | buy $2.15 | +0.00 ± 0.00 | no change |  |
| Prismatic Ending | The Battle of Bywater | buy $2.15 | +0.00 ± 0.00 | no change |  |
| Defile | Bilbo, Fellow Conspirator | Scenes (Binder) | +0.00 ± 0.01 | no change |  |
| Forest | Llanowar Wastes | buy $0.98 | +0.00 ± 0.01 | no change |  |
| Forest | Undergrowth Stadium | buy $5.08 | +0.00 ± 0.01 | no change |  |
| Nature's Claim | Bilbo, Fellow Conspirator | Scenes (Binder) | +0.00 ± 0.01 | no change |  |
| Scavenging Ooze | Lotho, Corrupt Shirriff | buy $9.42 | +0.00 ± 0.01 | no change |  |
| Forest | Hobbit Hole | Bulk (Avatar red box) | +0.00 ± 0.03 | no change |  |
| Read the Bones | The Sackville-Bagginses | buy $1.11 | +0.01 ± 0.01 | no change |  |
| Read the Bones | Commander's Sphere | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.02 | no change |  |
| Tireless Tracker | Night's Whisper | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.02 | no change |  |
| Witch of the Moors | Dusk // Dawn | buy $0.34 | +0.01 ± 0.01 | slower |  |
| Forest | Graypelt Refuge | Bulk (Avatar red box) | +0.01 ± 0.01 | slower |  |
| Defile | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.01 | slower |  |
| Prismatic Ending | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.01 | slower |  |
| Prismatic Ending | Call of the Ring | buy $3.63 | +0.01 ± 0.01 | slower |  |
| Defile | Call of the Ring | buy $3.63 | +0.02 ± 0.01 | slower |  |
| Nature's Claim | Call of the Ring | buy $3.63 | +0.02 ± 0.01 | slower |  |
| Scavenging Ooze | The Battle of Bywater | buy $2.15 | +0.02 ± 0.01 | slower |  |
| Nature's Claim | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.02 ± 0.01 | slower |  |
| Forest | Rogue's Passage | Bulk (Avatar red box) | +0.02 ± 0.01 | slower |  |
| Forest | Access Tunnel | Bulk (Avatar red box) | +0.02 ± 0.01 | slower |  |
| Plains | Minas Tirith | buy $6.68 | +0.02 ± 0.01 | slower |  |
| Thought Vessel | Many Partings | buy $0.28 | +0.02 ± 0.03 | no change |  |
| Thought Vessel | Elanor Gardner | buy $3.14 | +0.02 ± 0.03 | no change |  |
| Witch of the Moors | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.02 ± 0.01 | slower |  |
| Read the Bones | Mentor of the Meek | The Hobbit Bulk (Avatar white box) | +0.03 ± 0.01 | slower |  |
| Scavenging Ooze | Bilbo, Fellow Conspirator | Scenes (Binder) | +0.03 ± 0.01 | slower |  |
| Blossoming Bogbeast | Prize Pig | The Hobbit Bulk (Avatar white box) | +0.03 ± 0.02 | slower |  |
| Read the Bones | Idol of Oblivion | buy $3.70 | +0.03 ± 0.01 | slower |  |
| Thought Vessel | Prize Pig | The Hobbit Bulk (Avatar white box) | +0.03 ± 0.02 | slower |  |
| Read the Bones | Call of the Ring | buy $3.63 | +0.03 ± 0.01 | slower |  |
| Scavenging Ooze | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.04 ± 0.01 | slower |  |
| Scavenging Ooze | Call of the Ring | buy $3.63 | +0.04 ± 0.01 | slower |  |
| Tireless Tracker | The Sackville-Bagginses | buy $1.11 | +0.05 ± 0.01 | slower |  |
| Blossoming Bogbeast | Lotho, Corrupt Shirriff | buy $9.42 | +0.05 ± 0.02 | slower |  |
| Tireless Tracker | Commander's Sphere | The Hobbit Bulk (Avatar white box) | +0.05 ± 0.02 | slower |  |
| Thought Vessel | Lotho, Corrupt Shirriff | buy $9.42 | +0.05 ± 0.02 | slower |  |
| Witch of the Moors | Trading Post | The Hobbit Bulk (Avatar white box) | +0.05 ± 0.01 | slower |  |
| Thought Vessel | Bag End Banquet | Scenes (Binder) | +0.06 ± 0.02 | slower |  |
| Blossoming Bogbeast | The Battle of Bywater | buy $2.15 | +0.06 ± 0.01 | slower |  |
| Thought Vessel | Bilbo, Fellow Conspirator | Scenes (Binder) | +0.06 ± 0.02 | slower |  |
| Blossoming Bogbeast | Bilbo, Fellow Conspirator | Scenes (Binder) | +0.06 ± 0.02 | slower |  |
| Tireless Tracker | Mentor of the Meek | The Hobbit Bulk (Avatar white box) | +0.06 ± 0.01 | slower |  |
| Tireless Tracker | Idol of Oblivion | buy $3.70 | +0.07 ± 0.02 | slower |  |
| Blossoming Bogbeast | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.07 ± 0.02 | slower |  |
| Blossoming Bogbeast | Call of the Ring | buy $3.63 | +0.07 ± 0.02 | slower |  |
| Tireless Tracker | Call of the Ring | buy $3.63 | +0.08 ± 0.02 | slower |  |

## Cut candidates

Inclusion under 5% and synergy at or below +0.00, or not on EDHREC's page. Cards the plan file protects or names as goal pieces are never cut (12 in this deck).

- Witch of the Moors: not on EDHREC's page; role Recursion; dead in hand 4%
- Blossoming Bogbeast: not on EDHREC's page; role none; dead in hand 2%
- Read the Bones: not on EDHREC's page; role Card draw; dead in hand 0%
- Sidequest: Catch a Fish // Cooking Campsite: not on EDHREC's page; role Ramp; dead in hand 0%
- Tireless Tracker: not on EDHREC's page; role Card draw; dead in hand 0%
- Scavenging Ooze: not on EDHREC's page; role none; dead in hand 0%
- Defile: not on EDHREC's page; role Targeted removal; dead in hand 0%
- Nature's Claim: not on EDHREC's page; role Targeted removal; dead in hand 0%
- Prismatic Ending: not on EDHREC's page; role Targeted removal; dead in hand 0%
- Thought Vessel: not on EDHREC's page; role Ramp; dead in hand 0%

Short roles (below the EDHREC average): Board wipes (2, EDHREC average 4), Card draw (9, EDHREC average 10), Ramp (15, EDHREC average 20), Recursion (3, EDHREC average 4).

## Import list: binder only

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Frodo, Adventurous Hobbit
1 Sam, Loyal Attendant
1 Academy Manufactor
1 Al Bhed Salvagers
1 Anguished Unmaking
1 Arcane Signet
1 Banquet Guests
1 Belladonna Took
1 Bilbo, Birthday Celebrant
1 Birds of Paradise
1 Blossoming Bogbeast
1 Brushland
1 Canopy Vista
1 Cauldron Familiar
1 Chromatic Lantern
1 Command Tower
1 Cultivate
1 Dawn of Hope
1 Defile
1 Delighted Halfling
1 Diabolic Intent
1 Essence Warden
1 Exotic Orchard
1 Exquisite Blood
1 Fabled Passage
1 Farmer Cotton
1 Farseek
1 Feasting Hobbit
1 Fellwar Stone
1 Field-Tested Frying Pan
8 Forest
1 Fortified Village
1 Fumigate
1 Ghost Quarter
1 Gilded Goose
1 Godless Shrine
1 Gyome, Master Chef
1 Heroic Intervention
1 Isolated Chapel
1 Lightning Greaves
1 Meriadoc Brandybuck
1 Merry, Warden of Isengard
1 Mirkwood Bats
1 Mortify
1 Murmuring Bosk
1 Nadier's Nightblade
1 Nature's Claim
1 Necroblossom Snarl
1 Of Herbs and Stewed Rabbit
1 Overgrown Tomb
1 Path of Ancestry
1 Path to Exile
1 Peregrin Took
1 Pippin, Warden of Isengard
4 Plains
1 Bilbo, Fellow Conspirator
1 Prosperous Innkeeper
1 Rampant Growth
1 Night's Whisper
1 Rosie Cotton of South Lane
1 Samwise Gamgee
1 Sandsteppe Citadel
1 Sanguine Bond
1 Savvy Hunter
1 Scattered Groves
1 Scavenging Ooze
1 Shineshadow Snarl
1 Shire Terrace
1 Prize Pig
1 Sol Ring
1 Sunpetal Grove
4 Swamp
1 Scoured Barrens
1 Swords to Plowshares
1 Temple Garden
1 The Gaffer
1 The Shire
1 Thought Vessel
1 Tireless Provisioner
1 Tireless Tracker
1 Toxic Deluge
1 Trail of Crumbs
1 Treebeard, Gracious Host
1 Well of Lost Dreams
1 Samwise the Stouthearted
1 Witch's Oven
1 Woodland Cemetery
```

## Import list: with buying

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Frodo, Adventurous Hobbit
1 Sam, Loyal Attendant
1 Academy Manufactor
1 Al Bhed Salvagers
1 Anguished Unmaking
1 Arcane Signet
1 Banquet Guests
1 Belladonna Took
1 Bilbo, Birthday Celebrant
1 Birds of Paradise
1 Blossoming Bogbeast
1 Brushland
1 Canopy Vista
1 Cauldron Familiar
1 Chromatic Lantern
1 Command Tower
1 Cultivate
1 Dawn of Hope
1 Defile
1 Delighted Halfling
1 Diabolic Intent
1 Essence Warden
1 Exotic Orchard
1 Exquisite Blood
1 Fabled Passage
1 Farmer Cotton
1 Farseek
1 Feasting Hobbit
1 Fellwar Stone
1 Field-Tested Frying Pan
8 Forest
1 Fortified Village
1 Fumigate
1 Ghost Quarter
1 Gilded Goose
1 Godless Shrine
1 Gyome, Master Chef
1 Heroic Intervention
1 Isolated Chapel
1 Lightning Greaves
1 Meriadoc Brandybuck
1 Merry, Warden of Isengard
1 Mirkwood Bats
1 Mortify
1 Murmuring Bosk
1 Nadier's Nightblade
1 Lotho, Corrupt Shirriff
1 Necroblossom Snarl
1 Of Herbs and Stewed Rabbit
1 Overgrown Tomb
1 Path of Ancestry
1 Path to Exile
1 Peregrin Took
1 Pippin, Warden of Isengard
4 Plains
1 Bilbo, Fellow Conspirator
1 Prosperous Innkeeper
1 Rampant Growth
1 Night's Whisper
1 Rosie Cotton of South Lane
1 Samwise Gamgee
1 Sandsteppe Citadel
1 Sanguine Bond
1 Savvy Hunter
1 Scattered Groves
1 Scavenging Ooze
1 Shineshadow Snarl
1 Shire Terrace
1 Prize Pig
1 Sol Ring
1 Sunpetal Grove
5 Swamp
1 Swords to Plowshares
1 Temple Garden
1 The Gaffer
1 The Shire
1 Thought Vessel
1 Tireless Provisioner
1 Tireless Tracker
1 Toxic Deluge
1 Trail of Crumbs
1 Treebeard, Gracious Host
1 Well of Lost Dreams
1 Samwise the Stouthearted
1 Witch's Oven
1 Woodland Cemetery
```
