# Aang, Master of Elements EDH Deck — v3

> **Note:** links to earlier versions in this file point to files that were removed from the working tree. They exist in the repo history (commit `31b3077`).

## Deck Intent and Summary

The deck's **first priority** is to **transform Avatar Aang into Aang, Master of Elements** by performing all four bending types in a single turn — drawing up to four cards along the way. **Avatar Aang's** front face draws a card each time you **waterbend**, **earthbend**, **firebend**, or **airbend**, so a single turn where you attack with a firebender (triggering **firebend**), tap **Katara, Water Tribe's Hope** with your team (triggering **waterbend**), drop an **Earthbending Lesson** (triggering **earthbend**), and flash in **Airbending Lesson**, **Aang, Swift Savior**, or **Appa, Steadfast Guardian** at instant speed (triggering **airbend**) draws **four cards** and flips Aang into his Avatar State. From there, **Aang, Master of Elements** makes your spells cost **{W}{U}{B}{R}{G} less** — effectively eliminating all generic costs — and at the beginning of each upkeep you may flip back to gain **4 life**, **draw 4 cards**, put **4 +1/+1 counters** on Aang, and deal **4 damage** to each opponent. Repeating this loop two or three times closes out games.

The deck runs **stacking cost-reduction engines**: **Gran-Gran** makes noncreature spells cost {1} less whenever 3+ Lessons are in your graveyard, **Uncle Iroh** makes all Lesson spells cost {1} less, **Momo, Friendly Flier** makes the first flying spell each turn {1} less, and **Iroh, Grand Lotus** gives every Lesson in your graveyard flashback {1} during your turn — turning cast Lessons into a recursion loop once the yard is stocked (see [aang-master-of-elements-v1-iroh-grand-lotus-evaluation.md](../aang-master-of-elements-v1/aang-master-of-elements-v1-iroh-grand-lotus-evaluation.md)). Combined with Aang's back face, Lessons and noncreature spells become essentially free. The **Lesson sub-package** remains the backbone — **Airbending Lesson**, **Earthbending Lesson**, **Waterbending Lesson**, **Cycle of Renewal**, **Enter the Avatar State**, **Aang's Journey**, **It'll Quench Ya!**, and **Origin of Metalbending** do double duty as bending triggers AND fill the graveyard to activate Gran-Gran and **The Lion-Turtle** (**11 Lessons** total after cutting **Octopus Form**). **Spirit Water Revival** adds a waterbend source and card selection but is not a Lesson. **Energybending** makes all your lands tap for any basic land mana type for a turn, solving color-screw emergencies while drawing a card.

The board floods with **Avatar Ally creatures** to maximize **Katara, the Fearless**, who makes every triggered ability of Allies you control trigger an additional time — doubling **Haru, Hidden Talent's** earthbend on each Ally ETB, doubling **North Pole Patrol's** waterbend, and amplifying every other Ally trigger. **Sokka, Tenacious Tactician** turns every Lesson cast into a 1/1 Ally token, which chains into Haru and **Earth King's Lieutenant** earthbends (doubled by Katara) and grants menace and prowess to the whole team. **Firebender Ascension** adds a 2/2 firebending 1 Soldier token and, once at four quest counters, doubles attack triggers — combining with Katara, the Fearless for four triggers per attacking creature. **Waterbender Ascension** adds an ongoing draw engine via combat damage quest counters and an unblockable waterbend finisher. The **firebend** draw requires creatures with the **firebending N** keyword to attack: **Aang himself** (firebending 2), **Uncle Iroh** (firebending 1), **Iroh, Grand Lotus** (firebending 2), **Zuko, Exiled Prince** (firebending 3), **Fire Lord Zuko** (firebending X), **Sun Warriors** (firebending X), plus **Fire Nation Palace** that grants firebending 4 to any creature.

