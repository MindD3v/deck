# Swap proposal: Food and Fellowship EDH Deck - v3

Generated 2026-12-21 by `scripts/propose_swaps.py` from [food-and-fellowship-v3.md](food-and-fellowship-v3.md) with plan [food-and-fellowship-v3-plan.json](food-and-fellowship-v3-plan.json).
Source: binder cards, and singles up to $10 compared separately. Goldfish: seed 20261216, 2,000 normal games, 500 per stress mode, interaction `hold`. EDHREC: upgraded, optimized pages (5,017 decks).

A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, so those swaps rest on EDHREC alone. This tool never edits deck files.

## Is buying worth it?

The package with buying against the binder-only package, on the same shuffles: win turn -0.06 (standard error 0.02, faster), for $25.13 (5 cards). Against the current deck: binder only +0.01 turns (standard error 0.02, no change); with buying -0.04 turns (standard error 0.01, faster).

The binder-only package is the default. Buying is worth it only when its line says faster, or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.

## Binder-only swaps

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Nature's Claim | Bag End Banquet | Scenes (Binder) | Moves a slot from Targeted removal (6, EDHREC average 6) to Ramp (16, EDHREC average 20). Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 6%. In: EDHREC 35%, synergy +0.28. Out: not on EDHREC's page. Bracket unchanged. |
| Defile | Go for the Throat | The Hobbit Bulk (Avatar white box) | Targeted removal. Win turn +0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 36%, synergy +0.29. Out: not on EDHREC's page. Bracket unchanged. |
| Forest | Hobbit Hole | Bulk (Avatar red box) | Land: replaces one Forest. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 33%, synergy +0.26. Out: basic land. Bracket unchanged. |
| Forest | Rogue's Passage | Bulk (Avatar red box) | Land: replaces one Forest. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 48%, synergy +0.32. Out: basic land. Bracket unchanged. |
| Forest | Access Tunnel | Bulk (Avatar red box) | Land: replaces one Forest. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 37%, synergy +0.21. Out: basic land. Bracket unchanged. |

## Swaps with buying

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Nature's Claim | Lotho, Corrupt Shirriff | buy $9.42 | Moves a slot from Targeted removal (6, EDHREC average 6) to Ramp (16, EDHREC average 20). Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 1%. In: EDHREC 54%, synergy +0.45. Out: not on EDHREC's page. Bracket unchanged. Against the best binder card for this slot (Bag End Banquet): -0.00 (no change). |
| Forest | Llanowar Wastes | buy $0.98 | Land: replaces one Forest. Win turn -0.01 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 32%, synergy +0.02. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Hobbit Hole): -0.02 (no change). |
| Forest | Undergrowth Stadium | buy $5.08 | Land: replaces one Forest. Win turn -0.01 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 31%, synergy +0.03. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Hobbit Hole): -0.02 (no change). |
| Forest | Bountiful Promenade | buy $4.86 | Land: replaces one Forest. Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 28%, synergy +0.01. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Hobbit Hole): -0.01 (no change). |
| Forest | Horizon Canopy | buy $4.79 | Land: replaces one Forest. Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 20%, synergy +0.12. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Hobbit Hole): -0.01 (no change). |

## Before and after

Each package against the current deck. Average win turn change: binder only +0.01 turns (standard error 0.02, no change); with buying -0.04 turns (standard error 0.01, faster).

| Metric | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Opening 7 is a keep | 80% | 79% | 80% |
| Land drop hit on turn 4 | 75% | 75% | 75% |
| Missing a color, turn 3 | 11% | 11% | 8% |
| Mana available, turn 4 / turn 6 | 4.3 / 5.9 | 4.3 / 5.9 | 4.2 / 5.9 |
| Commander cast (median) | 4 | 4 | 4 |
| Dead cards in hand at turn 6 | 0.22 | 0.28 | 0.19 |
| Exquisite Blood combo online (median, reached) | >12 (8%) | >12 (8%) | >12 (8%) |
| Food engine online (median, reached) | 7 (78%) | 7 (77%) | 7 (78%) |
| Drain engine online (median, reached) | 8 (76%) | 8 (76%) | 8 (76%) |
| Win (median, reached by turn 12) | 11 (73%) | 11 (74%) | 11 (75%) |
| Average win turn (no win counts as 13) | 11.23 | 11.25 | 11.19 |
| Win, commander removed (median, reached) | 12 (68%) | 12 (66%) | 12 (69%) |
| Win, wipe (median, reached) | >12 (11%) | >12 (12%) | >12 (10%) |
| Rules bracket | 4 (0 Game Changers, 1 two-card combos) | 4 (0 Game Changers, 1 two-card combos) | 4 (0 Game Changers, 1 two-card combos) |
| Cost | $0 | $0.00 | $25.13 |

