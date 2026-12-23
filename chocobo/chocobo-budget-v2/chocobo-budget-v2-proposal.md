# Swap proposal: Choco, Seeker of Paradise EDH Deck - Budget V2

Generated 2026-12-20 by `scripts/propose_swaps.py` from [chocobo-budget-v2.md](chocobo-budget-v2.md) with plan [chocobo-budget-v2-plan.json](chocobo-budget-v2-plan.json).
Source: binder cards, and singles up to $10 compared separately. Goldfish: seed 20261216, 2,000 normal games, 500 per stress mode, interaction `hold`. EDHREC: upgraded, optimized pages (2,050 decks).

A swap is kept when the goldfish win turn is not slower (within two standard errors, on the same shuffles) and EDHREC favors the incoming card. The goldfish never casts held removal or protection, so those swaps rest on EDHREC alone. This tool never edits deck files.

## Is buying worth it?

The package with buying against the binder-only package, on the same shuffles: win turn -0.09 (standard error 0.01, faster), for $9.52 (3 cards). Against the current deck: binder only -0.18 turns (standard error 0.02, faster); with buying -0.27 turns (standard error 0.02, faster).

The binder-only package is the default. Buying is worth it only when its line says faster, or when EDHREC's case for a card (often removal or protection, which the goldfish holds) is strong.

## Binder-only swaps

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Crossroads Village | Breeding Pool | Cactuar Binder | Land. Win turn -0.11 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 60%, synergy +0.13. Out: not on EDHREC's page. Bracket unchanged. |
| Myriad Landscape | Dreamroot Cascade | Bulk (Avatar red box) | Land. Win turn -0.07 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 32%, synergy +0.03. Out: not on EDHREC's page. Bracket unchanged. |
| Plains | Hallowed Fountain | Cactuar Binder | Land: replaces one Plains. Win turn -0.01 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 59%, synergy +0.13. Out: basic land. Bracket unchanged. |
| Forest | Balamb Garden, SeeD Academy // Balamb Garden, Airborne | Final Fantasy (FIN) Binder | Land: replaces one Forest. Win turn +0.00 (no change), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 7%, synergy +0.06. Out: basic land. Bracket unchanged. |

## Swaps with buying

