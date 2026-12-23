# Swap proposal: Y'shtola, Night's Blessed EDH Deck - v6

Generated 2026-12-21 by `scripts/propose_swaps.py` from [yshtola-nights-blessed-v6.md](yshtola-nights-blessed-v6.md) with plan [yshtola-nights-blessed-v6-plan.json](yshtola-nights-blessed-v6-plan.json).
Source: binder cards, and singles up to $10 compared separately. Goldfish: seed 20261216, 2,000 normal games, 500 per stress mode, interaction `one_per_turn`. EDHREC: upgraded, optimized pages (12,094 decks).

A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, so those swaps rest on EDHREC alone. This tool never edits deck files.

## Is buying worth it?

The package with buying against the binder-only package, on the same shuffles: win turn -0.01 (standard error 0.01, no change), for $12.17 (4 cards). Against the current deck: binder only +0.01 turns (standard error 0.01, no change); with buying -0.00 turns (standard error 0.02, no change).

The binder-only package is the default. Buying is worth it only when its line says faster, or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.

## Binder-only swaps

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Ponder | Baleful Strix | FIC (Box) | Card draw. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 26%, synergy +0.05. Out: not on EDHREC's page. Bracket unchanged. |

Dropped after the package test (the rest of the package was faster without them): Swamp → Sunlit Marsh, Swamp → Contaminated Aquifer.

## Swaps with buying

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Swamp | City of Brass | buy $9.23 | Land: replaces one Swamp. Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 23%, synergy +0.08. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Sunlit Marsh): -0.02 (faster). |
| Swamp | Shipwreck Marsh | buy $2.16 | Land: replaces one Swamp. Win turn -0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 23%, synergy +0.01. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Sunlit Marsh): -0.01 (no change). |
| Island | Adarkar Wastes | buy $0.42 | Land: replaces one Island. Win turn -0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 38%, synergy +0.04. Out: basic land. Bracket unchanged. |
| Swamp | Caves of Koilos | buy $0.36 | Land: replaces one Swamp. Win turn -0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 37%, synergy +0.01. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Sunlit Marsh): -0.01 (no change). |
| Ponder | Baleful Strix | FIC (Box) | Card draw. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 26%, synergy +0.05. Out: not on EDHREC's page. Bracket unchanged. |

## Before and after

Each package against the current deck. Average win turn change: binder only +0.01 turns (standard error 0.01, no change); with buying -0.00 turns (standard error 0.02, no change).

| Metric | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Opening 7 is a keep | 74% | 73% | 74% |
| Land drop hit on turn 4 | 64% | 64% | 63% |
| Missing a color, turn 3 | 12% | 12% | 8% |
| Mana available, turn 4 / turn 6 | 4.2 / 5.9 | 4.2 / 5.8 | 4.2 / 5.8 |
| Commander cast (median) | 4 | 4 | 4 |
| Dead cards in hand at turn 6 | 0.35 | 0.36 | 0.35 |
| Exquisite Blood combo online (median, reached) | 11 (67%) | 11 (66%) | 11 (67%) |
| Drain engine online (median, reached) | 7 (88%) | 7 (88%) | 7 (88%) |
| Win (median, reached by turn 12) | 11 (78%) | 11 (78%) | 11 (79%) |
| Average win turn (no win counts as 13) | 10.71 | 10.72 | 10.71 |
| Win, commander removed (median, reached) | 12 (64%) | 12 (64%) | 12 (64%) |
| Win, wipe (median, reached) | >12 (48%) | >12 (46%) | >12 (47%) |
| Rules bracket | 4 (3 Game Changers, 2 two-card combos) | 4 (3 Game Changers, 2 two-card combos) | 4 (3 Game Changers, 2 two-card combos) |
| Cost | $0 | $0.00 | $12.17 |

**Roles** (EDHREC average in parentheses):

| Role | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Ramp (14) | 11 | 11 | 11 |
| Protection (1) | 0 | 0 | 0 |

## Every swap tested

Each swap alone against the current deck, on the same shuffles. Win turn change is the average change in the turn the deck wins (negative is faster).

