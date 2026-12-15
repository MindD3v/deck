# Thorin Oakenshield — Storied Boros Dwarves (Bracket 3)

Companion to [`mechanics-analysis.md`](mechanics-analysis.md) and [`commander-choice.md`](commander-choice.md). Built against the go-wide kindred targets in [`deck-analysis/deck-analysis-boros-equipment-kindred.md`](../deck-analysis/deck-analysis-boros-equipment-kindred.md). Full critique: [`thorin-oakenshield-storied-analysis.md`](thorin-oakenshield-storied-analysis.md).

## Intent

**Primary plan:** go-wide Dwarf aggro with a legends / **Storied** core. Turn on enduring story early with artifacts, legends, and Sagas, then cash the Company payoffs (`Fíli`, `Balin`, `Bifur`, ward from Thorin) while Equipment and hone (`Dwalin`, `Dáin Ironfoot`, buy `Bruenor`) push damage.

**Secondary plan:** Equipment as force multiplier and card flow (`Skullclamp`, `Buster Sword`, `Sword of Truth and Justice`, `Giott` looting), not pure Voltron.

**Pregame bracket statement:** Bracket **3** — **0 Game Changers**, no mass land denial, no early infinite combos. Tuned past precon with a 15-card buy list for mana, draw, duals, and attach efficiency.

**Ownership rule:** only `Binder Type = binder` counts as owned. Copies locked in other decks are treated as buys. Ordered Secret Lairs that have not landed in ManaBox yet are tracked on the buy list (or noted below) until the collection CSV is updated.

---

## Secret Lair orders (Marvelous Mathoms)