**v3 upgrades over v2:** Implements the full purchased-card upgrade path — **Watery Grave** and **Hallowed Fountain** replace the last two gate lands; **Generous Gift** (replaces **Octopus Form**) and **Return to Nature** close the artifact/enchantment removal gap; **Sokka, Tenacious Tactician**, **Appa, Steadfast Guardian**, and **Toph, the First Metalbender** add top EDHRec Avatar staples. **Spirit Water Revival** retained from v2 (not cut for Gift). Cuts **Shamanic Revelation**, **Katara, Bending Prodigy**, **Appa, Loyal Sky Bison**, **Glider Staff**, and **Octopus Form**. **11 Lessons** remain (down from 12). **Deflecting Swat** replaces **Arcane Denial** — free commander protection that retargets spells and abilities while Aang is in play (Lesson count and waterbend K unchanged). Completes the shock cycle: **Temple Garden**, **Steam Vents**, **Breeding Pool**, **Stomping Ground**, and **Godless Shrine** replace **Sunpetal Grove**, **Spirebluff Canal**, **Dreamroot Cascade**, **Rootbound Crag**, and **Misty Palms Oasis**. See [transform probability analysis](aang-master-of-elements-v3-transform-probability.md).

**Mana fixing is layered:** all ten shock lands can enter untapped for 2 life; **Exotic Orchard** and **Path of Ancestry** provide reliable five-color fixing and scry on Ally/Avatar casts; **Cascading Cataracts** converts any five mana into {W}{U}{B}{R}{G} — powerful with Aang's back face; remaining TLA dual lands sacrifice to draw when no longer needed; **Sol Ring**, **Arcane Signet**, **Chromatic Lantern**, **Barrels of Blasting Jelly**, **Great Divide Guide**, **Hermitic Herbalist**, and **The Lion-Turtle** bridge color requirements throughout the game.

**Three win vectors:**
- **Aang's upkeep flip loop** — flip back at each upkeep for +4 counters and 4 damage to each opponent; 5 activations deals 20 damage
- **Wide Ally combat** — Katara, the Fearless doubles Ally triggers, Sokka pumps the team with prowess, Firebender Ascension copies attack triggers, Fire Lord Zuko scales as a lethal finisher
- **Cost-reduction storm** — with Aang's back face + Gran-Gran + Uncle Iroh + Iroh Grand Lotus flashback, Lessons cost {0} and replay from the graveyard for repeated bending draws and board control

The five package groups are:
- **Transform engine**: Avatar Aang, all four Ascension enchantments, Airbending/Earthbending/Waterbending Lessons, Cycle of Renewal, Enter the Avatar State, Origin of Metalbending, Crashing Wave, Spirit Water Revival, Aang Swift Savior, Appa Steadfast Guardian
- **Cost-reduction and Lesson engine**: Gran-Gran, Uncle Iroh, Iroh Grand Lotus, Momo, The Lion-Turtle, Hermitic Herbalist, Aang the Last Airbender, Energybending
- **Ally tribe and Katara engine**: Katara the Fearless, Haru, Earth King's Lieutenant, North Pole Patrol, Sokka, Yue, Aang at the Crossroads, Waterbender Ascension
- **Mana and fixing**: Sol Ring, Arcane Signet, Chromatic Lantern, Barrels of Blasting Jelly, Birds of Paradise, Great Divide Guide, Farseek, Nature's Lore, Rampant Growth, Aang's Journey, Shared Roots, ten shock lands, Exotic Orchard, Path of Ancestry, Cascading Cataracts, TLA dual lands
- **Interaction and protection**: Counterspell, Deflecting Swat, An Offer You Can't Refuse, It'll Quench Ya!, Swords to Plowshares, Generous Gift, Return to Nature, Heroic Intervention, Airbender's Reversal, Avatar's Wrath, Day of Black Sun, Mystic Remora, Spirit Water Revival, Lightning Greaves, Swiftfoot Boots

---

## Commander
**Avatar Aang // Aang, Master of Elements** (TLA, Mythic Rare)

---

## Card Table