| Out | In | Source | Win turn change | Result | Chosen |
| --- | --- | --- | --- | --- | --- |
| Swamp | City of Brass | buy $9.23 | -0.01 ± 0.01 | no change | with buying |
| Swamp | Shipwreck Marsh | buy $2.16 | -0.00 ± 0.01 | no change | with buying |
| Island | Adarkar Wastes | buy $0.42 | -0.00 ± 0.01 | no change | with buying |
| Swamp | Caves of Koilos | buy $0.36 | -0.00 ± 0.01 | no change | with buying |
| Ponder | Baleful Strix | FIC (Box) | +0.01 ± 0.02 | no change | binder only, with buying |
| Swamp | Sunlit Marsh | FIC (Box) | +0.01 ± 0.01 | no change | dropped (binder only) |
| Swamp | Contaminated Aquifer | FIC (Box) | +0.01 ± 0.01 | no change | dropped (binder only) |
| Swamp | Reliquary Tower | buy $3.98 | +0.02 ± 0.02 | slower |  |
| Preordain | Baleful Strix | FIC (Box) | +0.02 ± 0.01 | slower |  |
| Ponder | Lethal Scheme | FIC (Box) | +0.02 ± 0.02 | slower |  |
| Ponder | Phyrexian Arena | Cactuar Binder | +0.02 ± 0.02 | slower |  |
| Swamp | Temple of the False God | FIC (Box) | +0.03 ± 0.02 | slower |  |
| Preordain | Phyrexian Arena | Cactuar Binder | +0.03 ± 0.02 | slower |  |
| Ponder | Flawless Maneuver | buy $7.84 | +0.03 ± 0.02 | slower |  |
| Preordain | Lethal Scheme | FIC (Box) | +0.03 ± 0.02 | slower |  |
| Ponder | Lotho, Corrupt Shirriff | buy $9.42 | +0.03 ± 0.02 | slower |  |
| Preordain | Flawless Maneuver | buy $7.84 | +0.03 ± 0.02 | slower |  |
| Preordain | Lotho, Corrupt Shirriff | buy $9.42 | +0.04 ± 0.02 | slower |  |
| Ponder | Talion, the Kindly Lord | buy $7.16 | +0.06 ± 0.02 | slower |  |
| Preordain | Talion, the Kindly Lord | buy $7.16 | +0.08 ± 0.02 | slower |  |
| Painful Truths | Phyrexian Arena | Cactuar Binder | +0.10 ± 0.02 | slower |  |
| Painful Truths | Baleful Strix | FIC (Box) | +0.10 ± 0.02 | slower |  |
| Painful Truths | Lethal Scheme | FIC (Box) | +0.11 ± 0.02 | slower |  |
| Painful Truths | Flawless Maneuver | buy $7.84 | +0.11 ± 0.02 | slower |  |
| Painful Truths | Lotho, Corrupt Shirriff | buy $9.42 | +0.12 ± 0.02 | slower |  |
| Painful Truths | Talion, the Kindly Lord | buy $7.16 | +0.15 ± 0.02 | slower |  |

## Cut candidates

Inclusion under 5% and synergy at or below +0.00, or not on EDHREC's page. Cards the plan file protects or names as goal pieces are never cut (7 in this deck).

- Painful Truths: not on EDHREC's page; role Card draw; dead in hand 0%
- Ponder: not on EDHREC's page; role Card draw; dead in hand 0%
- Preordain: not on EDHREC's page; role Card draw; dead in hand 0%

Short roles (below the EDHREC average): Protection (0, EDHREC average 1), Ramp (11, EDHREC average 14).

