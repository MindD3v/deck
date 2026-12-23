# Thorin, King of Durin's Folk: build plan

Plan and research for a red-white Dwarf deck built mostly from my Hobbit cards, with **Thorin, King of Durin's Folk** as commander. No deck file yet; this page decides what goes into v1.

- **Date:** 2026-12-22. EDHREC data fetched today; prices from Scryfall (TCGplayer USD) as cached today; collection from the 2026-12-20 export.
- **Why Thorin:** of the commanders I checked, it combines the most popular Dwarf deck (10,125 EDHREC decks) with a heavy overlap with my free Hobbit cards (47 of them appear on its EDHREC page). Giott, King of the Dwarves and Thorin Oakenshield go in the 99. See [Commander choice](#commander-choice).
- **Not a three-color deck:** it doesn't count toward the [long-term goal](../long-term-goals.md). No three-color commander uses more than 16 of my Hobbit cards.
- **Earlier work:** [`hobbit-edh/`](../hobbit-edh/) holds the August 2026 Thorin Oakenshield and Giott lists and the Storied analysis. Their Dwarves, Equipment and Storied cards carry over.

## The commander

**Thorin, King of Durin's Folk** {3}{R}{W}, Legendary Creature — Dwarf Noble, 4/4 (The Hobbit Eternal, `HOC`). Free copy in Scenes (Binder).

> Whenever Thorin or another Dwarf you control enters, create a Treasure token.
> Other Dwarves you control get +1/+0 for each artifact token you control.

- **Ramp:** every Dwarf makes a Treasure, which fixes red-white's usual shortage of mana.
- **Payoff:** each artifact token (Treasure, Clue, Food, Servo, Blood) pumps every other Dwarf, so **holding Treasure is a damage plan**, not only ramp.
- **What it wants:** a high Dwarf count, extra artifact tokens, token doublers, and a way to push damage through (trample, evasion, extra combats).
- **Weak spots:** five mana; no protection or card draw of its own. The pump only hits *other* Dwarves, and spending Treasure shrinks the team.

## EDHREC findings

[EDHREC commander page](https://edhrec.com/commanders/thorin-king-of-durins-folk) · [average deck](https://edhrec.com/average-decks/thorin-king-of-durins-folk)

| Measure | Value |
| --- | --- |
| Decks | 10,125 (rank 263 of all commanders) |
| Salt | 0.27 (low) |
| Top themes | Equipment (676), Dwarves (578), Tokens (380), Treasure (307), Historic (273), Legends (222), Artifacts (216) |
| Average deck shape | 30 creatures, 13 instants/sorceries, 15 artifacts, 5 enchantments, 36 lands (11 Mountain, 9 Plains, 16 nonbasic) |
| Average deck sets | 39 of its 81 distinct cards are from The Hobbit (`HOB` 33, `HOC` 6); 14 more from The Lord of the Rings (`LTR`, `LTC`) |
| Game Changers on the page | Smothering Tithe 29%, The One Ring 17%, Teferi's Protection 11%, Enlightened Tutor 8%, Jeska's Will 8%, Mox Amber 7%, Ancient Tomb 7% |

**What the data says about the build**

- **The Hobbit Company is the core.** The top 10 cards are all Hobbit Dwarves at 81–93% inclusion: Fíli the Pathfinder, Thorin Oakenshield, Kíli the Resourceful, Bifur, Melodic Rider, Dáin's Company, Fíli and Kíli, Joyous, Dáin, Lord of the Iron Hills, Bofur, Reliable Guardian, Glóin the Mighty, Dáin Ironfoot.
- **Treasure and token support** with the highest lift: Dáin of the Ancient Halls, There and Back Again, Xorn (extra Treasure), Rain of Riches, Smaug the Magnificent, The Misty Mountains Cold, Dragon-Cursed Halls.
- **Equipment is the second engine:** Orcrist, Goblin-cleaver (78%), The Arkenstone (67%), The Reaver Cleaver, Diamond Pick-Axe, Dwarven Mattock, Bearded Axe, Bloodforged Battle-Axe, Long-Lost Lances, Mithril Coat, Dwarven Shortsword. Many Dwarves care about Equipment (Dwalin, Iron Hills Blacksmith, Ori, Plate Stacker).
- **Lands:** The Lonely Mountain (83%), Mines of Moria (61%), Path of Ancestry (57%), Iron Hills (51%), Dwarven Mine (49%), Minas Tirith, Treasure Vault, Rogue's Passage.
- **Interaction is thin and generic:** Swords to Plowshares (70%), Path to Exile (61%), Blasphemous Act (48%), Boros Charm (41%), Vandalblast. The synergy for these is near zero; they're just good cards.
- **Most decks skip Game Changers.** The most common one, Smothering Tithe, is in fewer than a third of decks.

## How people build it

**EDHREC budget build** ([Budget Thorin, King of Durin's Folk: a $35 Dwarf deck](https://edhrec.com/articles/budget-thorin-king-of-durins-folk-a-35-dwarf-deck), Tyler Bucks, July 28, 2026). Bracket 2, about $35 for the 99.

- **Plan:** flood the board with Dwarves and Treasure, *hold* Treasure to hit harder instead of spending it, and close with overrun and trample effects.
- **Finishers:** Overwhelming Victory, Brass's Bounty (cast before combat), Heroic Charge, Lorehold Charm.
- **Packages:** the Seven Dwarves (seven copies), Giott, Depala, Pilot Exemplar, Glóin, Dwarf Emissary; Treasure from Hit the Mother Lode, Big Score, Inspired Tinkering, Brass's Bounty; Replicating Ring and Diamond Pick-Axe as artifact-token ramp.
- **Structure:** about 33 creatures, 36 lands (12 Mountain, 6 Plains, 18 nonbasic).

**MTG Rocks review** ([New Treasure-making legend is the ultimate Dwarf commander](https://mtgrocks.com/mtg-thorin-king-of-durins-folk/), Zachary Fink, August 13, 2026).

- **Plan:** Thorin is both value engine and payoff; reward holding Treasure.
- **Highlights:** token doublers (Anointed Procession, Xorn), Magda, Brazen Outlaw for more Treasure, Ghostway as protection that re-triggers Dwarf entries, Professional Face-Breaker, Rain of Riches, Craterclaw Colossus, Academy Manufactor and Hellkite Tyrant as artifact payoffs.
- **The Hobbit Dwarves named:** Bifur, Thorin, Company's Leader, Balin, Fíli the Pathfinder, An Unexpected Party, Fíli and Kíli, Joyous, Glóin the Mighty.

**Set rankings.** Draftsim calls it the set's [premier Dwarf commander](https://draftsim.com/mtg-the-hobbit-commanders/).

**EDHREC average-deck variants** show the same core pushed in different directions: [budget Equipment](https://edhrec.com/average-decks/thorin-king-of-durins-folk/equipment/budget), [budget tokens](https://edhrec.com/average-decks/thorin-king-of-durins-folk/tokens/budget), [combo](https://edhrec.com/average-decks/thorin-king-of-durins-folk/combo) (Big Score, Bilbo's Gambit), [cEDH](https://edhrec.com/average-decks/thorin-king-of-durins-folk/cedh) (Xorn, Óin the Brave, Thorin, Mountain-king, Enlightened Tutor, Orim's Chant).

**Common threads across sources**

1. As many Dwarves as possible (about 25 or more), led by the Hobbit Company.
2. Extra artifact tokens and doublers (Xorn, Academy Manufactor, Anointed Procession, Replicating Ring) so Thorin's pump grows faster.
3. Hold Treasure for the pump; spend it only for a big turn.
4. Equipment as the second plan and for evasion (Orcrist, Mithril Coat, The Reaver Cleaver).
5. Finish with trample or overrun (Overwhelming Victory, Heroic Charge, Rogue's Passage).
6. 36 lands, with Dwarf and typal lands (The Lonely Mountain, Path of Ancestry, Dwarven Mine, Iron Hills).

## My collection against the average deck

The average deck has 81 distinct cards (99 with basics).

| Status | Cards | Cost to buy |
| --- | --- | --- |
| Free in my binders | **41** (39 cards plus Mountain and Plains) | $0 |
| Only copies are sleeved in other decks or precons | 12 | $20.97 for new copies |
| Not owned | 28 | $251.67 |
| of which $3 or less | 13 | $13.83 |
| of which over $3 | 15 | $237.84 (six cards are $194.60) |

Card by card (Owned: *binder* is free; *sleeved* names where my copies are; price shown only for cards I'd need to buy):

### Average deck

#### Creatures (30)

| Card | Qty | Inclusion | Set | Owned | Price |
| --- | --- | --- | --- | --- | --- |
| Fíli the Pathfinder | 1 | 93% | HOB | binder |  |
| Thorin Oakenshield | 1 | 92% | HOB | binder |  |
| Kíli the Resourceful | 1 | 90% | HOB | binder |  |
| Bifur, Melodic Rider | 1 | 90% | HOB | binder |  |
| Dáin's Company | 1 | 88% | HOB | not owned | $0.31 |
| Fíli and Kíli, Joyous | 1 | 87% | HOC | binder |  |
| Dáin, Lord of the Iron Hills | 1 | 85% | HOB | binder |  |
| Bofur, Reliable Guardian | 1 | 83% | HOB | binder |  |
| Glóin the Mighty | 1 | 81% | HOB | binder |  |
| Dáin Ironfoot | 1 | 81% | PMEI | binder |  |
| Glóin, Dwarf Emissary | 1 | 77% | LTR | not owned | $1.42 |
| Balin, Loremaster | 1 | 77% | HOB | binder |  |
| Magda, Brazen Outlaw | 1 | 76% | KHM | not owned | $6.11 |
| Dwalin, Weaponmaster | 1 | 75% | HOB | binder |  |
| Dori, Bearer of Friends | 1 | 73% | HOB | binder |  |
| Ori, Plate Stacker | 1 | 70% | HOC | binder |  |
| Thorin, Mountain-king | 1 | 69% | HOB | not owned | $2.19 |
| Gimli of the Glittering Caves | 1 | 69% | LTC | sleeved: Riders of Rohan | $6.36 |
| Iron Hills Blacksmith | 1 | 66% | HOB | binder |  |
| Óin the Brave | 1 | 59% | HOB | binder |  |
| Smaug the Magnificent | 1 | 58% | HOB | binder |  |
| Dáin of the Ancient Halls | 1 | 52% | HOC | not owned | $38.03 |
| Nori, Teller of Tales | 1 | 52% | HOB | binder |  |
| Thorin, Company's Leader | 1 | 50% | HOC | not owned | $18.74 |
| Giott, King of the Dwarves | 1 | 50% | FIN | binder |  |
| Bombur, Gentle Dreamer | 1 | 44% | HOB | binder |  |
| Dwarven Mauler | 1 | 42% | HOB | binder |  |
| Bruenor Battlehammer | 1 | 42% | AFR | not owned | $1.48 |
| Dwarven Recruiter | 1 | 40% | ODY | not owned | $5.22 |
| Academy Manufactor | 1 | 40% | BLC | sleeved: Food and fellowship v2 | $8.62 |

#### Instants, sorceries and adventures (13)

| Card | Qty | Inclusion | Set | Owned | Price |
| --- | --- | --- | --- | --- | --- |
| An Unexpected Party | 1 | 79% | HOB | not owned | $0.34 |
| Swords to Plowshares | 1 | 70% | TDC | sleeved: Aang, master of elements v3, Choco Budget… | $1.54 |
| The Arkenstone | 1 | 67% | HOB | binder |  |
| Path to Exile | 1 | 61% | LTC | binder |  |
| Blasphemous Act | 1 | 48% | LTC | sleeved: The Hosts of Mordor, Uncle Iroh (budget-storm) v4 | $1.22 |
| Boros Charm | 1 | 41% | FDN | not owned | — |
| Bilbo's Gambit | 1 | 39% | HOB | not owned | $1.14 |
| Big Score | 1 | 37% | FIC | binder |  |
| Vow to Erebor | 1 | 29% | HOB | binder |  |
| Thorin's Last Stand | 1 | 29% | HOB | binder |  |
| Reprieve | 1 | 25% | LTR | binder |  |
| Seize the Spoils | 1 | 24% | SOS | not owned | $0.23 |
| Vandalblast | 1 | 18% | FIC | sleeved: Limit Break | $1.25 |

#### Artifacts (15)

| Card | Qty | Inclusion | Set | Owned | Price |
| --- | --- | --- | --- | --- | --- |
| Sol Ring | 1 | 89% | SLD | binder |  |
| Arcane Signet | 1 | 80% | SLD | binder |  |
| Orcrist, Goblin-cleaver | 1 | 78% | HOB | not owned | $7.91 |
| The Reaver Cleaver | 1 | 52% | DMC | not owned | $21.14 |
| Diamond Pick-Axe | 1 | 52% | LCI | not owned | $1.96 |
| Dwarven Mattock | 1 | 46% | HOB | binder |  |
| Talisman of Conviction | 1 | 43% | LTC | sleeved: Revival Trance, Riders of Rohan | $0.38 |
| Bearded Axe | 1 | 41% | KHM | not owned | $3.51 |
| Lightning Greaves | 1 | 41% | SLD | binder |  |
| Bloodforged Battle-Axe | 1 | 40% | MOC | not owned | $3.84 |
| Long-Lost Lances | 1 | 38% | HOC | binder |  |
| Mithril Coat | 1 | 38% | LTR | not owned | $22.82 |
| Dwarven Shortsword | 1 | 37% | HOB | binder |  |
| Herald's Horn | 1 | 36% | FIC | sleeved: Choco Budget, Riders of Rohan | — |
| Sting, Bilbo's Sword | 1 | 35% | HOB | not owned | $0.37 |

#### Enchantments (5)

| Card | Qty | Inclusion | Set | Owned | Price |
| --- | --- | --- | --- | --- | --- |
| The Misty Mountains Cold | 1 | 57% | HOB | binder |  |
| Gleaming Splendor | 1 | 52% | HOB | not owned | $34.12 |
| There and Back Again | 1 | 31% | LTR | not owned | $4.59 |
| Smothering Tithe | 1 | 29% | CMM | not owned | $59.75 |
| Rain of Riches | 1 | 24% | OTC | not owned | $5.38 |

#### Lands (36)

| Card | Qty | Inclusion | Set | Owned | Price |
| --- | --- | --- | --- | --- | --- |
| Mountain | 11 | 99% | HOB | binder |  |
| Plains | 9 | 99% | HOB | binder |  |
| Command Tower | 1 | 84% | FIC | binder |  |
| The Lonely Mountain | 1 | 83% | HOB | not owned | $0.59 |
| Clifftop Retreat | 1 | 72% | LTC | sleeved: Limit Break, Revival Trance… | $0.40 |
| Mines of Moria | 1 | 61% | LTR | binder |  |
| Battlefield Forge | 1 | 58% | LTC | sleeved: Limit Break, Revival Trance… | $0.34 |
| Path of Ancestry | 1 | 57% | PIP | sleeved: Aang, master of elements v3, Choco Budget… | $0.24 |
| Iron Hills | 1 | 51% | HOB | binder |  |
| Sundown Pass | 1 | 50% | SOS | not owned | $2.96 |
| Dwarven Mine | 1 | 49% | ELD | not owned | $0.55 |
| Dragon-Cursed Halls | 1 | 47% | HOC | binder |  |
| Furycalm Snarl | 1 | 45% | LTC | sleeved: Limit Break, Revival Trance… | $0.33 |
| Sacred Foundry | 1 | 44% | RVR | binder |  |
| Rugged Prairie | 1 | 41% | FIC | sleeved: Limit Break, Revival Trance | $0.29 |
| Minas Tirith | 1 | 40% | LTR | not owned | $6.68 |
| Radiant Summit | 1 | 39% | FRC | not owned | $0.29 |
| Rogue's Passage | 1 | 38% | LTC | binder |  |

**Collection lag:** the 2026-12-20 export still lists the old binder names ("Food and fellowship v2", "Choco Budget", "Scions and spellcraft v5"). Separately, **Tataru Taru** shows a free binder copy, but that copy went into Y'shtola v6 on 2026-12-21, so it's left out below.

## Recommendations

### 1. Start from the free core (39 cards plus basics)

Every Hobbit Dwarf in the average deck is free except Dáin's Company, Thorin, Mountain-king, Dáin of the Ancient Halls and Thorin, Company's Leader. Free and in the average deck:

- **Dwarves:** Fíli the Pathfinder, Thorin Oakenshield, Kíli the Resourceful, Bifur, Melodic Rider, Fíli and Kíli, Joyous, Dáin, Lord of the Iron Hills, Bofur, Reliable Guardian, Glóin the Mighty, Dáin Ironfoot, Balin, Loremaster, Dwalin, Weaponmaster, Dori, Bearer of Friends, Ori, Plate Stacker, Iron Hills Blacksmith, Óin the Brave, Nori, Teller of Tales, Giott, King of the Dwarves, Bombur, Gentle Dreamer, Dwarven Mauler.
- **Other creatures:** Smaug the Magnificent.
- **Spells:** The Arkenstone, Path to Exile, Big Score, Vow to Erebor, Thorin's Last Stand, Reprieve.
- **Artifacts:** Sol Ring, Arcane Signet, Dwarven Mattock, Lightning Greaves, Long-Lost Lances, Dwarven Shortsword.
- **Enchantments:** The Misty Mountains Cold.
- **Lands:** Command Tower, Mines of Moria, Iron Hills, Dragon-Cursed Halls, Sacred Foundry, Rogue's Passage, plus Mountains and Plains.

### 2. Free upgrades: on Thorin's EDHREC page, in my binders, not in the average deck

| Card | Inclusion | Why |
| --- | --- | --- |
| Ori, Keeper of Songs | 34% | Hobbit Dwarf |
| Xorn | 33% | Extra Treasure every time; high lift |
| Swiftfoot Boots | 31% | Protects Thorin |
| Gimli, Counter of Kills | 29% | Dwarf |
| Iron Hills Stalwart | 26% | Hobbit Dwarf |
| Forge Anew | 22% | Equipment support |
| Thrór's Map | 22% | Hobbit artifact |
| The Eagles Are Coming! | 18% | Hobbit instant |
| Flowering of the White Tree | 17% | Anthem |
| Colossus Hammer | 17% | Equipment |
| Celebrate the Mountain-king | 16% | Hobbit enchantment |
| Unbreakable Formation | 16% | Team protection |
| Last Light of Durin's Day | 15% | Hobbit enchantment |
| Dwarven Provisioner, Troop of Ponies, Hobbit Hole, The Black Arrow, Burn, Burn, Tree and Fern, The Mountain-king's Return, Key to the Side-Door | 8–12% | Hobbit filler if slots are open |

With the 39 free average-deck cards and these, a **binder-only list of about 60 nonbasic cards plus basics** is possible before buying anything, and more than half of it is from The Hobbit.

### 3. Cheap buys: $13.83 for 13 cards at $3 or less

All in the average deck, most at high inclusion:

| Card | Inclusion | Price |
| --- | --- | --- |
| Dáin's Company | 88% | $0.31 |
| The Lonely Mountain | 83% | $0.59 |
| An Unexpected Party | 79% | $0.34 |
| Glóin, Dwarf Emissary | 77% | $1.42 |
| Thorin, Mountain-king | 69% | $2.19 |
| Diamond Pick-Axe | 52% | $1.96 |
| Sundown Pass | 50% | $2.96 |
| Dwarven Mine | 49% | $0.55 |
| Bruenor Battlehammer | 42% | $1.48 |
| Bilbo's Gambit | 39% | $1.14 |
| Radiant Summit | 39% | $0.29 |
| Sting, Bilbo's Sword | 35% | $0.37 |
| Seize the Spoils | 24% | $0.23 |

Also cheap and on the page but not in the average deck: Treasure Vault (35%, $1.83), Hammers of Moradin (34%, $0.52), Goldvein Pick (31%, $0.27), Sram, Senior Edificer (30%, $1.74), Boros Signet (26%, $0.78), Settle the Wreckage (25%, $0.45), Unexpected Windfall (24%, $2.06).

### 4. Cards that are sleeved elsewhere: buy copies, don't pull them

Swords to Plowshares, Blasphemous Act, Vandalblast, Talisman of Conviction, the dual lands (Clifftop Retreat, Battlefield Forge, Furycalm Snarl, Rugged Prairie, Path of Ancestry), Herald's Horn, Gimli of the Glittering Caves and Academy Manufactor. Most sit in precons, which stay intact. New copies cost **$20.97** (Academy Manufactor $8.62 and Gimli $6.36 are most of it).

### 5. Expensive cards: decide one by one

| Card | Inclusion | Price | Note |
| --- | --- | --- | --- |
| Smothering Tithe | 29% | $59.75 | Game Changer; skip for a Bracket 3 deck |
| Dáin of the Ancient Halls | 52% | $38.03 | Highest lift on the page |
| Gleaming Splendor | 52% | $34.12 | |
| Mithril Coat | 38% | $22.82 | Protection for Thorin |
| The Reaver Cleaver | 52% | $21.14 | Treasure on combat damage |
| Thorin, Company's Leader | 50% | $18.74 | |
| Orcrist, Goblin-cleaver | 78% | $7.91 | High inclusion; worth it before the others |
| Minas Tirith, Magda, Brazen Outlaw, Rain of Riches, Dwarven Recruiter, There and Back Again, Bloodforged Battle-Axe, Bearded Axe | 24–76% | $3.51–$6.68 each | Magda (76%) first |

The goldfish and `propose_swaps.py` can say which of these are worth buying once a v1 list exists.

### 6. Targets for v1

- **Bracket 3, no Game Changers.** No two-card combos on purpose; check the scorecard's "combos one card away" before adding any card.
- **36 lands:** about 11 Mountain and 9 Plains, plus Command Tower, Iron Hills, Mines of Moria, Dragon-Cursed Halls, Sacred Foundry, Rogue's Passage and the cheap Dwarf lands.
- **About 30 creatures**, at least 25 of them Dwarves (Thorin's Treasure and pump only count Dwarves).
- **Ramp:** Sol Ring, Arcane Signet, Big Score plus Thorin's own Treasure; add Diamond Pick-Axe and a Talisman.
- **Removal:** at least 6 (Path to Exile and Swords to Plowshares, Blasphemous Act, Vandalblast, Seize the Spoils, the Hobbit removal).
- **Protection:** Lightning Greaves, Swiftfoot Boots, Unbreakable Formation, Reprieve.
- **Finishers:** a trample or overrun effect (Rogue's Passage, The Misty Mountains Cold, Bilbo's Gambit), plus Xorn for more tokens.

## Commander choice

| Commander | Colors | EDHREC decks | My Hobbit cards on its page | Role in this deck |
| --- | --- | --- | --- | --- |
| **Thorin, King of Durin's Folk** | R W | 10,125 | 47 | Commander: Treasure ramp and team pump |
| Giott, King of the Dwarves | R W | 1,105 | 34 | 99: loots on every Dwarf and Equipment |
| Thorin Oakenshield | R W | 1,419 | 59 | 99: ward {1} for the board once Storied |
| Thranduil, the Elvenking | Sultai | 13,566 | 16 | Not this deck: few Hobbit cards, not owned |
| Sauron, the Dark Lord | Grixis | 43,503 | 13 | Not this deck: few Hobbit cards, not owned |

Giott and Thorin Oakenshield are both in the average deck (50% and 92%), so nothing is lost by choosing Thorin, King of Durin's Folk.

## Plan

1. **Draft v1** (done 2026-12-22: [thorin-king-of-durins-folk-v1.md](thorin-king-of-durins-folk-v1/thorin-king-of-durins-folk-v1.md), with plan file, scorecard and goldfish) in `thorin-king-of-durins-folk-v1/thorin-king-of-durins-folk-v1.md`, using the repo's deck format (Commander, Card Table, Import list of 100). Start from the free core and free upgrades; mark each card's source (binder name).
2. **Write a plan file** `thorin-king-of-durins-folk-v1-plan.json` for the goldfish: a damage goal (attack with everything), Treasure on Dwarf entry, the +1/+0 pump per artifact token, `interaction: hold`.
3. **Score it:** `deck_scorecard.py` (bracket, roles, mana) and `goldfish.py`.
4. **Compare** against the August Giott list (`hobbit-edh/giott-king-of-the-dwarves.md`) on the same seed.
5. **Swaps:** `propose_swaps.py --source any --max-price 10` to test the cheap buys against binder cards.
6. **Decide what to buy:** the cheap list first, then expensive cards only where the goldfish or EDHREC clearly favors them.
7. **When sleeved:** export from ManaBox to `manabox/`, add the binder name to `decks.json` as tracked, and update `README.md`.

## Open questions

- Bracket target: 3 with no Game Changers (assumed here), or allow one or two?
- Budget for buying: the $13.83 cheap list only, or some of the expensive cards?
- Cards sleeved in my other decks or precons: always buy new copies (assumed), or move some?
- Keep `hobbit-edh/` as history, or archive it once v1 exists?

## Sources

- EDHREC: [Thorin, King of Durin's Folk commander page](https://edhrec.com/commanders/thorin-king-of-durins-folk) and [average deck](https://edhrec.com/average-decks/thorin-king-of-durins-folk), fetched 2026-12-22.
- EDHREC: [Budget Thorin, King of Durin's Folk: a $35 Dwarf deck](https://edhrec.com/articles/budget-thorin-king-of-durins-folk-a-35-dwarf-deck) (July 28, 2026).
- MTG Rocks: [New Treasure-making legend is the ultimate Dwarf commander](https://mtgrocks.com/mtg-thorin-king-of-durins-folk/) (August 13, 2026).
- Draftsim: [The best commanders from The Hobbit](https://draftsim.com/mtg-the-hobbit-commanders/).
- EDHREC average-deck variants: [budget Equipment](https://edhrec.com/average-decks/thorin-king-of-durins-folk/equipment/budget), [budget tokens](https://edhrec.com/average-decks/thorin-king-of-durins-folk/tokens/budget), [combo](https://edhrec.com/average-decks/thorin-king-of-durins-folk/combo), [cEDH](https://edhrec.com/average-decks/thorin-king-of-durins-folk/cedh).
- Scryfall card data and prices (`scryfall_cache.json`); my collection (`ManaBox_Collection.csv`, 2026-12-20 export).
