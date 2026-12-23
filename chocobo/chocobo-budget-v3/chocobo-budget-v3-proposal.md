# Swap proposal: Choco, Seeker of Paradise EDH Deck - Budget v3

Generated 2026-12-21 by `scripts/propose_swaps.py` from [chocobo-budget-v3.md](chocobo-budget-v3.md) with plan [chocobo-budget-v3-plan.json](chocobo-budget-v3-plan.json).
Source: binder cards, and singles up to $10 compared separately. Goldfish: seed 20261216, 2,000 normal games, 500 per stress mode, interaction `hold`. EDHREC: upgraded, optimized pages (2,050 decks).

A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, so those swaps rest on EDHREC alone. This tool never edits deck files.

## Is buying worth it?

The package with buying against the binder-only package, on the same shuffles: win turn -0.11 (standard error 0.02, faster), for $20.43 (5 cards). Against the current deck: binder only +0.01 turns (standard error 0.01, no change); with buying -0.11 turns (standard error 0.02, faster).

The binder-only package is the default. Buying is worth it only when its line says faster, or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.

## Binder-only swaps

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Guadosalam, Farplane Gateway | Adventurer's Inn | Final Fantasy (FIN) Bulk | Land. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 6%, synergy +0.05. Out: not on EDHREC's page. Bracket unchanged. |

## Swaps with buying

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Forest | Simic Growth Chamber | buy $0.35 | Land: replaces one Forest. Win turn -0.06 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 26%, synergy +0.12. Out: basic land. Bracket unchanged. |
| Seedborn Muse | Ledger Shredder | buy $9.79 | Moves a slot from no role to Card draw (5, EDHREC average 7). Win turn -0.03 (faster), mana by turn 4 +0.0, dead in hand 3% → 0%. In: EDHREC 54%, synergy +0.48. Out: not on EDHREC's page. Bracket unchanged. |
| Guadosalam, Farplane Gateway | Rejuvenating Springs | buy $4.31 | Land. Win turn -0.03 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 39%, synergy +0.05. Out: not on EDHREC's page. Bracket unchanged. Against the best binder card for this slot (Adventurer's Inn): -0.03 (faster). |
| Forest | Bountiful Promenade | buy $4.86 | Land: replaces one Forest. Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 35%, synergy +0.05. Out: basic land. Bracket unchanged. |
| Forest | Fabled Passage | buy $1.12 | Land: replaces one Forest. Win turn +0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 38%, synergy +0.25. Out: basic land. Bracket unchanged. |

## Before and after

Each package against the current deck. Average win turn change: binder only +0.01 turns (standard error 0.01, no change); with buying -0.11 turns (standard error 0.02, faster).

| Metric | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Opening 7 is a keep | 73% | 73% | 74% |
| Land drop hit on turn 4 | 73% | 73% | 74% |
| Missing a color, turn 3 | 13% | 14% | 10% |
| Mana available, turn 4 / turn 6 | 4.1 / 6.3 | 4.2 / 6.3 | 4.2 / 6.5 |
| Commander cast (median) | 4 | 4 | 4 |
| Dead cards in hand at turn 6 | 0.64 | 0.66 | 0.55 |
| Landfall engine online (median, reached) | 7 (85%) | 7 (85%) | 7 (86%) |
| Team pump online (median, reached) | 6 (93%) | 6 (93%) | 6 (92%) |
| Win (median, reached by turn 12) | 10 (94%) | 10 (93%) | 10 (95%) |
| Average win turn (no win counts as 13) | 9.89 | 9.90 | 9.79 |
| Win, commander removed (median, reached) | 11 (87%) | 11 (87%) | 10 (89%) |
| Win, wipe (median, reached) | 12 (76%) | 12 (76%) | 11 (77%) |
| Rules bracket | 4 (4 Game Changers, 0 two-card combos) | 4 (4 Game Changers, 0 two-card combos) | 3 (3 Game Changers, 0 two-card combos) |
| Cost | $0 | $0.00 | $20.43 |

**Roles** (EDHREC average in parentheses):

| Role | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Card draw (7) | 5 | 5 | 6 |
| Counterspells (4) | 3 | 3 | 3 |

## Every swap tested

Each swap alone against the current deck, on the same shuffles. Win turn change is the average change in the turn the deck wins (negative is faster).

