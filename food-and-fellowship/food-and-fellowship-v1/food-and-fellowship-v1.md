# Food and Fellowship EDH Deck — v1 (Stock Precon)

Baseline list for **Frodo, Adventurous Hobbit** // **Sam, Loyal Attendant** from the *Lord of the Rings: Tales of Middle-earth* **Food and Fellowship** Commander precon (LTC). This document captures the deck as-built before upgrades. Swap recommendations: [food-and-fellowship-v1-swaps.md](food-and-fellowship-v1-swaps.md). Upgraded list: [food-and-fellowship-v2.md](../food-and-fellowship-v2/food-and-fellowship-v2.md).

**Deltas vs official precon:** **Path to Exile** is in the 99; **Sylvan Offering** (in the retail list) is omitted.

---

## Deck Intent and Summary

The deck is **Abzan (WBG) lifegain + Food token midrange** — a hybrid artifact-token and lifegain-payoff strategy, not a full aristocrats shell. Food tokens are both mana sources (via Sam's cost reduction) and lifegain engines when sacrificed for 3 life.

**Commander roles:**
- **Sam, Loyal Attendant** — setup engine: creates a Food token at the beginning of combat on your turn and reduces the cost of activated abilities on Foods you control. Sam is the card the deck revolves around; protect him.
- **Frodo, Adventurous Hobbit** — payoff: when Frodo attacks, if you gained 3+ life this turn, the Ring tempts you; if the Ring has tempted you twice or more this game, you draw a card.

**Core loop:** Sam (and other producers) make Food → sacrifice Food for {1} mana (discounted) or 3 life → lifegain triggers (Prosperous Innkeeper, Mirkwood Bats, Dawn of Hope, The Gaffer) → Frodo attacks to tempt the Ring and draw → repeat until you drain or overwhelm in combat.

**Three win vectors:**
1. **Incremental drain** — Mirkwood Bats and Sanguine Bond punish every Food sacrifice and lifegain event.
2. **Combat** — Banquet Guests, Feasting Hobbit, Treebeard, and lifegain counters close games on the ground.
3. **Sanguine Bond finisher** — pair with repeated lifegain; **Exquisite Blood** is a future splurge (not in budget v1).

**Known precon weaknesses** (EDHRec, Draftsim, Card Kingdom):
- Thin card draw outside the Frodo/Ring line and a few engines (Dawn of Hope, The Gaffer, Well of Lost Dreams).
- Slow flavor creatures (Treefolk, Eagles) with weak Food synergy.
- No token multiplier (**Academy Manufactor**) or Food-specific draw (**Trail of Crumbs**, **Peregrin Took**).
- Limited artifact/enchantment removal beyond Mortify.

**Five package groups:**
- **Commander engine:** Frodo, Sam, Field-Tested Frying Pan, Gilded Goose, Butterbur
- **Food producers:** Farmer Cotton, Generous Ent, Rosie Cotton, Tireless Provisioner, Prosperous Innkeeper, Pippin/Merry
- **Lifegain payoffs:** Essence Warden, The Gaffer, Treebeard, Bilbo, Mirkwood Bats, Sanguine Bond, Dawn of Hope, Well of Lost Dreams
- **Ramp / fixing:** Sol Ring, Arcane Signet, Chromatic Lantern, Birds of Paradise, Cultivate, Farseek, Abzan duals
- **Interaction:** Swords to Plowshares, Path to Exile, Anguished Unmaking, Toxic Deluge, Fumigate, Go for the Throat

**Pregame bracket statement:** Bracket **3** (stock precon) — lifegain/Food midrange, no combo finisher out of the box.

---

## Commander

**Frodo, Adventurous Hobbit** // **Sam, Loyal Attendant** (LTC, Mythic Rare)

---

## Card Table

| Name of the Card | Quantity | CMC | Card Type | Effects | Price (TCGPlayer) |
| --- | --- | --- | --- | --- | --- |
| Frodo, Adventurous Hobbit | 1 | 2 | Legendary Creature — Halfling Scout | Partner with Sam, Loyal Attendant Vigilance Whenever Frodo attacks, if you gained 3 or more life this turn, the Ring tempts you. Then if Frodo is your Ring-bearer and the Ring has tempted you two or more times this ga... | $0.23 |
| Sam, Loyal Attendant | 1 | 3 | Legendary Creature — Halfling Peasant | Partner with Frodo, Adventurous Hobbit (When this creature enters, target player may put Frodo into their hand from their library, then shuffle.) At the beginning of combat on your turn, create a Food token. (It's an ... | $0.25 |
| Arcane Signet | 1 | 2 | Artifact | {T}: Add one mana of any color in your commander's color identity. | $0.52 |
| Chromatic Lantern | 1 | 3 | Artifact | Lands you control have "{T}: Add one mana of any color." {T}: Add one mana of any color. | $2.50 |
| Commander's Sphere | 1 | 3 | Artifact | {T}: Add one mana of any color in your commander's color identity. Sacrifice this artifact: Draw a card. | $0.24 |
| Field-Tested Frying Pan | 1 | 3 | Artifact — Equipment | When this Equipment enters, create a Food token, then create a 1/1 white Halfling creature token and attach this Equipment to it. Equipped creature has "Whenever you gain life, this creature gets +X/+X until end of tu... | $0.21 |
| Hithlain Rope | 1 | 2 | Artifact | This artifact can't be sacrificed. {1}, {T}: Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. The player to your right gains control of this artifact. {2}, {T}: Draw a card.... | $0.19 |
| Pristine Talisman | 1 | 3 | Artifact | {T}: Add {C}. You gain 1 life. | $0.25 |
| Sol Ring | 1 | 1 | Artifact | {T}: Add {C}{C}. | $1.45 |
| Trading Post | 1 | 4 | Artifact | {1}, {T}, Discard a card: You gain 4 life. {1}, {T}, Pay 1 life: Create a 0/1 white Goat creature token. {1}, {T}, Sacrifice a creature: Return target artifact card from your graveyard to your hand. {1}, {T}, Sacrific... | $0.23 |
| Well of Lost Dreams | 1 | 4 | Artifact | Whenever you gain life, you may pay {X}, where X is less than or equal to the amount of life you gained. If you do, draw X cards. | $0.61 |
| Banquet Guests | 1 | 2 | Creature — Halfling Citizen | Affinity for Foods (This spell costs {1} less to cast for each Food you control.) Trample This creature enters with twice X +1/+1 counters on it. {2}, Sacrifice a Food: This creature gains indestructible until end of ... | $0.22 |
| Bilbo, Birthday Celebrant | 1 | 3 | Legendary Creature — Halfling Rogue | If you would gain life, you gain that much life plus 1 instead. {2}{W}{B}{G}, {T}, Exile Bilbo: Search your library for any number of creature cards, put them onto the battlefield, then shuffle. Activate only if you h... | $0.19 |
| Birds of Paradise | 1 | 1 | Creature — Bird | Flying {T}: Add one mana of any color. | $9.37 |
| Butterbur, Bree Innkeeper | 1 | 4 | Legendary Creature — Human Peasant | At the beginning of your end step, if you don't control a Food, create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") | $0.07 |
| Eagles of the North | 1 | 6 | Creature — Bird Soldier | Flying When this creature enters, creatures you control get +1/+0 and gain first strike until end of turn. Plainscycling {1} ({1}, Discard this card: Search your library for a Plains card, reveal it, put it into your ... | $0.14 |
| Essence Warden | 1 | 1 | Creature — Elf Shaman | Whenever another creature enters, you gain 1 life. | $2.14 |
| Farmer Cotton | 1 | 2 | Legendary Creature — Halfling Peasant | When this creature enters, create X 1/1 white Halfling creature tokens and X Food tokens. (They're artifacts with "{2}, {T}, Sacrifice this token: You gain 3 life.") | $0.63 |
| Feasting Hobbit | 1 | 2 | Creature — Halfling Citizen | Devour Food 3 (As this creature enters, you may sacrifice any number of Foods. It enters with three times that many +1/+1 counters on it.) Creatures with power less than this creature's power can't block it. | $0.17 |
| Generous Ent | 1 | 6 | Creature — Treefolk | Reach When this creature enters, create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") Forestcycling {1} ({1}, Discard this card: Search your library for a Forest card, reveal... | $0.43 |
| Gilded Goose | 1 | 1 | Creature — Bird | Flying When this creature enters, create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") {1}{G}, {T}: Create a Food token. {T}, Sacrifice a Food: Add one mana of any color. | $0.54 |
| Gollum, Obsessed Stalker | 1 | 2 | Legendary Creature — Halfling Horror | Skulk (This creature can't be blocked by creatures with greater power.) At the beginning of your end step, each opponent dealt combat damage this game by a creature named Gollum, Obsessed Stalker loses life equal to t... | $0.25 |
| Great Oak Guardian | 1 | 6 | Creature — Treefolk | Flash (You may cast this spell any time you could cast an instant.) Reach When this creature enters, creatures target player controls get +2/+2 until end of turn. Untap them. | $0.13 |
| Gwaihir, Greatest of the Eagles | 1 | 5 | Legendary Creature — Bird Noble | Flying Whenever Gwaihir attacks, target attacking creature gains flying until end of turn. At the beginning of each end step, if you gained 3 or more life this turn, create a 3/3 white Bird creature token with flying ... | $0.23 |
| Landroval, Horizon Witness | 1 | 5 | Legendary Creature — Bird Noble | Flying Whenever two or more creatures you control attack a player, target attacking creature without flying gains flying until end of turn. | $0.06 |
| Lobelia, Defender of Bag End | 1 | 3 | Legendary Creature — Halfling Citizen | When Lobelia enters, look at the top card of each opponent's library and exile those cards face down. {T}, Sacrifice an artifact: Choose one — • Until end of turn, you may play a card exiled with Lobelia without payin... | $0.14 |
| Mentor of the Meek | 1 | 3 | Creature — Human Soldier | Whenever another creature you control with power 2 or less enters, you may pay {1}. If you do, draw a card. | $0.21 |
| Merry, Warden of Isengard | 1 | 3 | Legendary Creature — Halfling Advisor | Partner with Pippin, Warden of Isengard (When this creature enters, target player may put Pippin into their hand from their library, then shuffle.) Whenever one or more artifacts you control enter, create a 1/1 white ... | $0.19 |
| Mirkwood Bats | 1 | 4 | Creature — Bat | Flying Whenever you create or sacrifice a token, each opponent loses 1 life. | $0.58 |
| Motivated Pony | 1 | 5 | Creature — Horse | Trample, haste Whenever this creature attacks, attacking creatures get +1/+1 until end of turn. If a Food entered the battlefield under your control this turn, untap those creatures and they get an additional +2/+2 un... | $0.18 |
| Orchard Strider | 1 | 6 | Creature — Treefolk | When this creature enters, create two Food tokens. (They're artifacts with "{2}, {T}, Sacrifice this token: You gain 3 life.") Basic landcycling {1}{G} ({1}{G}, Discard this card: Search your library for a basic land ... | $0.13 |
| Pippin, Warden of Isengard | 1 | 2 | Legendary Creature — Halfling Advisor | Partner with Merry, Warden of Isengard (When this creature enters, target player may put Merry into their hand from their library, then shuffle.) {1}, {T}: Create a Food token. {T}, Sacrifice four Foods: Other creatur... | $0.25 |
| Prize Pig | 1 | 2 | Creature — Boar | Whenever you gain life, put that many ribbon counters on this creature. Then if there are three or more ribbon counters on this creature, remove those counters and untap it. {T}: Add one mana of any color. | $0.17 |
| Prosperous Innkeeper | 1 | 2 | Creature — Halfling Citizen | When this creature enters, create a Treasure token. (It's an artifact with "{T}, Sacrifice this token: Add one mana of any color.") Whenever another creature you control enters, you gain 1 life. | $0.17 |
| Rapacious Guest | 1 | 3 | Creature — Halfling Citizen | Menace Whenever one or more creatures you control deal combat damage to a player, create a Food token. Whenever you sacrifice a Food, put a +1/+1 counter on this creature. When this creature leaves the battlefield, ta... | $0.47 |
| Rosie Cotton of South Lane | 1 | 3 | Legendary Creature — Halfling Peasant | When Rosie Cotton enters, create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") Whenever you create a token, put a +1/+1 counter on target creature you control other than Rosi... | $0.18 |
| Savvy Hunter | 1 | 3 | Creature — Human Warrior | Whenever this creature attacks or blocks, create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") Sacrifice two Foods: Draw a card. | $0.18 |
| Shire Shirriff | 1 | 2 | Creature — Halfling Soldier | Vigilance When this creature enters, you may sacrifice a token. When you do, exile target creature an opponent controls until this creature leaves the battlefield. | $0.05 |
| The Gaffer | 1 | 3 | Legendary Creature — Halfling Peasant | At the beginning of each end step, if you gained 3 or more life this turn, draw a card. | $11.36 |
| Tireless Provisioner | 1 | 3 | Creature — Elf Scout | Landfall — Whenever a land you control enters, create a Food token or a Treasure token. (Food is an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life." Treasure is an artifact with "{T}, Sacrifice this to... | $1.82 |
| Treebeard, Gracious Host | 1 | 4 | Legendary Creature — Treefolk | Trample, ward {2} When Treebeard enters, create two Food tokens. Whenever you gain life, put that many +1/+1 counters on target Halfling or Treefolk. | $0.34 |
| Woodfall Primus | 1 | 8 | Creature — Treefolk Shaman | Trample When this creature enters, destroy target noncreature permanent. Persist (When this creature dies, if it had no -1/-1 counters on it, return it to the battlefield under its owner's control with a -1/-1 counter... | $0.21 |
| Assemble the Entmoot | 1 | 4 | Enchantment | Creatures you control have reach. Sacrifice this enchantment: Create three tapped X/X green Treefolk creature tokens, where X is the amount of life you gained this turn. Put a reach counter on each of them. | $0.21 |
| Call for Unity | 1 | 5 | Enchantment | Revolt — At the beginning of your end step, if a permanent left the battlefield under your control this turn, put a unity counter on this enchantment. Creatures you control get +1/+1 for each unity counter on this enc... | $0.18 |
| Dawn of Hope | 1 | 2 | Enchantment | Whenever you gain life, you may pay {2}. If you do, draw a card. {3}{W}: Create a 1/1 white Soldier creature token with lifelink. | $0.22 |
| Of Herbs and Stewed Rabbit | 1 | 3 | Enchantment — Saga | (As this Saga enters and after your draw step, add a lore counter. Sacrifice after III.) I — Put a +1/+1 counter on up to one target creature. Create a Food token. II — Draw a card. Create a Food token. III — Create a... | $0.56 |
| Sanguine Bond | 1 | 5 | Enchantment | Whenever you gain life, target opponent loses that much life. | $2.45 |
| Anguished Unmaking | 1 | 3 | Instant | Exile target nonland permanent. You lose 3 life. | $2.38 |
| Crypt Incursion | 1 | 3 | Instant | Exile all creature cards from target player's graveyard. You gain 3 life for each card exiled this way. | $0.26 |
| Go for the Throat | 1 | 2 | Instant | Destroy target nonartifact creature. | $0.61 |
| Mortify | 1 | 3 | Instant | Destroy target creature or enchantment. | $0.26 |
| Path to Exile | 1 | 1 | Instant | Exile target creature. Its controller may search their library for a basic land card, put that card onto the battlefield tapped, then shuffle. | $1.12 |
| Swords to Plowshares | 1 | 1 | Instant | Exile target creature. Its controller gains life equal to its power. | $1.14 |
| Cultivate | 1 | 3 | Sorcery | Search your library for up to two basic land cards, reveal those cards, put one onto the battlefield tapped and the other into your hand, then shuffle. | $0.56 |
| Dusk // Dawn | 1 | 9 | Sorcery // Sorcery | Destroy all creatures with power 3 or greater. Aftermath (Cast this spell only from your graveyard. Then exile it.) Return all creature cards with power 2 or less from your graveyard to your hand. | $0.24 |
| Farseek | 1 | 2 | Sorcery | Search your library for a Plains, Island, Swamp, or Mountain card, put it onto the battlefield tapped, then shuffle. | $1.13 |
| Fell the Mighty | 1 | 5 | Sorcery | Destroy all creatures with power greater than target creature's power. | $0.16 |
| Fumigate | 1 | 5 | Sorcery | Destroy all creatures. You gain 1 life for each creature destroyed this way. | $0.33 |
| Harmonize | 1 | 4 | Sorcery | Draw three cards. | $0.22 |
| Night's Whisper | 1 | 2 | Sorcery | You draw two cards and lose 2 life. | $1.01 |
| Revive the Shire | 1 | 2 | Sorcery | Return target permanent card from your graveyard to your hand. Create a Food token. (It's an artifact with "{2}, {T}, Sacrifice this token: You gain 3 life.") | $0.11 |
| Toxic Deluge | 1 | 3 | Sorcery | As an additional cost to cast this spell, pay X life. All creatures get -X/-X until end of turn. | $5.38 |
| Access Tunnel | 1 | 0 | Land | {T}: Add {C}. {3}, {T}: Target creature with power 3 or less can't be blocked this turn. | $0.35 |
| Ash Barrens | 1 | 0 | Land | {T}: Add {C}. Basic landcycling {1} ({1}, Discard this card: Search your library for a basic land card, reveal it, put it into your hand, then shuffle.) | $0.15 |
| Brushland | 1 | 0 | Land | {T}: Add {C}. {T}: Add {G} or {W}. This land deals 1 damage to you. | $1.44 |
| Canopy Vista | 1 | 0 | Land — Forest Plains | ({T}: Add {G} or {W}.) This land enters tapped unless you control two or more basic lands. | $0.25 |
| Command Tower | 1 | 0 | Land | {T}: Add one mana of any color in your commander's color identity. | $0.29 |
| Evolving Wilds | 1 | 0 | Land | {T}, Sacrifice this land: Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. | $0.09 |
| Exotic Orchard | 1 | 0 | Land | {T}: Add one mana of any color that a land an opponent controls could produce. | $0.29 |
| Forest | 8 | 0 | Basic Land — Forest | ({T}: Add {G}.) | $0.11 |
| Fortified Village | 1 | 0 | Land | As this land enters, you may reveal a Forest or Plains card from your hand. If you don't, this land enters tapped. {T}: Add {G} or {W}. | $0.23 |
| Ghost Quarter | 1 | 0 | Land | {T}: Add {C}. {T}, Sacrifice this land: Destroy target land. Its controller may search their library for a basic land card, put it onto the battlefield, then shuffle. | $0.51 |
| Graypelt Refuge | 1 | 0 | Land | This land enters tapped. When this land enters, you gain 1 life. {T}: Add {G} or {W}. | $0.13 |
| Isolated Chapel | 1 | 0 | Land | This land enters tapped unless you control a Plains or a Swamp. {T}: Add {W} or {B}. | $0.61 |
| Murmuring Bosk | 1 | 0 | Land — Forest | ({T}: Add {G}.) As this land enters, you may reveal a Treefolk card from your hand. If you don't, this land enters tapped. {T}: Add {W} or {B}. This land deals 1 damage to you. | $0.27 |
| Necroblossom Snarl | 1 | 0 | Land | As this land enters, you may reveal a Swamp or Forest card from your hand. If you don't, this land enters tapped. {T}: Add {B} or {G}. | $0.46 |
| Path of Ancestry | 1 | 0 | Land | This land enters tapped. {T}: Add one mana of any color in your commander's color identity. When that mana is spent to cast a creature spell that shares a creature type with your commander, scry 1. (Look at the top ca... | $0.27 |
| Plains | 4 | 0 | Basic Land — Plains | ({T}: Add {W}.) | $0.10 |
| Rogue's Passage | 1 | 0 | Land | {T}: Add {C}. {4}, {T}: Target creature can't be blocked this turn. | $0.28 |
| Sandsteppe Citadel | 1 | 0 | Land | This land enters tapped. {T}: Add {W}, {B}, or {G}. | $0.27 |
| Scattered Groves | 1 | 0 | Land — Forest Plains | ({T}: Add {G} or {W}.) This land enters tapped. Cycling {2} ({2}, Discard this card: Draw a card.) | $0.18 |
| Scoured Barrens | 1 | 0 | Land | This land enters tapped. When this land enters, you gain 1 life. {T}: Add {W} or {B}. | $0.15 |
| Shineshadow Snarl | 1 | 0 | Land | As this land enters, you may reveal a Plains or Swamp card from your hand. If you don't, this land enters tapped. {T}: Add {W} or {B}. | $0.37 |
| Shire Terrace | 1 | 0 | Land | {T}: Add {C}. {1}, {T}, Sacrifice this land: Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. | $0.12 |
| Sunpetal Grove | 1 | 0 | Land | This land enters tapped unless you control a Forest or a Plains. {T}: Add {G} or {W}. | $1.29 |
| Swamp | 4 | 0 | Basic Land — Swamp | ({T}: Add {B}.) | $0.12 |
| Woodland Cemetery | 1 | 0 | Land | This land enters tapped unless you control a Swamp or a Forest. {T}: Add {B} or {G}. | $0.70 |

---

## Decklist

### Commander
1x Frodo, Adventurous Hobbit
1x Sam, Loyal Attendant

### Artifacts
1x Arcane Signet
1x Chromatic Lantern
1x Commander's Sphere
1x Field-Tested Frying Pan
1x Hithlain Rope
1x Pristine Talisman
1x Sol Ring
1x Trading Post
1x Well of Lost Dreams

### Creatures
1x Banquet Guests
1x Bilbo, Birthday Celebrant
1x Birds of Paradise
1x Butterbur, Bree Innkeeper
1x Eagles of the North
1x Essence Warden
1x Farmer Cotton
1x Feasting Hobbit
1x Generous Ent
1x Gilded Goose
1x Gollum, Obsessed Stalker
1x Great Oak Guardian
1x Gwaihir, Greatest of the Eagles
1x Landroval, Horizon Witness
1x Lobelia, Defender of Bag End
1x Mentor of the Meek
1x Merry, Warden of Isengard
1x Mirkwood Bats
1x Motivated Pony
1x Orchard Strider
1x Pippin, Warden of Isengard
1x Prize Pig
1x Prosperous Innkeeper
1x Rapacious Guest
1x Rosie Cotton of South Lane
1x Savvy Hunter
1x Shire Shirriff
1x The Gaffer
1x Tireless Provisioner
1x Treebeard, Gracious Host
1x Woodfall Primus

### Enchantments
1x Assemble the Entmoot
1x Call for Unity
1x Dawn of Hope
1x Of Herbs and Stewed Rabbit
1x Sanguine Bond

### Instants
1x Anguished Unmaking
1x Crypt Incursion
1x Go for the Throat
1x Mortify
1x Path to Exile
1x Swords to Plowshares

### Sorceries
1x Cultivate
1x Dusk // Dawn
1x Farseek
1x Fell the Mighty
1x Fumigate
1x Harmonize
1x Night's Whisper
1x Revive the Shire
1x Toxic Deluge

### Lands
1x Access Tunnel
1x Ash Barrens
1x Brushland
1x Canopy Vista
1x Command Tower
1x Evolving Wilds
1x Exotic Orchard
8x Forest
1x Fortified Village
1x Ghost Quarter
1x Graypelt Refuge
1x Isolated Chapel
1x Murmuring Bosk
1x Necroblossom Snarl
1x Path of Ancestry
4x Plains
1x Rogue's Passage
1x Sandsteppe Citadel
1x Scattered Groves
1x Scoured Barrens
1x Shineshadow Snarl
1x Shire Terrace
1x Sunpetal Grove
4x Swamp
1x Woodland Cemetery