**Roles** (EDHREC average in parentheses):

| Role | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Ramp (20) | 16 | 17 | 17 |
| Card draw (10) | 9 | 9 | 9 |
| Targeted removal (6) | 6 | 5 | 5 |
| Board wipes (4) | 2 | 2 | 2 |
| Recursion (4) | 3 | 3 | 3 |

## Every swap tested

Each swap alone against the current deck, on the same shuffles. Win turn change is the average change in the turn the deck wins (negative is faster).

| Out | In | Source | Win turn change | Result | Chosen |
| --- | --- | --- | --- | --- | --- |
| Nature's Claim | Lotho, Corrupt Shirriff | buy $9.42 | -0.02 ± 0.01 | faster | with buying |
| Forest | Llanowar Wastes | buy $0.98 | -0.01 ± 0.01 | faster | with buying |
| Forest | Undergrowth Stadium | buy $5.08 | -0.01 ± 0.01 | faster | with buying |
| Nature's Claim | Bag End Banquet | Scenes (Binder) | -0.01 ± 0.01 | no change | binder only |
| Defile | Lotho, Corrupt Shirriff | buy $9.42 | -0.01 ± 0.01 | faster |  |
| Forest | Bountiful Promenade | buy $4.86 | -0.01 ± 0.01 | no change | with buying |
| Forest | Horizon Canopy | buy $4.79 | -0.01 ± 0.01 | no change | with buying |
| Defile | The Battle of Bywater | buy $2.15 | -0.00 ± 0.00 | no change |  |
| Defile | Go for the Throat | The Hobbit Bulk (Avatar white box) | +0.00 ± 0.00 | no change | binder only |
| Nature's Claim | Go for the Throat | The Hobbit Bulk (Avatar white box) | +0.00 ± 0.00 | no change |  |
| Nature's Claim | The Battle of Bywater | buy $2.15 | +0.00 ± 0.00 | no change |  |
| Defile | Bag End Banquet | Scenes (Binder) | +0.00 ± 0.01 | no change |  |
| Defile | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.00 ± 0.01 | no change |  |
| Forest | Hobbit Hole | Bulk (Avatar red box) | +0.01 ± 0.03 | no change | binder only |
| Scavenging Ooze | Lotho, Corrupt Shirriff | buy $9.42 | +0.01 ± 0.00 | slower |  |
| Forest | Rogue's Passage | Bulk (Avatar red box) | +0.01 ± 0.01 | no change | binder only |
| Forest | Access Tunnel | Bulk (Avatar red box) | +0.01 ± 0.01 | no change | binder only |
| Forest | Ash Barrens | Bulk (Avatar red box) | +0.01 ± 0.01 | no change |  |
| Defile | Call of the Ring | buy $3.63 | +0.01 ± 0.01 | slower |  |
| Nature's Claim | Call of the Ring | buy $3.63 | +0.01 ± 0.01 | slower |  |
| Scavenging Ooze | Bag End Banquet | Scenes (Binder) | +0.01 ± 0.01 | slower |  |
| Nature's Claim | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.01 | slower |  |
| Forest | Graypelt Refuge | Bulk (Avatar red box) | +0.01 ± 0.01 | slower |  |
| Thought Vessel | Many Partings | buy $0.28 | +0.01 ± 0.03 | no change |  |
| Tireless Tracker | Harmonize | The Hobbit Bulk (Avatar white box) | +0.01 ± 0.01 | no change |  |
| Thought Vessel | Elanor Gardner | buy $3.14 | +0.01 ± 0.03 | no change |  |
| Plains | Minas Tirith | buy $6.68 | +0.02 ± 0.01 | slower |  |
| Scavenging Ooze | Fell the Mighty | The Hobbit Bulk (Avatar white box) | +0.02 ± 0.01 | slower |  |
| Scavenging Ooze | The Battle of Bywater | buy $2.15 | +0.02 ± 0.01 | slower |  |
| Thought Vessel | Commander's Sphere | The Hobbit Bulk (Avatar white box) | +0.03 ± 0.02 | slower |  |
| Thought Vessel | Lotho, Corrupt Shirriff | buy $9.42 | +0.03 ± 0.02 | slower |  |
| Thought Vessel | Bag End Banquet | Scenes (Binder) | +0.03 ± 0.02 | slower |  |
| Scavenging Ooze | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.03 ± 0.01 | slower |  |
| Scavenging Ooze | Call of the Ring | buy $3.63 | +0.04 ± 0.01 | slower |  |
| Thought Vessel | The Notary Hobbits | The Hobbit Bulk (Avatar white box) | +0.05 ± 0.02 | slower |  |
| Tireless Tracker | The Sackville-Bagginses | buy $1.11 | +0.05 ± 0.01 | slower |  |
| Blossoming Bogbeast | Bag End Banquet | Scenes (Binder) | +0.05 ± 0.01 | slower |  |
| Tireless Tracker | Mentor of the Meek | The Hobbit Bulk (Avatar white box) | +0.05 ± 0.01 | slower |  |
| Tireless Tracker | Commander's Sphere | The Hobbit Bulk (Avatar white box) | +0.05 ± 0.02 | slower |  |
| Blossoming Bogbeast | Lotho, Corrupt Shirriff | buy $9.42 | +0.06 ± 0.01 | slower |  |
| Blossoming Bogbeast | Fell the Mighty | The Hobbit Bulk (Avatar white box) | +0.06 ± 0.01 | slower |  |
| Blossoming Bogbeast | The Battle of Bywater | buy $2.15 | +0.06 ± 0.02 | slower |  |
| Tireless Tracker | Idol of Oblivion | buy $3.70 | +0.07 ± 0.01 | slower |  |
| Tireless Tracker | Call of the Ring | buy $3.63 | +0.07 ± 0.01 | slower |  |
| Blossoming Bogbeast | Call of the Ring | buy $3.63 | +0.08 ± 0.02 | slower |  |
| Blossoming Bogbeast | Revive the Shire | The Hobbit Bulk (Avatar white box) | +0.08 ± 0.02 | slower |  |