| Out | In | Source | Win turn change | Result | Chosen |
| --- | --- | --- | --- | --- | --- |
| Forest | Simic Growth Chamber | buy $0.35 | -0.06 ± 0.02 | faster | with buying |
| Guadosalam, Farplane Gateway | Rejuvenating Springs | buy $4.31 | -0.03 ± 0.01 | faster | with buying |
| Seedborn Muse | Ledger Shredder | buy $9.79 | -0.03 ± 0.01 | faster | with buying |
| Forest | Bountiful Promenade | buy $4.86 | -0.02 ± 0.01 | faster | with buying |
| Thornwood Falls | Rejuvenating Springs | buy $4.31 | -0.02 ± 0.01 | faster |  |
| Skycloud Expanse | Rejuvenating Springs | buy $4.31 | -0.01 ± 0.01 | no change |  |
| Forest | Rejuvenating Springs | buy $4.31 | -0.00 ± 0.01 | no change |  |
| Seedborn Muse | Swan Song | buy $8.70 | +0.00 ± 0.01 | no change |  |
| Seedborn Muse | The Goose Mother | buy $0.31 | +0.00 ± 0.01 | no change |  |
| Guadosalam, Farplane Gateway | Fabled Passage | buy $1.12 | +0.00 ± 0.02 | no change |  |
| Guadosalam, Farplane Gateway | Adventurer's Inn | Final Fantasy (FIN) Bulk | +0.01 ± 0.01 | no change | binder only |
| Guadosalam, Farplane Gateway | Chocobo Camp | buy $7.88 | +0.01 ± 0.01 | slower |  |
| Thornwood Falls | Chocobo Camp | buy $7.88 | +0.01 ± 0.01 | slower |  |
| Forest | Fabled Passage | buy $1.12 | +0.01 ± 0.02 | no change | with buying |
| Thornwood Falls | Fabled Passage | buy $1.12 | +0.01 ± 0.02 | no change |  |
| Skycloud Expanse | Adventurer's Inn | Final Fantasy (FIN) Bulk | +0.02 ± 0.01 | slower |  |
| Thornwood Falls | Adventurer's Inn | Final Fantasy (FIN) Bulk | +0.02 ± 0.02 | slower |  |
| Forest | Adventurer's Inn | Final Fantasy (FIN) Bulk | +0.02 ± 0.02 | slower |  |
| Forest | Chocobo Camp | buy $7.88 | +0.02 ± 0.01 | slower |  |
| Skycloud Expanse | Chocobo Camp | buy $7.88 | +0.03 ± 0.01 | slower |  |
| Skycloud Expanse | Fabled Passage | buy $1.12 | +0.04 ± 0.02 | slower |  |

## Cut candidates

Inclusion under 5% and synergy at or below +0.00, or not on EDHREC's page. Cards the plan file protects or names as goal pieces are never cut (12 in this deck).

- Seedborn Muse: not on EDHREC's page; role none; dead in hand 3%
- Guadosalam, Farplane Gateway: not on EDHREC's page; role Lands; dead in hand 0%
- Skycloud Expanse: not on EDHREC's page; role Lands; dead in hand 0%
- Thornwood Falls: not on EDHREC's page; role Lands; dead in hand 0%

Short roles (below the EDHREC average): Card draw (5, EDHREC average 7), Counterspells (3, EDHREC average 4).