| Name of the Card | Quantity | CMC | Card Type | Effects | Price (TCGPlayer) |
|------------------|----------|-----|-----------|---------|-------------------|
| **CREATURES** | | | | | |
| Katara, the Fearless | 1 | 3 | Legendary Creature — Human Warrior Ally | If a triggered ability of an Ally you control triggers, it triggers an additional time. | $2.00 |
| Haru, Hidden Talent | 1 | 2 | Legendary Creature — Human Peasant Ally | Whenever another Ally you control enters, earthbend 1. | $1.00 |
| Gran-Gran | 1 | 1 | Legendary Creature — Human Ally | {T}: Draw a card, then discard a card. Noncreature spells you cast cost {1} less if there are three or more Lesson cards in your graveyard. | $0.50 |
| Great Divide Guide | 1 | 2 | Creature — Human Scout Ally | {T}: Add one mana of any color in your commander's color identity. | $0.50 |
| Momo, Friendly Flier | 1 | 1 | Legendary Creature — Bat Squirrel Ally | Flying. The first spell you cast each turn that has flying costs {1} less to cast. | $0.25 |
| Earth King's Lieutenant | 1 | 2 | Creature — Human Soldier Ally | Whenever another Ally you control enters, earthbend 1 and target Ally gets +1/+1 until end of turn. | $0.25 |
| Hermitic Herbalist | 1 | 2 | Creature — Human Druid Ally | {T}: Add one mana of any color. This ability costs {1} less to activate for each Lesson card in your graveyard. | $0.50 |
| Birds of Paradise | 1 | 1 | Creature — Bird | Flying. {T}: Add one mana of any color. | $5.00 |
| Aang, Swift Savior | 1 | 2 | Legendary Creature — Human Avatar Ally | Flash, flying. When Aang enters, airbend up to one other target creature or spell. Waterbend {8}: Transform. | $2.50 |
| Aang, at the Crossroads | 1 | 5 | Legendary Creature — Human Avatar Ally | When Aang enters, choose one — waterbend {2}; or earthbend 2; or airbend target nonland permanent. Back face: At the beginning of combat on your turn, earthbend 2. | $3.00 |
| Toph, the Blind Bandit | 1 | 3 | Legendary Creature — Human Warrior Ally | When Toph enters, earthbend 2. Toph's power is equal to the number of +1/+1 counters on lands you control. | $4.00 |
| Uncle Iroh | 1 | 3 | Legendary Creature — Human Advisor Ally | Firebending 1. Lesson spells you cast cost {1} less to cast. | $2.00 |
| The Lion-Turtle | 1 | 3 | Legendary Creature — Turtle | {T}: Add one mana of any color. Activate only if there are three or more Lesson cards in your graveyard. | $1.00 |
| Zuko, Exiled Prince | 1 | 4 | Legendary Creature — Human Noble Ally | Firebending 3. Whenever you firebend, you may pay {R}{R}{R}: Look at the top card of your library. You may cast it without paying its mana cost if its mana value is 3 or less. | $2.00 |
| North Pole Patrol | 1 | 3 | Creature — Human Soldier Ally | Whenever North Pole Patrol enters or becomes untapped, waterbend {3}. | $0.25 |
| Katara, Water Tribe's Hope | 1 | 5 | Legendary Creature — Human Warrior Ally | Vigilance. {T}, Tap any number of untapped creatures and artifacts you control: Waterbend {X}, where X is the number of permanents tapped this way. | $3.00 |
| Fire Lord Zuko | 1 | 3 | Legendary Creature — Human Noble Ally | Firebending X, where X is Fire Lord Zuko's power. At the beginning of combat on your turn, exile a card from your hand: put +1/+1 counters on Fire Lord Zuko equal to the exiled card's mana value. | $4.00 |
| Yue, the Moon Spirit | 1 | 4 | Legendary Creature — Spirit Ally | Flying. Waterbend {5}: Cast target noncreature spell from your hand without paying its mana cost. | $3.00 |
| Aang, the Last Airbender | 1 | 4 | Legendary Creature — Human Avatar Ally | Flying. When Aang enters, airbend up to one other target nonland permanent an opponent controls. Whenever you cast a Lesson spell, Aang gains lifelink until end of turn. | $2.00 |
| Sun Warriors | 1 | 4 | Creature — Human Monk | Firebending X, where X is the number of creatures you control. | $0.50 |
| Sokka, Tenacious Tactician | 1 | 3 | Legendary Creature — Human Warrior Ally | Menace, prowess. Other Allies you control have menace and prowess. Whenever you cast a noncreature spell, create a 1/1 white Ally creature token. | $1.50 |
| Toph, the First Metalbender | 1 | 3 | Legendary Creature — Human Warrior Ally | Nontoken artifacts you control are lands in addition to their other types. At the beginning of your end step, earthbend 2. | $2.00 |
| Iroh, Grand Lotus | 1 | 6 | Legendary Creature — Human | Firebending 2. During your turn, each non-Lesson instant and sorcery in your graveyard has flashback equal to its mana cost. During your turn, each Lesson in your graveyard has flashback {1}. | $0.27 |
| Appa, Steadfast Guardian | 1 | 5 | Legendary Creature — Elk Avatar Ally | Flash, flying. When Appa enters, airbend any number of other target nonland permanents you control. Whenever you cast a spell from exile, create a 1/1 white Ally creature token. | $2.00 |
| **ARTIFACTS** | | | | | |
| Sol Ring | 1 | 1 | Artifact | {T}: Add {C}{C}. | $2.00 |
| Arcane Signet | 1 | 2 | Artifact | {T}: Add one mana of any color in your commander's color identity. | $0.35 |
| Barrels of Blasting Jelly | 1 | 1 | Artifact | {T}: Add one mana of any color. Activate no more than once each turn. Sacrifice: Deals 5 damage to any target. | $0.50 |
| Chromatic Lantern | 1 | 3 | Artifact | Lands you control have "{T}: Add one mana of any color." {T}: Add one mana of any color. | $8.00 |
| Lightning Greaves | 1 | 2 | Artifact — Equipment | Equipped creature has haste and shroud. Equip {0}. | $5.00 |
| Swiftfoot Boots | 1 | 2 | Artifact — Equipment | Equipped creature has haste and hexproof. Equip {1}. | $3.00 |
| Wayfarer's Bauble | 1 | 1 | Artifact | {2}, {T}, Sacrifice Wayfarer's Bauble: Search your library for a basic land card and put it onto the battlefield tapped. Then shuffle. | $0.50 |
| **INSTANTS** | | | | | |
| Airbending Lesson | 1 | 3 | Instant — Lesson | Airbend target nonland permanent an opponent controls. Draw a card. | $1.00 |
| Airbender's Reversal | 1 | 2 | Instant — Lesson | Choose one — Destroy target attacking creature; or airbend target permanent you control. Draw a card. | $0.50 |
| Cycle of Renewal | 1 | 3 | Instant — Lesson | Airbend target permanent you control. Sacrifice a land: Search your library for up to two basic land cards, put them onto the battlefield tapped, then shuffle. | $0.50 |
| Enter the Avatar State | 1 | 1 | Instant — Lesson | Target creature you control becomes an Avatar in addition to its other types and gains flying and hexproof until end of turn. Draw a card. | $0.25 |
| Origin of Metalbending | 1 | 2 | Instant — Lesson | Choose one — Earthbend up to two target lands you control; or put a +1/+1 counter on target creature. That creature gains indestructible until end of turn. | $0.50 |
| Energybending | 1 | 2 | Instant — Lesson | Until end of turn, lands you control are all basic land types in addition to their other types. Draw a card. | $0.50 |
| It'll Quench Ya! | 1 | 2 | Instant — Lesson | Counter target spell. | $0.50 |
| Counterspell | 1 | 2 | Instant | Counter target spell. | $0.75 |
| Deflecting Swat | 1 | 3 | Instant | If you control a commander, you may pay {0} instead of paying this spell's mana cost. You may choose new targets for target spell or ability. | $45.00 |
| An Offer You Can't Refuse | 1 | 1 | Instant | Counter target noncreature spell. Its controller creates two Treasure tokens. | $1.00 |
| Swords to Plowshares | 1 | 1 | Instant | Exile target creature. Its controller gains life equal to its power. | $3.00 |
| Generous Gift | 1 | 3 | Instant | Destroy target permanent. Its controller creates a 3/3 green Beast creature token. | $0.50 |
| Return to Nature | 1 | 3 | Instant | Choose one — Destroy target artifact; or destroy target enchantment; or destroy target artifact and target enchantment. | $0.25 |
| Heroic Intervention | 1 | 2 | Instant | Permanents you control gain hexproof and indestructible until end of turn. | $8.00 |
| **SORCERIES** | | | | | |
| Waterbending Lesson | 1 | 4 | Sorcery — Lesson | Draw three cards unless you waterbend {2}. | $1.00 |
| Shared Roots | 1 | 2 | Sorcery — Lesson | Earthbend 1 on target land you control, then search your library for up to two basic land cards, put them onto the battlefield tapped, then shuffle. | $0.50 |
| Earthbending Lesson | 1 | 4 | Sorcery — Lesson | Earthbend 4. | $0.75 |
| Aang's Journey | 1 | 2 | Sorcery — Lesson | Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. | $0.25 |
| Crashing Wave | 1 | 2 | Sorcery | Waterbend {X}. Tap up to X target creatures. Put a stun counter on each of them. | $0.25 |
| Spirit Water Revival | 1 | 3 | Sorcery | You may waterbend {6}. If you do, look at the top six cards of your library. Put one into your hand and the rest on the bottom in any order. | $0.50 |
| Avatar's Wrath | 1 | 4 | Sorcery | Choose up to one target creature, then airbend all other creatures. Until your next turn, opponents can only cast spells from their hand. Exile Avatar's Wrath. | $5.00 |
| Day of Black Sun | 1 | 2 | Sorcery | Destroy all creatures with mana value X or less. (Mana cost: {X}{B}{B}.) | $0.50 |
| Farseek | 1 | 2 | Sorcery | Search your library for a Plains, Island, Swamp, or Mountain card, put it onto the battlefield tapped, then shuffle. | $0.50 |
| Nature's Lore | 1 | 2 | Sorcery | Search your library for a Forest card, put it onto the battlefield, then shuffle. | $1.00 |
| Rampant Growth | 1 | 2 | Sorcery | Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. | $0.50 |
| **ENCHANTMENTS** | | | | | |
| Airbender Ascension | 1 | 2 | Enchantment | When Airbender Ascension enters, airbend up to one target creature you control. Whenever you airbend, put a quest counter on Airbender Ascension. At four or more quest counters, airbend up to one target creature you control at end step. | $1.00 |
| Earthbender Ascension | 1 | 3 | Enchantment | When Earthbender Ascension enters, earthbend 2, then search your library for a basic land card, put it onto the battlefield tapped, then shuffle. Landfall — put a +1/+1 counter on target creature. | $2.00 |
| Firebender Ascension | 1 | 2 | Enchantment | When Firebender Ascension enters, create a 2/2 red Soldier creature token with firebending 1. Whenever a creature you control attacks, put a quest counter on Firebender Ascension. At four or more quest counters, each attack trigger of creatures you control triggers an additional time. | $3.00 |
| Waterbender Ascension | 1 | 3 | Enchantment | Whenever a creature you control deals combat damage to a player, put a quest counter on Waterbender Ascension. At four or more quest counters, draw a card. Waterbend {4}: Creatures you control can't be blocked this turn. | $1.00 |
| Mystic Remora | 1 | 1 | Enchantment | Cumulative upkeep {1}. Whenever an opponent casts a noncreature spell, you may draw a card if they didn't pay Remora's tax. | $12.00 |
| The Legend of Roku // Avatar Roku | 1 | 4 | Enchantment — Saga // Legendary Creature — Dragon Avatar | I — Firebend 1 on target land. II — Draw a card. III — Create a 4/4 red Dragon Spirit creature token. // Avatar Roku has flying and firebending 4. | $1.00 |
| **LANDS** | | | | | |
| Blood Crypt | 1 | 0 | Land | As Blood Crypt enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {B} or {R}. | $12.00 |
| Breeding Pool | 1 | 0 | Land | As Breeding Pool enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {G} or {U}. | $12.00 |
| Godless Shrine | 1 | 0 | Land | As Godless Shrine enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {W} or {B}. | $12.00 |
| Hallowed Fountain | 1 | 0 | Land | As Hallowed Fountain enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {W} or {U}. | $12.00 |
| Overgrown Tomb | 1 | 0 | Land | As Overgrown Tomb enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {B} or {G}. | $12.00 |
| Sacred Foundry | 1 | 0 | Land | As Sacred Foundry enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {R} or {W}. | $12.00 |
| Steam Vents | 1 | 0 | Land | As Steam Vents enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {U} or {R}. | $12.00 |
| Stomping Ground | 1 | 0 | Land | As Stomping Ground enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {R} or {G}. | $12.00 |
| Temple Garden | 1 | 0 | Land | As Temple Garden enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {G} or {W}. | $12.00 |
| Watery Grave | 1 | 0 | Land | As Watery Grave enters, you may pay 2 life. If you do not, it enters tapped. {T}: Add {U} or {B}. | $12.00 |
| Command Tower | 1 | 0 | Land | {T}: Add one mana of any color in your commander's color identity. | $0.50 |
| Fabled Passage | 1 | 0 | Land | {T}, Sacrifice Fabled Passage: Search your library for a basic land card, put it onto the battlefield tapped, then shuffle. If you control four or more lands, it enters untapped instead. | $5.00 |
| Exotic Orchard | 1 | 0 | Land | {T}: Add one mana of any color among lands your opponents control. | $0.14 |
| Path of Ancestry | 1 | 0 | Land | {T}: Add one mana of any color in your commander's color identity. When you cast a creature spell, scry 1. | $0.50 |
| Cascading Cataracts | 1 | 0 | Land | {T}: Add {C}. {5}, {T}: Add {W}{U}{B}{R}{G}. | $3.00 |
| North Pole Gates | 1 | 0 | Land | North Pole Gates enters tapped. {T}: Add {W} or {U}. Sacrifice North Pole Gates: Draw a card. | $0.25 |
| Meditation Pools | 1 | 0 | Land | Meditation Pools enters tapped. {T}: Add {G} or {U}. Sacrifice Meditation Pools: Draw a card. | $0.25 |
| Kyoshi Village | 1 | 0 | Land | Kyoshi Village enters tapped. {T}: Add {G} or {W}. Sacrifice Kyoshi Village: Draw a card. | $0.25 |
| Airship Engine Room | 1 | 0 | Land | Airship Engine Room enters tapped. {T}: Add {U} or {R}. Sacrifice Airship Engine Room: Draw a card. | $0.25 |
| Boiling Rock Prison | 1 | 0 | Land | Boiling Rock Prison enters tapped. {T}: Add {B} or {R}. Sacrifice Boiling Rock Prison: Draw a card. | $0.25 |
| Sun-Blessed Peak | 1 | 0 | Land | Sun-Blessed Peak enters tapped. {T}: Add {R} or {W}. Sacrifice Sun-Blessed Peak: Draw a card. | $0.25 |
| Ba Sing Se | 1 | 0 | Legendary Land | {T}: Add {G}. When you tap Ba Sing Se for mana, earthbend 2 on target land you control. | $1.00 |
| Fire Nation Palace | 1 | 0 | Legendary Land | {T}: Add {R}. {2}{R}: Target creature you control gains firebending 4 until end of turn. | $1.00 |
| Forest | 4 | 0 | Basic Land — Forest | {T}: Add {G}. | $0.10 |
| Island | 4 | 0 | Basic Land — Island | {T}: Add {U}. | $0.10 |
| Mountain | 2 | 0 | Basic Land — Mountain | {T}: Add {R}. | $0.10 |
| Plains | 2 | 0 | Basic Land — Plains | {T}: Add {W}. | $0.10 |
| Swamp | 2 | 0 | Basic Land — Swamp | {T}: Add {B}. | $0.10 |