| Out | In | Source | Why |
| --- | --- | --- | --- |
| Crossroads Village | Breeding Pool | Cactuar Binder | Land. Win turn -0.11 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 60%, synergy +0.13. Out: not on EDHREC's page. Bracket unchanged. |
| Myriad Landscape | Rejuvenating Springs | buy $4.31 | Land. Win turn -0.07 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 39%, synergy +0.05. Out: not on EDHREC's page. Bracket unchanged. Against the best binder card for this slot (Hallowed Fountain): -0.02 (faster). |
| Forest | Simic Growth Chamber | buy $0.35 | Land: replaces one Forest. Win turn -0.07 (faster), mana by turn 4 +0.1, dead in hand 0% → 0%. In: EDHREC 26%, synergy +0.12. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Balamb Garden, SeeD Academy // Balamb Garden, Airborne): -0.07 (faster). |
| Forest | Bountiful Promenade | buy $4.86 | Land: replaces one Forest. Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 35%, synergy +0.05. Out: basic land. Bracket unchanged. Against the best binder card for this slot (Balamb Garden, SeeD Academy // Balamb Garden, Airborne): -0.02 (faster). |
| Thornwood Falls | Dreamroot Cascade | Bulk (Avatar red box) | Land. Win turn -0.02 (faster), mana by turn 4 +0.0, dead in hand 0% → 0%. In: EDHREC 32%, synergy +0.03. Out: not on EDHREC's page. Bracket unchanged. |

## Before and after

Each package against the current deck. Average win turn change: binder only -0.18 turns (standard error 0.02, faster); with buying -0.27 turns (standard error 0.02, faster).

| Metric | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Opening 7 is a keep | 72% | 74% | 74% |
| Land drop hit on turn 4 | 74% | 75% | 76% |
| Missing a color, turn 3 | 18% | 13% | 12% |
| Mana available, turn 4 / turn 6 | 4.1 / 6.2 | 4.2 / 6.4 | 4.3 / 6.6 |
| Commander cast (median) | 4 | 4 | 4 |
| Dead cards in hand at turn 6 | 0.76 | 0.63 | 0.58 |
| Landfall engine online (median, reached) | 7 (86%) | 7 (86%) | 7 (86%) |
| Team pump online (median, reached) | 6 (92%) | 6 (92%) | 6 (92%) |
| Win (median, reached by turn 12) | 10 (93%) | 10 (95%) | 10 (96%) |
| Average win turn (no win counts as 13) | 10.05 | 9.87 | 9.78 |
| Win, commander removed (median, reached) | 11 (82%) | 11 (87%) | 10 (89%) |
| Win, wipe (median, reached) | 12 (72%) | 12 (75%) | 11 (77%) |
| Rules bracket | 4 (4 Game Changers, 0 two-card combos) | 4 (4 Game Changers, 0 two-card combos) | 4 (4 Game Changers, 0 two-card combos) |
| Cost | $0 | $0.00 | $9.52 |

**Roles** (EDHREC average in parentheses):

| Role | Current | Binder only | With buying |
| --- | --- | --- | --- |
| Card draw (7) | 5 | 5 | 5 |
| Counterspells (4) | 3 | 3 | 3 |

## Every swap tested

Each swap alone against the current deck, on the same shuffles. Win turn change is the average change in the turn the deck wins (negative is faster).

| Out | In | Source | Win turn change | Result | Chosen |
| --- | --- | --- | --- | --- | --- |
| Crossroads Village | Breeding Pool | Cactuar Binder | -0.11 ± 0.02 | faster | binder only, with buying |
| Crossroads Village | Rejuvenating Springs | buy $4.31 | -0.11 ± 0.02 | faster |  |
| Crossroads Village | Dreamroot Cascade | Bulk (Avatar red box) | -0.10 ± 0.02 | faster |  |
| Crossroads Village | Hallowed Fountain | Cactuar Binder | -0.10 ± 0.02 | faster |  |
| Crossroads Village | Chocobo Camp | buy $7.88 | -0.08 ± 0.02 | faster |  |
| Myriad Landscape | Breeding Pool | Cactuar Binder | -0.07 ± 0.02 | faster |  |
| Crossroads Village | Fabled Passage | buy $1.12 | -0.07 ± 0.02 | faster |  |
| Myriad Landscape | Rejuvenating Springs | buy $4.31 | -0.07 ± 0.02 | faster | with buying |
| Myriad Landscape | Dreamroot Cascade | Bulk (Avatar red box) | -0.07 ± 0.02 | faster | binder only |
| Forest | Simic Growth Chamber | buy $0.35 | -0.07 ± 0.02 | faster | with buying |
| Myriad Landscape | Hallowed Fountain | Cactuar Binder | -0.05 ± 0.02 | faster |  |
| Myriad Landscape | Fabled Passage | buy $1.12 | -0.05 ± 0.02 | faster |  |
| Myriad Landscape | Chocobo Camp | buy $7.88 | -0.04 ± 0.02 | faster |  |
| Thornwood Falls | Breeding Pool | Cactuar Binder | -0.02 ± 0.01 | faster |  |
| Thornwood Falls | Rejuvenating Springs | buy $4.31 | -0.02 ± 0.01 | faster |  |
| Forest | Bountiful Promenade | buy $4.86 | -0.02 ± 0.01 | faster | with buying |
| Forest | Breeding Pool | Cactuar Binder | -0.02 ± 0.01 | faster |  |
| Guadosalam, Farplane Gateway | Breeding Pool | Cactuar Binder | -0.02 ± 0.01 | faster |  |
| Thornwood Falls | Dreamroot Cascade | Bulk (Avatar red box) | -0.02 ± 0.01 | faster | with buying |
| Forest | Rejuvenating Springs | buy $4.31 | -0.02 ± 0.01 | faster |  |
| Seedborn Muse | Ledger Shredder | buy $9.79 | -0.01 ± 0.01 | faster |  |
| Guadosalam, Farplane Gateway | Rejuvenating Springs | buy $4.31 | -0.01 ± 0.01 | faster |  |
| Guadosalam, Farplane Gateway | Dreamroot Cascade | Bulk (Avatar red box) | -0.01 ± 0.01 | faster |  |
| Forest | Dreamroot Cascade | Bulk (Avatar red box) | -0.01 ± 0.01 | no change |  |
| Skycloud Expanse | Breeding Pool | Cactuar Binder | -0.01 ± 0.01 | no change |  |
| Skycloud Expanse | Rejuvenating Springs | buy $4.31 | -0.01 ± 0.01 | no change |  |
| Plains | Hallowed Fountain | Cactuar Binder | -0.01 ± 0.01 | no change | binder only |
| Guadosalam, Farplane Gateway | Hallowed Fountain | Cactuar Binder | -0.01 ± 0.01 | no change |  |
| Skycloud Expanse | Dreamroot Cascade | Bulk (Avatar red box) | -0.00 ± 0.01 | no change |  |
| Skycloud Expanse | Hallowed Fountain | Cactuar Binder | -0.00 ± 0.00 | no change |  |
| Forest | Balamb Garden, SeeD Academy // Balamb Garden, Airborne | Final Fantasy (FIN) Binder | +0.00 ± 0.01 | no change | binder only |
| Thornwood Falls | Hallowed Fountain | Cactuar Binder | +0.00 ± 0.01 | no change |  |
| Forest | Fabled Passage | buy $1.12 | +0.01 ± 0.02 | no change |  |
| Seedborn Muse | Swan Song | buy $8.70 | +0.01 ± 0.01 | slower |  |
| Guadosalam, Farplane Gateway | Chocobo Camp | buy $7.88 | +0.01 ± 0.01 | slower |  |
| Seedborn Muse | The Goose Mother | buy $0.31 | +0.01 ± 0.01 | slower |  |
| Thornwood Falls | Chocobo Camp | buy $7.88 | +0.01 ± 0.01 | slower |  |
| Forest | Chocobo Camp | buy $7.88 | +0.01 ± 0.01 | slower |  |
| Forest | Adventurer's Inn | Final Fantasy (FIN) Bulk | +0.02 ± 0.01 | slower |  |
| Guadosalam, Farplane Gateway | Fabled Passage | buy $1.12 | +0.02 ± 0.02 | no change |  |
| Skycloud Expanse | Fabled Passage | buy $1.12 | +0.03 ± 0.02 | slower |  |
| Skycloud Expanse | Chocobo Camp | buy $7.88 | +0.03 ± 0.01 | slower |  |
| Thornwood Falls | Fabled Passage | buy $1.12 | +0.03 ± 0.02 | slower |  |

## Cut candidates

Inclusion under 5% and synergy at or below +0.00, or not on EDHREC's page. Cards the plan file protects or names as goal pieces are never cut (12 in this deck).

- Seedborn Muse: not on EDHREC's page; role none; dead in hand 4%
- Crossroads Village: not on EDHREC's page; role Lands; dead in hand 0%
- Guadosalam, Farplane Gateway: not on EDHREC's page; role Lands; dead in hand 0%
- Myriad Landscape: not on EDHREC's page; role Lands; dead in hand 0%
- Skycloud Expanse: not on EDHREC's page; role Lands; dead in hand 0%
- Thornwood Falls: not on EDHREC's page; role Lands; dead in hand 0%

Short roles (below the EDHREC average): Card draw (5, EDHREC average 7), Counterspells (3, EDHREC average 4).

## Import list: binder only

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Choco, Seeker of Paradise
1 Empyrean Eagle
1 Favorable Winds
1 Gwaihir the Windlord
1 Kangee, Sky Warden
1 Soulcatchers' Aerie
1 Chocobo Racetrack
1 Mockingbird
1 Tawnos, the Toymaker
1 Plumecreed Mentor
1 Ambrosia Whiteheart
1 Bartz and Boko
1 Hermes, Overseer of Elpis
1 Sazh Katzroy
1 Summon: Choco/Mog
1 Summon: Fat Chocobo
1 Traveling Chocobo
1 Airborne Aid
1 Kastral, the Windcrested
1 Tatyova, Benthic Druid
1 Winged Portent
1 Ride the Shoopuf
1 Sidequest: Raise a Chocobo // Black Chocobo
1 Adarkar Wastes
1 Azorius Chancery
1 Canopy Vista
1 Command Tower
1 Breeding Pool
1 Evolving Wilds
1 Exotic Orchard
1 Flooded Grove
4 Forest
1 Balamb Garden, SeeD Academy // Balamb Garden, Airborne
1 Gavony Township
1 Glacial Fortress
1 Guadosalam, Farplane Gateway
1 Hinterland Harbor
3 Island
1 Dreamroot Cascade
1 Path of Ancestry
3 Plains
1 Hallowed Fountain
1 Prairie Stream
1 Reliquary Tower
1 Restless Anchorage
1 Seaside Citadel
1 Skycloud Expanse
1 Sunpetal Grove
1 Terramorphic Expanse
1 Thornwood Falls
1 Temple Garden
1 Zanarkand, Ancient Metropolis // Lasting Fayth
1 Emeria Angel
1 Sazh's Chocobo
1 Healer's Hawk
1 Esior, Wardwing Familiar
1 Heroic Intervention
1 Perch Protection
1 Plumecreed Escort
1 Swiftfoot Boots
1 Arcane Signet
1 Birds of Paradise
1 Crop Rotation
1 Cultivate
1 Farseek
1 Gilded Goose
1 Herald's Horn
1 Kodama's Reach
1 Mirari's Wake
1 Patchwork Banner
1 Rampant Growth
1 Seedborn Muse
1 Sol Ring
1 Spelunking
1 Thought Vessel
1 Warden of Evos Isle
1 Watcher of the Spheres
1 Jackdaw Savior
1 Austere Command
1 Beast Within
1 Counterspell
1 Cyclonic Rift
1 Dazzling Denial
1 Judge's Familiar
1 Path to Exile
1 Swords to Plowshares
1 Chocobo Kick
1 Gysahl Greens
1 Aven Mindcensor
1 Felidar Retreat
1 Flurry of Wings
1 Murmuration
1 Worldly Tutor
```

## Import list: with buying

100 cards including the commander. Paste into Archidekt or Moxfield.

```
1 Choco, Seeker of Paradise
1 Empyrean Eagle
1 Favorable Winds
1 Gwaihir the Windlord
1 Kangee, Sky Warden
1 Soulcatchers' Aerie
1 Chocobo Racetrack
1 Mockingbird
1 Tawnos, the Toymaker
1 Plumecreed Mentor
1 Ambrosia Whiteheart
1 Bartz and Boko
1 Hermes, Overseer of Elpis
1 Sazh Katzroy
1 Summon: Choco/Mog
1 Summon: Fat Chocobo
1 Traveling Chocobo
1 Airborne Aid
1 Kastral, the Windcrested
1 Tatyova, Benthic Druid
1 Winged Portent
1 Ride the Shoopuf
1 Sidequest: Raise a Chocobo // Black Chocobo
1 Adarkar Wastes
1 Azorius Chancery
1 Canopy Vista
1 Command Tower
1 Breeding Pool
1 Evolving Wilds
1 Exotic Orchard
1 Flooded Grove
3 Forest
1 Simic Growth Chamber
1 Bountiful Promenade
1 Gavony Township
1 Glacial Fortress
1 Guadosalam, Farplane Gateway
1 Hinterland Harbor
3 Island
1 Rejuvenating Springs
1 Path of Ancestry
4 Plains
1 Prairie Stream
1 Reliquary Tower
1 Restless Anchorage
1 Seaside Citadel
1 Skycloud Expanse
1 Sunpetal Grove
1 Terramorphic Expanse
1 Dreamroot Cascade
1 Temple Garden
1 Zanarkand, Ancient Metropolis // Lasting Fayth
1 Emeria Angel
1 Sazh's Chocobo
1 Healer's Hawk
1 Esior, Wardwing Familiar
1 Heroic Intervention
1 Perch Protection
1 Plumecreed Escort
1 Swiftfoot Boots
1 Arcane Signet
1 Birds of Paradise
1 Crop Rotation
1 Cultivate
1 Farseek
1 Gilded Goose
1 Herald's Horn
1 Kodama's Reach
1 Mirari's Wake
1 Patchwork Banner
1 Rampant Growth
1 Seedborn Muse
1 Sol Ring
1 Spelunking
1 Thought Vessel
1 Warden of Evos Isle
1 Watcher of the Spheres
1 Jackdaw Savior
1 Austere Command
1 Beast Within
1 Counterspell
1 Cyclonic Rift
1 Dazzling Denial
1 Judge's Familiar
1 Path to Exile
1 Swords to Plowshares
1 Chocobo Kick
1 Gysahl Greens
1 Aven Mindcensor
1 Felidar Retreat
1 Flurry of Wings
1 Murmuration
1 Worldly Tutor
```