## Import list: binder only

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Choco, Seeker of Paradise
1 Adarkar Wastes
1 Airborne Aid
1 Ambrosia Whiteheart
1 Arcane Signet
1 Austere Command
1 Aven Mindcensor
1 Azorius Chancery
1 Balamb Garden, SeeD Academy // Balamb Garden, Airborne
1 Bartz and Boko
1 Beast Within
1 Birds of Paradise
1 Breeding Pool
1 Canopy Vista
1 Chocobo Kick
1 Chocobo Racetrack
1 Command Tower
1 Counterspell
1 Crop Rotation
1 Cultivate
1 Cyclonic Rift
1 Dazzling Denial
1 Dreamroot Cascade
1 Emeria Angel
1 Empyrean Eagle
1 Esior, Wardwing Familiar
1 Evolving Wilds
1 Exotic Orchard
1 Farseek
1 Favorable Winds
1 Felidar Retreat
1 Flooded Grove
1 Flurry of Wings
4 Forest
1 Gavony Township
1 Gilded Goose
1 Glacial Fortress
1 Adventurer's Inn
1 Gwaihir the Windlord
1 Gysahl Greens
1 Hallowed Fountain
1 Healer's Hawk
1 Herald's Horn
1 Hermes, Overseer of Elpis
1 Heroic Intervention
1 Hinterland Harbor
3 Island
1 Jackdaw Savior
1 Judge's Familiar
1 Kangee, Sky Warden
1 Kastral, the Windcrested
1 Kodama's Reach
1 Mirari's Wake
1 Mockingbird
1 Murmuration
1 Patchwork Banner
1 Path of Ancestry
1 Path to Exile
1 Perch Protection
3 Plains
1 Plumecreed Escort
1 Plumecreed Mentor
1 Prairie Stream
1 Rampant Growth
1 Reliquary Tower
1 Restless Anchorage
1 Ride the Shoopuf
1 Sazh Katzroy
1 Sazh's Chocobo
1 Seaside Citadel
1 Seedborn Muse
1 Sidequest: Raise a Chocobo // Black Chocobo
1 Skycloud Expanse
1 Sol Ring
1 Soulcatchers' Aerie
1 Spelunking
1 Summon: Choco/Mog
1 Summon: Fat Chocobo
1 Sunpetal Grove
1 Swiftfoot Boots
1 Swords to Plowshares
1 Tatyova, Benthic Druid
1 Tawnos, the Toymaker
1 Temple Garden
1 Terramorphic Expanse
1 Thornwood Falls
1 Thought Vessel
1 Traveling Chocobo
1 Warden of Evos Isle
1 Watcher of the Spheres
1 Winged Portent
1 Worldly Tutor
1 Zanarkand, Ancient Metropolis // Lasting Fayth
```

## Import list: with buying

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Choco, Seeker of Paradise
1 Adarkar Wastes
1 Airborne Aid
1 Ambrosia Whiteheart
1 Arcane Signet
1 Austere Command
1 Aven Mindcensor
1 Azorius Chancery
1 Balamb Garden, SeeD Academy // Balamb Garden, Airborne
1 Bartz and Boko
1 Beast Within
1 Birds of Paradise
1 Breeding Pool
1 Canopy Vista
1 Chocobo Kick
1 Chocobo Racetrack
1 Command Tower
1 Counterspell
1 Crop Rotation
1 Cultivate
1 Cyclonic Rift
1 Dazzling Denial
1 Dreamroot Cascade
1 Emeria Angel
1 Empyrean Eagle
1 Esior, Wardwing Familiar
1 Evolving Wilds
1 Exotic Orchard
1 Farseek
1 Favorable Winds
1 Felidar Retreat
1 Flooded Grove
1 Flurry of Wings
1 Forest
1 Simic Growth Chamber
1 Bountiful Promenade
1 Fabled Passage
1 Gavony Township
1 Gilded Goose
1 Glacial Fortress
1 Rejuvenating Springs
1 Gwaihir the Windlord
1 Gysahl Greens
1 Hallowed Fountain
1 Healer's Hawk
1 Herald's Horn
1 Hermes, Overseer of Elpis
1 Heroic Intervention
1 Hinterland Harbor
3 Island
1 Jackdaw Savior
1 Judge's Familiar
1 Kangee, Sky Warden
1 Kastral, the Windcrested
1 Kodama's Reach
1 Mirari's Wake
1 Mockingbird
1 Murmuration
1 Patchwork Banner
1 Path of Ancestry
1 Path to Exile
1 Perch Protection
3 Plains
1 Plumecreed Escort
1 Plumecreed Mentor
1 Prairie Stream
1 Rampant Growth
1 Reliquary Tower
1 Restless Anchorage
1 Ride the Shoopuf
1 Sazh Katzroy
1 Sazh's Chocobo
1 Seaside Citadel
1 Ledger Shredder
1 Sidequest: Raise a Chocobo // Black Chocobo
1 Skycloud Expanse
1 Sol Ring
1 Soulcatchers' Aerie
1 Spelunking
1 Summon: Choco/Mog
1 Summon: Fat Chocobo
1 Sunpetal Grove
1 Swiftfoot Boots
1 Swords to Plowshares
1 Tatyova, Benthic Druid
1 Tawnos, the Toymaker
1 Temple Garden
1 Terramorphic Expanse
1 Thornwood Falls
1 Thought Vessel
1 Traveling Chocobo
1 Warden of Evos Isle
1 Watcher of the Spheres
1 Winged Portent
1 Worldly Tutor
1 Zanarkand, Ancient Metropolis // Lasting Fayth
```