---

## Decklist

### Commander
1x Avatar Aang // Aang, Master of Elements

### Creatures
1x Aang, Swift Savior
1x Aang, at the Crossroads
1x Aang, the Last Airbender
1x Appa, Steadfast Guardian
1x Birds of Paradise
1x Earth King's Lieutenant
1x Fire Lord Zuko
1x Gran-Gran
1x Great Divide Guide
1x Haru, Hidden Talent
1x Hermitic Herbalist
1x Iroh, Grand Lotus
1x Katara, Water Tribe's Hope
1x Katara, the Fearless
1x Momo, Friendly Flier
1x North Pole Patrol
1x Sokka, Tenacious Tactician
1x Sun Warriors
1x The Lion-Turtle
1x Toph, the Blind Bandit
1x Toph, the First Metalbender
1x Uncle Iroh
1x Yue, the Moon Spirit
1x Zuko, Exiled Prince

### Artifacts
1x Arcane Signet
1x Barrels of Blasting Jelly
1x Chromatic Lantern
1x Lightning Greaves
1x Sol Ring
1x Swiftfoot Boots
1x Wayfarer's Bauble

### Instants
1x Airbender's Reversal
1x Airbending Lesson
1x An Offer You Can't Refuse
1x Counterspell
1x Cycle of Renewal
1x Deflecting Swat
1x Energybending
1x Enter the Avatar State
1x Generous Gift
1x Heroic Intervention
1x It'll Quench Ya!
1x Origin of Metalbending
1x Return to Nature
1x Swords to Plowshares