## Import list: binder only

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Y'shtola, Night's Blessed
1 Alisaie Leveilleur
1 Alphinaud Leveilleur
1 Anguished Unmaking
1 Arcane Sanctum
1 Arcane Signet
1 Archaeomancer's Map
1 Archmage Emeritus
1 Ash Barrens
1 Authority of the Consuls
1 Bender's Waterskin
1 Brainstorm
1 Choked Estuary
1 Circle of Power
1 Command Tower
1 Counterspell
1 Curiosity
1 Cyclonic Rift
1 Damn
1 Darkwater Catacombs
1 Demolition Field
1 Demonic Tutor
1 Desolate Mire
1 Dig Through Time
1 Dismember
1 Drowned Catacomb
1 Emet-Selch of the Third Seat
1 Enlightened Tutor
1 Evolving Wilds
1 Exotic Orchard
1 Exquisite Blood
1 Exsanguinate
1 Fandaniel, Telophoroi Ascian
1 Fellwar Stone
1 Fetid Heath
1 Frantic Search
1 Ghostly Prison
1 Glacial Fortress
1 Godless Shrine
1 Hallowed Fountain
1 Helm of the Ghastlord
1 Hermes, Overseer of Elpis
1 Idyllic Beachfront
3 Island
1 Isolated Chapel
1 Kambal, Consul of Allocation
1 Krile Baldesion
1 Lyse Hext
1 Murderous Rider // Swift End
1 Negate
1 Observed Stasis
1 Ophidian Eye
1 Painful Truths
1 Papalymo Totolymo
1 Path of Ancestry
3 Plains
1 Baleful Strix
1 Port Town
1 Prairie Stream
1 Preordain
1 Propaganda
1 Relic of Legends
1 Rewind
1 Risky Shortcut
1 Sanguine Bond
1 Scavenger Grounds
1 Shineshadow Snarl
1 Skycloud Expanse
1 Snuff Out
1 Sol Ring
1 Stormscape Familiar
1 Stroke of Midnight
1 Sublime Epiphany
1 Sunken Hollow
1 Sunken Ruins
4 Swamp
1 Swords to Plowshares
1 Sygg, River Cutthroat
1 Syphon Mind
1 Talisman of Dominance
1 Talisman of Hierarchy
1 Talisman of Progress
1 Tataru Taru
1 Thought Vessel
1 Toxic Deluge
1 Transpose
1 Treasure Cruise
1 Underground River
1 Unwind
1 Vindicate
1 Vito, Thorn of the Dusk Rose
1 Void Rend
1 Watery Grave
```

## Import list: with buying

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Y'shtola, Night's Blessed
1 Alisaie Leveilleur
1 Alphinaud Leveilleur
1 Anguished Unmaking
1 Arcane Sanctum
1 Arcane Signet
1 Archaeomancer's Map
1 Archmage Emeritus
1 Ash Barrens
1 Authority of the Consuls
1 Bender's Waterskin
1 Brainstorm
1 Choked Estuary
1 Circle of Power
1 Command Tower
1 Counterspell
1 Curiosity
1 Cyclonic Rift
1 Damn
1 Darkwater Catacombs
1 Demolition Field
1 Demonic Tutor
1 Desolate Mire
1 Dig Through Time
1 Dismember
1 Drowned Catacomb
1 Emet-Selch of the Third Seat
1 Enlightened Tutor
1 Evolving Wilds
1 Exotic Orchard
1 Exquisite Blood
1 Exsanguinate
1 Fandaniel, Telophoroi Ascian
1 Fellwar Stone
1 Fetid Heath
1 Frantic Search
1 Ghostly Prison
1 Glacial Fortress
1 Godless Shrine
1 Hallowed Fountain
1 Helm of the Ghastlord
1 Hermes, Overseer of Elpis
1 Idyllic Beachfront
2 Island
1 Adarkar Wastes
1 Isolated Chapel
1 Kambal, Consul of Allocation
1 Krile Baldesion
1 Lyse Hext
1 Murderous Rider // Swift End
1 Negate
1 Observed Stasis
1 Ophidian Eye
1 Painful Truths
1 Papalymo Totolymo
1 Path of Ancestry
3 Plains
1 Baleful Strix
1 Port Town
1 Prairie Stream
1 Preordain
1 Propaganda
1 Relic of Legends
1 Rewind
1 Risky Shortcut
1 Sanguine Bond
1 Scavenger Grounds
1 Shineshadow Snarl
1 Skycloud Expanse
1 Snuff Out
1 Sol Ring
1 Stormscape Familiar
1 Stroke of Midnight
1 Sublime Epiphany
1 Sunken Hollow
1 Sunken Ruins
1 Swamp
1 City of Brass
1 Shipwreck Marsh
1 Caves of Koilos
1 Swords to Plowshares
1 Sygg, River Cutthroat
1 Syphon Mind
1 Talisman of Dominance
1 Talisman of Hierarchy
1 Talisman of Progress
1 Tataru Taru
1 Thought Vessel
1 Toxic Deluge
1 Transpose
1 Treasure Cruise
1 Underground River
1 Unwind
1 Vindicate
1 Vito, Thorn of the Dusk Rose
1 Void Rend
1 Watery Grave
```