Ordered foil drops from [A Marvelous Mathoms Superdrop](https://magic.wizards.com/en/news/announcements/secret-lair-a-marvelous-mathom-superdrop) (Aug 2026), plus the spend promo Signet. Thorin is **Boros (R/W)** — blue and black cards are illegal in this commander's identity.

### 1. He Who Walks Unseen (Out of Sight foil)

Invisible-Bilbo art treatment. **All five cards are blue — none are legal in Thorin.**

| Card | Mana | What it does | Thorin? |
| --- | --- | --- | --- |
| Arcane Heist | {2}{U}{U} | Cast an instant/sorcery from an opponent's graveyard; Cipher | No — blue |
| Contentious Plan | {1}{U} | Proliferate, draw a card | No — blue |
| Curiosity | {U} | Aura: draw when enchanted creature damages an opponent | No — blue |
| Solve the Equation | {2}{U} | Tutor an instant or sorcery | No — blue |
| Windfall | {2}{U} | Everyone discards, then draws equal to the largest discard | No — blue |

**Verdict:** Theme/collection only for this deck. Strong pieces for a future blue wheel or Bilbo list.

### 2. Second Breakfast and Beyond

**Seven Food tokens** (Breakfast, Second Breakfast, Elevenses, Lunch, Afternoon Tea, Dinner, Supper). Not spells — only matter if the deck creates Food.

**Verdict:** No inclusion. This list does not make Food tokens. Keep for a Hobbit / Food / Halfling deck.

### 3. Smaug's Spoils — **the Thorin drop**

Five colorless artifacts (hoard theming). **All five are Boros-legal.**

| Card | Skin / notes | What it does | Thorin? |
| --- | --- | --- | --- |
| Sol Ring | Ring clawed by Smaug | {T}: Add {C}{C} | **Yes — staple.** Covers the buy-list Sol Ring |
| Lightning Greaves | Dwarven boots art | Equip {0}; haste and shroud | **Yes — already in the 100** (binder copy). Use the SL foil as the deck copy |
| Fellwar Stone | as **Erebor Heirloom** (Arkenstone art) | {T}: Add a color an opponent's land could produce | **Yes — in the 100** (replaces Boros Signet) |
| Thought Vessel | — | {T}: Add {C}; no maximum hand size | **Yes — install when it arrives** (see swaps below) |
| Liquimetal Torque | — | {T}: Add {C}; or make a nonland permanent an artifact until end of turn | **Yes — install when it arrives.** Does **not** double-count for Storied (one permanent = one enabler), but feeds artifact count / Abrade targets / metalcraft and is a rock |

**Verdict:** Best drop for this deck. Rocks + Greaves are exactly the mana/protection package we were buying.

### 4. Desolation

Heavy-metal B&W treatment. **All five cards are black — none are legal in Thorin.**

| Card | Mana | What it does | Thorin? |
| --- | --- | --- | --- |
| Defile | {B} | −1/−1 per Swamp you control | No — black |
| Diabolic Intent | {1}{B} | Sac a creature, tutor any card | No — black (also a Game Changer in many metas; still wrong colors) |
| Dread Return | {2}{B}{B} | Reanimate; flashback sac three creatures | No — black |
| Mirkwood Bats | {3}{B} | Flying; drain 1 whenever you create or sacrifice a token | No — black (would be spicy with tokens if colors allowed) |
| Read the Bones | {2}{B} | Scry 2, draw 2, lose 2 life | No — black |

**Verdict:** Collection / future Mardu or mono-black only.

### 5. Arcane Signet as "Heart of the Mountain" (promo)

Promo for hitting the Secret Lair spend threshold. Functionally **Arcane Signet**: {2}, {T}: Add one mana of any color in your commander's color identity. Art is the gemstone under Erebor (same mythic object as the Arkenstone / Erebor Heirloom skin).

**Verdict:** **Yes — staple.** Covers the buy-list Arcane Signet with on-theme art.

### Secret Lair → deck actions

| When the package lands | Action |
| --- | --- |
| Sol Ring (Smaug's Spoils) | Sleeve into the 100; remove from “still need to buy” mentally |
| Heart of the Mountain (Signet promo) | Sleeve as the deck's Arcane Signet |
| Lightning Greaves (Smaug's Spoils) | Replace the binder Greaves as the playing copy |
| Erebor Heirloom (Fellwar Stone) | Already listed in the 100 below (replaces Boros Signet) |
| Thought Vessel | Swap in for `Giant's Boulder` |
| Liquimetal Torque | Swap in for `Dwarven Castle Guard` |
| Food tokens / blue drop / black drop | Do not add to Thorin |

Until ManaBox shows these binder rows, Sol Ring, Arcane Signet, and Fellwar Stone remain on the buy list so `verify_deck.py` stays green.

---

## Packages

| Package | Role |
| --- | --- |
| **Storied Company** | All owned Storied Dwarves except Bombur (cut as the weakest payoff); Thorin in the command zone |
| **Dwarf bodies** | Token makers (`Fíli`, `Dáin Ironfoot`), looters (`Giott`, `Óin`), lords / beaters |
| **Equipment + attach** | Quality sticks + `Dwalin` / `Dwarven Mattock` / `Forge Anew` / buy `Bruenor` + `Sigarda's Aid` |
| **Card flow** | Buy `Skullclamp` + `Shared Animosity` pressure; `Giott`, `Balin`, `The Arkenstone`, `Cut a Deal`, `Big Score`, `Mirror of Galadriel` |
| **Mana** | Secret Lair rocks (`Sol Ring`, Heart of the Mountain Signet, `Fellwar Stone`) + dual buys; Hobbit lands (`Iron Hills`, `Mines of Moria`, `Hobbit Hole`, `Dragon-Cursed Halls`) |
| **Interaction** | Cheap removal, `Unbreakable Formation`, modal `Cleansing Nova` (not a blind wrath) |

---

## Decklist (100)

### Commander (1)

- Thorin Oakenshield

### Creatures (27)

- Adeline, Resplendent Cathar
- Balin, Loremaster
- Bifur, Melodic Rider
- Bofur, Reliable Guardian // Concerted Care
- Boromir, Warden of the Tower
- Bruenor Battlehammer *(buy)*
- Captain Lannery Storm
- Cloud, Midgar Mercenary
- Dori, Bearer of Friends
- Dwalin, Weaponmaster
- Dwarven Castle Guard — cut for `Liquimetal Torque` when Smaug's Spoils arrives
- Dwarven Mauler
- Dwarven Provisioner
- Dáin Ironfoot
- Dáin, Lord of the Iron Hills
- Fíli the Pathfinder
- Gimli, Counter of Kills
- Giott, King of the Dwarves
- Glóin the Mighty // Easy Pickings
- Iron Hills Blacksmith
- Iron Hills Stalwart
- Magda, Brazen Outlaw *(buy)*
- Nori, Teller of Tales
- Ori, Keeper of Songs
- Smaug the Magnificent
- Tataru Taru
- Óin the Brave

### Equipment (11)

- Blade of Selves
- Buster Sword
- Colossus Hammer
- Dwarven Mattock
- Lightning Greaves — play the Smaug's Spoils foil when it arrives
- Long-Lost Lances
- Skullclamp *(buy)*
- Sword of Truth and Justice
- Swiftfoot Boots *(buy)*
- The Black Arrow
- Umezawa's Jitte

### Other artifacts (8)

- Arcane Signet *(buy)* — Heart of the Mountain Secret Lair promo
- Fellwar Stone *(buy)* — Erebor Heirloom from Smaug's Spoils
- Giant's Boulder — cut for Thought Vessel when Smaug's Spoils arrives
- Mirror of Galadriel
- Sol Ring *(buy)* — Smaug's Spoils
- The Arkenstone // Seek the Heart
- Thrór's Map
- Wayfarer's Bauble

### Enchantments (7)

- Blacksmith's Talent
- Celebrate the Mountain-king
- Flowering of the White Tree
- Forge Anew
- Shared Animosity *(buy)*
- Sigarda's Aid *(buy)*
- The Mountain-king's Return

### Instants (6)

- Abrade
- Path to Exile
- Stroke of Midnight
- Swords to Plowshares *(buy)*
- Thorin's Last Stand
- Unbreakable Formation

### Sorceries (4)

- Big Score
- Cleansing Nova
- Cut a Deal
- Open the Armory *(buy)*

### Lands (36)

- Battlefield Forge *(buy)*
- Clifftop Retreat *(buy)*
- Command Tower
- Dalkovan Encampment
- Dragon-Cursed Halls
- Fields of Strife
- Hobbit Hole
- Iron Hills
- Mines of Moria
- Path of Ancestry *(buy)*
- Rabanastre, Royal City
- Sacred Foundry *(buy)*
- Starting Town
- Sun-Blessed Peak
- Thriving Heath
- Wind-Scarred Crag
- 10 Plains
- 10 Mountain

---

## Buy list (15 cards)

| Card | Why |
| --- | --- |
| Sol Ring | Staple; **ordered** in Smaug's Spoils |
| Arcane Signet | Primary rock; **ordered** as Heart of the Mountain promo |
| Fellwar Stone | Multiplayer rock; **ordered** as Erebor Heirloom (replaces Boros Signet) |
| Skullclamp | Best Boros card-flow engine once `Fíli` / tokens exist |
| Shared Animosity | Go-wide closer; scales with Dwarf count |
| Bruenor Battlehammer | Free equip + pump; attach-efficiency pillar |
| Magda, Brazen Outlaw | Dwarf Treasure engine / tutor outlet |
| Sigarda's Aid | Instant-speed / free attach; protects against the equip tax |
| Swords to Plowshares | Premium spot removal (binder only has Path) |
| Swiftfoot Boots | Second haste / hexproof suit beside Greaves |
| Open the Armory | Equipment tutor; finds Skullclamp or the right hammer |
| Sacred Foundry | Untapped shock dual |
| Clifftop Retreat | Untapped check dual |
| Battlefield Forge | Untapped pain dual |
| Path of Ancestry | Tribal scry land for Dwarves / legends |

---

## Upgrade path

Not in the 100 (except where noted). Prefer cutting the weakest on-theme filler or a basic when adding duals.

### Install with Smaug's Spoils (already ordered)

| Add | Cut | Notes |
| --- | --- | --- |
| Thought Vessel | Giant's Boulder | Cleaner rock + no max hand size for `Balin` / draw turns |
| Liquimetal Torque | Dwarven Castle Guard | Rock + artifact-matters utility; not a Storied double-count |

### High priority

| Card | Notes |
| --- | --- |
| Spectator Seating | Untapped 3+ player dual |
| Sundown Pass | Untapped slow land once you have basics |
| Rogue's Passage | Finisher for a suited legend |
| Slayers' Stronghold | Haste + pump utility land |
| Shadowspear | Trample + lifelink Equipment staple |
| Hammer of Nazahn | Auto-attach + indestructible |
| Sting, Bilbo's Sword | On-theme Equipment with card flow |
| Mithril Coat | Flash protection for Thorin / a legend |
| Puresteel Paladin | Free equip + draw; metalcraft package |
| Stoneforge Mystic | Best Equipment tutor body |
| An Unexpected Party | EDHREC high-synergy Hobbit piece |
| The Misty Mountains Cold | High-synergy enchantment on EDHREC |
| Sword of the Animist | Ramp Equipment (copy is deck-locked today) |
| Steelshaper's Gift | Second Equipment tutor |
| Bombur, Gentle Dreamer | Owned; restores full Company aesthetic (weakest Storied payoff) |
| Kíli the Resourceful / Fíli and Kíli, Joyous | Missing Company dwarf |

### Bracket 3 ceiling (still ≤3 Game Changers total)

| Card | Notes |
| --- | --- |
| Enlightened Tutor | Finds anthems, Forge Anew, Shared Animosity *(Game Changer)* |
| Teferi's Protection | Wrath insurance *(Game Changer)* |
| Smothering Tithe | Only if the table is slower; salty *(Game Changer)* |

### Optional theme upgrades

| Card | Notes |
| --- | --- |
| Fíli and Kíli, Joyous | Extra Company density |
| Kíli the Resourceful | EDHREC top card under Thorin |
| Orcrist, Goblin-cleaver | On-theme Equipment |
| Bearded Axe | On-theme Equipment |
| Reyav, Master Smith | Equip triggers matter |
| Ancient Den / Great Furnace | Artifact-land density for metalcraft / Storied |
| Axgard Armory | Equipment tutor land |
| Arena of Glory | Haste outlet |
| Blacksmith's Talent / Starting Town | First cuts if you need slots after SL swaps |

---

## Category counts vs guideline

| Category | This list | Go-wide kindred target |
| --- | --- | --- |
| Lands | 36 | 35–37 |
| Creatures (incl. commander) | 28 | 26–34 |
| Equipment | 11 | 8–14 |
| Other artifacts | 8 | 8–12 |
| Enchantments | 7 | 3–7 |
| Instants + sorceries | 10 | 10–18 |
| Buy-list cards | 15 | — |
| Game Changers | 0 | ≤3 for B3 |

---

## Import list

```
1 Thorin Oakenshield
1 Adeline, Resplendent Cathar
1 Balin, Loremaster
1 Bifur, Melodic Rider
1 Bofur, Reliable Guardian // Concerted Care
1 Boromir, Warden of the Tower
1 Bruenor Battlehammer
1 Captain Lannery Storm
1 Cloud, Midgar Mercenary
1 Dori, Bearer of Friends
1 Dwalin, Weaponmaster
1 Dwarven Castle Guard
1 Dwarven Mauler
1 Dwarven Provisioner
1 Dáin Ironfoot
1 Dáin, Lord of the Iron Hills
1 Fíli the Pathfinder
1 Gimli, Counter of Kills
1 Giott, King of the Dwarves
1 Glóin the Mighty // Easy Pickings
1 Iron Hills Blacksmith
1 Iron Hills Stalwart
1 Magda, Brazen Outlaw
1 Nori, Teller of Tales
1 Ori, Keeper of Songs
1 Smaug the Magnificent
1 Tataru Taru
1 Óin the Brave
1 Blade of Selves
1 Buster Sword
1 Colossus Hammer
1 Dwarven Mattock
1 Lightning Greaves
1 Long-Lost Lances
1 Skullclamp
1 Sword of Truth and Justice
1 Swiftfoot Boots
1 The Black Arrow
1 Umezawa's Jitte
1 Arcane Signet
1 Fellwar Stone
1 Giant's Boulder
1 Mirror of Galadriel
1 Sol Ring
1 The Arkenstone // Seek the Heart
1 Thrór's Map
1 Wayfarer's Bauble
1 Blacksmith's Talent
1 Celebrate the Mountain-king
1 Flowering of the White Tree
1 Forge Anew
1 Shared Animosity
1 Sigarda's Aid
1 The Mountain-king's Return
1 Abrade
1 Path to Exile
1 Stroke of Midnight
1 Swords to Plowshares
1 Thorin's Last Stand
1 Unbreakable Formation
1 Big Score
1 Cleansing Nova
1 Cut a Deal
1 Open the Armory
1 Battlefield Forge
1 Clifftop Retreat
1 Command Tower
1 Dalkovan Encampment
1 Dragon-Cursed Halls
1 Fields of Strife
1 Hobbit Hole
1 Iron Hills
1 Mines of Moria
1 Path of Ancestry
1 Rabanastre, Royal City
1 Sacred Foundry
1 Starting Town
1 Sun-Blessed Peak
1 Thriving Heath
1 Wind-Scarred Crag
10 Plains
10 Mountain
```

### Buy list only

```
1 Sol Ring
1 Arcane Signet
1 Fellwar Stone
1 Skullclamp
1 Shared Animosity
1 Bruenor Battlehammer
1 Magda, Brazen Outlaw
1 Sigarda's Aid
1 Swords to Plowshares
1 Swiftfoot Boots
1 Open the Armory
1 Sacred Foundry
1 Clifftop Retreat
1 Battlefield Forge
1 Path of Ancestry
```