### Sorceries
1x Aang's Journey
1x Avatar's Wrath
1x Crashing Wave
1x Day of Black Sun
1x Earthbending Lesson
1x Farseek
1x Nature's Lore
1x Rampant Growth
1x Shared Roots
1x Spirit Water Revival
1x Waterbending Lesson

### Enchantments
1x Airbender Ascension
1x Earthbender Ascension
1x Firebender Ascension
1x Mystic Remora
1x The Legend of Roku // Avatar Roku
1x Waterbender Ascension

### Lands
1x Airship Engine Room
1x Ba Sing Se
1x Blood Crypt
1x Boiling Rock Prison
1x Breeding Pool
1x Cascading Cataracts
1x Command Tower
1x Exotic Orchard
1x Fabled Passage
1x Fire Nation Palace
4x Forest
1x Godless Shrine
1x Hallowed Fountain
1x Kyoshi Village
1x Meditation Pools
4x Island
2x Mountain
1x North Pole Gates
1x Overgrown Tomb
1x Path of Ancestry
2x Plains
1x Sacred Foundry
1x Steam Vents
1x Stomping Ground
1x Sun-Blessed Peak
2x Swamp
1x Temple Garden
1x Watery Grave

---

## Import list

Copy into [Archidekt](https://archidekt.com) or [Moxfield](https://moxfield.com). Mark **Avatar Aang** as commander after import.

```
1 Avatar Aang // Aang, Master of Elements
1 Aang, Swift Savior
1 Aang, at the Crossroads
1 Aang, the Last Airbender
1 Aang's Journey
1 Airbender Ascension
1 Airbender's Reversal
1 Airbending Lesson
1 Airship Engine Room
1 An Offer You Can't Refuse
1 Appa, Steadfast Guardian
1 Arcane Signet
1 Avatar's Wrath
1 Ba Sing Se
1 Barrels of Blasting Jelly
1 Birds of Paradise
1 Blood Crypt
1 Boiling Rock Prison
1 Breeding Pool
1 Cascading Cataracts
1 Chromatic Lantern
1 Command Tower
1 Counterspell
1 Crashing Wave
1 Cycle of Renewal
1 Day of Black Sun
1 Deflecting Swat
1 Earth King's Lieutenant
1 Earthbender Ascension
1 Earthbending Lesson
1 Energybending
1 Enter the Avatar State
1 Exotic Orchard
1 Fabled Passage
1 Farseek
1 Fire Lord Zuko
1 Fire Nation Palace
1 Firebender Ascension
4 Forest
1 Generous Gift
1 Godless Shrine
1 Gran-Gran
1 Great Divide Guide
1 Hallowed Fountain
1 Haru, Hidden Talent
1 Hermitic Herbalist
1 Heroic Intervention
1 Iroh, Grand Lotus
4 Island
1 It'll Quench Ya!
1 Katara, Water Tribe's Hope
1 Katara, the Fearless
1 Kyoshi Village
1 Lightning Greaves
1 Meditation Pools
1 Momo, Friendly Flier
2 Mountain
1 Mystic Remora
1 Nature's Lore
1 North Pole Gates
1 North Pole Patrol
1 Origin of Metalbending
1 Overgrown Tomb
1 Path of Ancestry
2 Plains
1 Rampant Growth
1 Return to Nature
1 Sacred Foundry
1 Shared Roots
1 Sokka, Tenacious Tactician
1 Sol Ring
1 Spirit Water Revival
1 Steam Vents
1 Stomping Ground
1 Sun Warriors
1 Sun-Blessed Peak
2 Swamp
1 Swiftfoot Boots
1 Swords to Plowshares
1 Temple Garden
1 The Legend of Roku // Avatar Roku
1 The Lion-Turtle
1 Toph, the Blind Bandit
1 Toph, the First Metalbender
1 Uncle Iroh
1 Waterbender Ascension
1 Waterbending Lesson
1 Watery Grave
1 Wayfarer's Bauble
1 Yue, the Moon Spirit
1 Zuko, Exiled Prince
```