## Cut candidates

Inclusion under 5% and synergy at or below +0.00, or not on EDHREC's page. Cards the plan file protects or names as goal pieces are never cut (12 in this deck).

- Blossoming Bogbeast: not on EDHREC's page; role none; dead in hand 2%
- Scavenging Ooze: not on EDHREC's page; role none; dead in hand 0%
- Tireless Tracker: not on EDHREC's page; role Card draw; dead in hand 0%
- Defile: not on EDHREC's page; role Targeted removal; dead in hand 0%
- Nature's Claim: not on EDHREC's page; role Targeted removal; dead in hand 0%
- Thought Vessel: not on EDHREC's page; role Ramp; dead in hand 0%

Short roles (below the EDHREC average): Board wipes (2, EDHREC average 4), Card draw (9, EDHREC average 10), Ramp (16, EDHREC average 20), Recursion (3, EDHREC average 4).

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
1 Bilbo, Fellow Conspirator
1 Birds of Paradise
1 Blossoming Bogbeast
1 Brushland
1 Canopy Vista
1 Cauldron Familiar
1 Chromatic Lantern
1 Command Tower
1 Cultivate
1 Dawn of Hope
1 Go for the Throat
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
5 Forest
1 Hobbit Hole
1 Rogue's Passage
1 Access Tunnel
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
1 Bag End Banquet
1 Necroblossom Snarl
1 Night's Whisper
1 Of Herbs and Stewed Rabbit
1 Overgrown Tomb
1 Path of Ancestry
1 Path to Exile
1 Peregrin Took
1 Pippin, Warden of Isengard
4 Plains
1 Prize Pig
1 Prosperous Innkeeper
1 Rampant Growth
1 Rosie Cotton of South Lane
1 Samwise Gamgee
1 Samwise the Stouthearted
1 Sandsteppe Citadel
1 Sanguine Bond
1 Savvy Hunter
1 Scattered Groves
1 Scavenging Ooze
1 Scoured Barrens
1 Shineshadow Snarl
1 Shire Terrace
1 Sol Ring
1 Sunpetal Grove
4 Swamp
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
1 Bilbo, Fellow Conspirator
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
4 Forest
1 Llanowar Wastes
1 Undergrowth Stadium
1 Bountiful Promenade
1 Horizon Canopy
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
1 Night's Whisper
1 Of Herbs and Stewed Rabbit
1 Overgrown Tomb
1 Path of Ancestry
1 Path to Exile
1 Peregrin Took
1 Pippin, Warden of Isengard
4 Plains
1 Prize Pig
1 Prosperous Innkeeper
1 Rampant Growth
1 Rosie Cotton of South Lane
1 Samwise Gamgee
1 Samwise the Stouthearted
1 Sandsteppe Citadel
1 Sanguine Bond
1 Savvy Hunter
1 Scattered Groves
1 Scavenging Ooze
1 Scoured Barrens
1 Shineshadow Snarl
1 Shire Terrace
1 Sol Ring
1 Sunpetal Grove
4 Swamp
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
1 Witch's Oven
1 Woodland Cemetery
```
