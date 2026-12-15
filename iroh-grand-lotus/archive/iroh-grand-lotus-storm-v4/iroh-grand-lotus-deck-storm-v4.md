# Iroh, Grand Lotus EDH Deck — Storm V4

## Deck Intent and Summary

This is a **spell-slinger storm** deck built around **Iroh, Grand Lotus**. V4 addresses the three largest structural gaps from V3: zero rituals, a cantrip shortfall, and no scalable finisher.

The game plan is to generate explosive turns by chaining cheap instants and sorceries, fueled by a now-complete mana engine. Iroh's built-in flashback provides an always-available Past in Flames on your turn — every non-Lesson instant and sorcery in the graveyard is replayable at its mana cost, and every Lesson has flashback {1}. A single storm turn can chain the same cantrips and rituals multiple times from the graveyard.

The four core storm components are fully assembled in V4:

- **Mana engine**: **Storm-Kiln Artist** (Treasure per spell/copy), **Goblin Electromancer** and **Baral, Chief of Compliance** (cost reduction), and a four-card burst-mana ritual package — **Seething Song**, **Pyretic Ritual**, **Desperate Ritual**, and **Jeska's Will**. Rituals inject mana surplus at the start of a chain rather than waiting for Treasures, enabling 15+ spell turns on the go-off turn.
- **Draw engine**: **Archmage Emeritus** (draw per spell/copy), **Secrets of the Dead** (draw when casting from graveyard), seven cantrips (**Brainstorm**, **Ponder**, **Gitaxian Probe**, **Manamorphose**, **Consider**, **Opt**, **Preordain**), and wheels (**Windfall**, **Wheel of Misfortune**) to refill and dig before the chain.
- **Recursion**: **Iroh** (built-in flashback each turn) and **Underworld Breach** (escape from graveyard) let you replay key spells and extend the chain indefinitely.
- **Finishers**: **Grapeshot** and **Brain Freeze** (storm) plus **Aetherflux Reservoir** — geometric life gain (1+2+3...+N) and a Pay-50 kill at storm count ~7–9 from any opponent life total. Aetherflux ends the ~40 storm-count dependency that Grapeshot alone required.

Copy effects (**Dualcaster Mage**, **Twinflame**, **Veyran, Voice of Duality**) multiply triggers and storm count. The Dualcaster + Twinflame infinite combo remains intact for guaranteed wins with Guttersnipe or Coruscation Mage on the board.

Counterspells are trimmed from 11 to 6 — Counterspell, Swan Song, Arcane Denial, An Offer You Can't Refuse, Remand, and It'll Quench Ya! (Lesson) — ending the control/storm identity conflict. **Beast Within** and **Nature's Claim** provide instant-speed answers to any permanent including Narset, Parter of Veils, which previously had no dedicated answer.

## EDH Win Condition

- **Primary — Aetherflux Reservoir**: Chain spells through a storm turn, gaining geometric life (1 life for the 1st spell, 2 for the 2nd, 3 for the 3rd...). At storm count 10 the deck has gained 55 life; at storm count ~14–15 it can fire the 50-damage ability twice. This kills at any opponent life total and does not require unrealistic spell counts.
- **Secondary — Storm finish**: Resolve **Grapeshot** or **Brain Freeze** with a high storm count. **Guttersnipe** (2 damage per spell to each opponent) and **Coruscation Mage** (1 damage per noncreature spell) provide chip damage over 1–2 big turns, bringing opponents into Grapeshot range. **Brain Freeze** mills each opponent 3 × (storm count + 1) cards per copy.
- **Infinite combo**: **Dualcaster Mage** + **Twinflame** + **Guttersnipe** or **Coruscation Mage** → infinite token loop → infinite spell triggers → infinite damage. **Storm-Kiln Artist** generates infinite Treasures and **Archmage Emeritus** draws infinite cards when all three are on the battlefield.
- **Recursion extension**: Iroh's flashback and **Underworld Breach** reuse spells from the graveyard to extend chains and set up another storm turn if the first attempt falls short.

## Commander

**Iroh, Grand Lotus** (TLA) 227

## Card Table

| Name of the Card | Quantity | CMC | Card Type | Effects | Price (TCGPlayer) |
|------------------|----------|-----|-----------|---------|-------------------|
| Iroh, Grand Lotus | 1 | 4 | Legendary Creature | Firebending 2. During your turn, each non-Lesson instant and sorcery card in your graveyard has flashback. The flashback cost is equal to that card's mana cost. During your turn, each Lesson card in your graveyard has flashback {1}. | $0.27 |
| Abandon Attachments | 1 | 2 | Instant | Destroy target artifact or enchantment. Draw a card. | $0.25 |
| Accumulate Wisdom | 1 | 2 | Instant — Lesson | Look at the top three cards of your library. Put one into your hand and the rest on the bottom in any order. Put each of those cards into your hand instead if there are three or more Lesson cards in your graveyard. | $0.45 |
| Aetherflux Reservoir | 1 | 4 | Artifact | Whenever you cast a spell, you gain 1 life for each spell you've cast this turn. Pay 50 life: Aetherflux Reservoir deals 50 damage to any target. | $21.65 |
| Alchemist's Refuge | 1 | 0 | Land | {T}: Add {C}. {G}{U}, {T}: You may cast spells this turn as though they had flash. | $0.85 |
| An Offer You Can't Refuse | 1 | 1 | Instant | Counter target noncreature spell. Its controller creates two Treasure tokens. | $2.54 |
| Arcane Denial | 1 | 2 | Instant | Counter target spell. Its controller may draw up to two cards at the beginning of the next turn's upkeep. You draw a card at the beginning of the next turn's upkeep. | $2.29 |
| Arcane Signet | 1 | 2 | Artifact | {T}: Add one mana of any color in your commander's color identity. | $0.47 |
| Archmage Emeritus | 1 | 4 | Creature | Magecraft — Whenever you cast or copy an instant or sorcery spell, draw a card. | $2.00 |
| Balmor, Battlemage Captain | 1 | 2 | Legendary Creature | Flying. Whenever you cast an instant or sorcery spell, creatures you control get +1/+0 and gain trample until end of turn. | $0.22 |
| Baral, Chief of Compliance | 1 | 2 | Legendary Creature | Instant and sorcery spells you cast cost {1} less to cast. Whenever a spell or ability you control counters a spell, you may draw a card. If you do, discard a card. | $2.39 |
| Beast Within | 1 | 3 | Instant | Destroy target permanent. Its controller creates a 3/3 green Beast creature token. | $0.71 |
| Blasphemous Act | 1 | 9 | Sorcery | This spell costs {1} less to cast for each creature on the battlefield. Blasphemous Act deals 13 damage to each creature. | $0.99 |
| Brain Freeze | 1 | 2 | Instant | Target player mills three cards. Storm (When you cast this spell, copy it for each spell cast before it this turn. You may choose new targets for the copies.) | $8.89 |
| Brainstorm | 1 | 1 | Instant | Draw three cards, then put two cards from your hand on top of your library in any order. | $1.39 |
| Breeding Pool | 1 | 0 | Land | As Breeding Pool enters, you may pay 2 life. If you don't, it enters tapped. {T}: Add {G} or {U}. | $12.50 |
| Cephalid Coliseum | 1 | 0 | Land | {T}: Add {U}. This land deals 1 damage to you. Threshold — {U}, {T}, Sacrifice Cephalid Coliseum: Target player draws three cards, then discards three cards. Activate only if seven or more cards are in your graveyard. | $0.30 |
| Chakra Meditation | 1 | 3 | Enchantment | When this enchantment enters, return up to one target instant or sorcery card from your graveyard to your hand. Whenever you cast an instant or sorcery spell, draw a card, then discard a card unless there are three or more Lesson cards in your graveyard. | $0.46 |
| Combustion Technique | 1 | 2 | Instant — Lesson | Combustion Technique deals damage equal to 2 plus the number of Lesson cards in your graveyard to target creature. If that creature would die this turn, exile it instead. | $0.30 |
| Command Tower | 1 | 0 | Land | {T}: Add one mana of any color in your commander's color identity. | $0.30 |
| Consider | 1 | 1 | Instant | Surveil 1. (Look at the top card of your library. You may put it into your graveyard.) Draw a card. | $0.30 |
| Coruscation Mage | 1 | 2 | Creature | Offspring {2}. Whenever you cast a noncreature spell, Coruscation Mage deals 1 damage to each opponent. | $1.05 |
| Counterspell | 1 | 2 | Instant | Counter target spell. | $0.25 |
| Desperate Ritual | 1 | 2 | Instant | Add {R}{R}{R}. Splice onto Arcane {1}{R} (As you cast an Arcane spell, you may reveal this card from your hand and pay its splice cost. If you do, add this card's effects to that spell.) | $4.44 |
| Dualcaster Mage | 1 | 3 | Creature | Flash. When Dualcaster Mage enters, copy target instant or sorcery spell. You may choose new targets for the copy. | $4.71 |
| Elemental Teachings | 1 | 5 | Instant | Search your library for up to four land cards with different names and reveal them. An opponent chooses two of those cards. Put the chosen cards into your graveyard and the rest onto the battlefield tapped, then shuffle. | $0.40 |
| Environmental Sciences | 1 | 2 | Sorcery — Lesson | Search your library for a basic land card, reveal it, put it into your hand, then shuffle. You gain 2 life. | $0.29 |
| Exotic Orchard | 1 | 0 | Land | {T}: Add one mana of any color that a land an opponent controls could produce. | $0.26 |
| Farseek | 1 | 2 | Sorcery | Search your library for a Plains, Island, Swamp, or Mountain card, put it onto the battlefield tapped, then shuffle. | $0.68 |
| Firebending Lesson | 1 | 1 | Instant — Lesson | Firebending Lesson deals 2 damage to target creature. Kicker {4}: If kicked, it deals 5 damage instead. | $0.22 |
| Forest | 6 | 0 | Basic Land | Basic Land — Forest. {T}: Add {G}. | $0.15 (each) |
| Fractal Summoning | 1 | X+2 | Sorcery — Lesson | Create a 0/0 green and blue Fractal creature token. Put X +1/+1 counters on it. | $0.01 |
| Frantic Search | 1 | 3 | Instant | Draw two cards, then discard two cards. Untap up to three lands. | $0.49 |
| Gitaxian Probe | 1 | 1 | Sorcery | ({U/P} can be paid with either {U} or 2 life.) Look at target player's hand. Draw a card. | $3.74 |
| Goblin Electromancer | 1 | 2 | Creature | Instant and sorcery spells you cast cost {1} less to cast. | $0.20 |
| Grapeshot | 1 | 2 | Sorcery | Grapeshot deals 1 damage to any target. Storm (When you cast this spell, copy it for each spell cast before it this turn. You may choose new targets for the copies.) | $0.35 |
| Guttersnipe | 1 | 3 | Creature | Whenever you cast an instant or sorcery spell, Guttersnipe deals 2 damage to each opponent. | $0.26 |
| Introduction to Annihilation | 1 | 5 | Sorcery — Lesson | Exile target nonland permanent. Its controller draws a card. | $0.27 |
| Iroh's Demonstration | 1 | 2 | Sorcery — Lesson | Choose one — • Iroh's Demonstration deals 1 damage to each creature your opponents control. • Iroh's Demonstration deals 4 damage to target creature. | $0.32 |
| Island | 6 | 0 | Basic Land | Basic Land — Island. {T}: Add {U}. | $0.05 (each) |
| It'll Quench Ya! | 1 | 2 | Instant — Lesson | Counter target spell unless its controller pays {2}. | $0.23 |
| Jeska's Will | 1 | 3 | Sorcery | Choose one. If you control a commander as you cast this spell, you may choose both instead. • Add {R} for each card in target opponent's hand. • Exile the top three cards of your library. You may play them this turn. | $43.85 |
| Karplusan Forest | 1 | 0 | Land | {T}: Add {C}. {T}: Add {R} or {G}. Karplusan Forest deals 1 damage to you. | $0.49 |
| Ketria Triome | 1 | 0 | Land | Ketria Triome enters tapped. {T}: Add {G}, {U}, or {R}. Cycling {3} ({3}, Discard this card: Draw a card.) | $16.99 |
| Lightning Greaves | 1 | 2 | Artifact — Equipment | Equipped creature has haste and shroud. Equip {0}. | $4.99 |
| Manamorphose | 1 | 2 | Instant | Add two mana in any combination of colors. Draw a card. | $5.02 |
| Merchant Scroll | 1 | 2 | Sorcery | Search your library for a blue instant card, reveal it, put it into your hand, then shuffle. | ~$1.50 |
| Mind Stone | 1 | 2 | Artifact | {T}: Add {C}. {1}, {T}, Sacrifice Mind Stone: Draw a card. | ~$0.50 |
| Mountain | 7 | 0 | Basic Land | Basic Land — Mountain. {T}: Add {R}. | $0.11 (each) |
| Mystical Tutor | 1 | 1 | Instant | Search your library for an instant or sorcery card, reveal it, then shuffle and put that card on top. | $14.79 |
| Nature's Claim | 1 | 1 | Instant | Destroy target artifact or enchantment. Its controller gains 4 life. | $0.15 |
| Nature's Lore | 1 | 2 | Sorcery | Search your library for a Forest card, put that card onto the battlefield, then shuffle. | $2.93 |
| Opt | 1 | 1 | Instant | Scry 1, then draw a card. | ~$0.10 |
| Ponder | 1 | 1 | Sorcery | Look at the top three cards of your library, then put them back in any order. You may shuffle. Draw a card. | $1.54 |
| Preordain | 1 | 1 | Sorcery | Scry 2, then draw a card. | $0.61 |
| Pyretic Ritual | 1 | 2 | Instant | Add {R}{R}{R}. | $11.46 |
| Rejuvenating Springs | 1 | 0 | Land | This land enters tapped unless you have two or more opponents. {T}: Add {G} or {U}. | $6.44 |
| Remand | 1 | 2 | Instant | Counter target spell. If that spell is countered this way, put it into its owner's hand instead of into that player's graveyard. Draw a card. | ~$2.00 |
| Riverpyre Verge | 1 | 0 | Land | {T}: Add {R}. {T}: Add {U}. Activate only if you control an Island or a Mountain. | $23.66 |
| Secrets of the Dead | 1 | 3 | Enchantment | Whenever you cast a spell from your graveyard, draw a card. | $0.68 |
| Seething Song | 1 | 3 | Instant | Add {R}{R}{R}{R}{R}. | $8.99 |
| Shivan Reef | 1 | 0 | Land | {T}: Add {C}. {T}: Add {U} or {R}. Shivan Reef deals 1 damage to you. | $0.40 |
| Sol Ring | 1 | 1 | Artifact | {T}: Add {C}{C}. | $1.50 |
| Solve the Equation | 1 | 3 | Sorcery | Search your library for an instant or sorcery card, reveal it, put it into your hand, then shuffle. | $3.00 |
| Solstice Revelations | 1 | 3 | Instant — Lesson | Exile cards from the top of your library until you exile a nonland card. You may cast that card without paying its mana cost if the spell's mana value is less than the number of Mountains you control. If you don't cast that card this way, put it into your hand. Flashback {6}{R}. | $0.26 |
| Spire Garden | 1 | 0 | Land | This land enters tapped unless you have two or more opponents. {T}: Add {R} or {G}. | $5.00 |
| Stomping Ground | 1 | 0 | Land | As Stomping Ground enters, you may pay 2 life. If you don't, it enters tapped. {T}: Add {R} or {G}. | $9.25 |
| Storm-Kiln Artist | 1 | 4 | Creature | This creature gets +1/+0 for each artifact you control. Magecraft — Whenever you cast or copy an instant or sorcery spell, create a Treasure token. | $2.67 |
| Swan Song | 1 | 1 | Instant | Counter target enchantment, instant, or sorcery spell. Its controller creates a 2/2 blue Bird creature token with flying. | $8.49 |
| Swiftfoot Boots | 1 | 2 | Artifact — Equipment | Equipped creature has haste and hexproof. Equip {1}. | $1.95 |
| Talisman of Creativity | 1 | 2 | Artifact | {T}: Add {C}. {T}: Add {U} or {R}. This artifact deals 1 damage to you. | $3.07 |
| Talisman of Curiosity | 1 | 2 | Artifact | {T}: Add {C}. {T}: Add {G} or {U}. This artifact deals 1 damage to you. | $0.35 |
| Thornspire Verge | 1 | 0 | Land | {T}: Add {R}. {T}: Add {G}. Activate only if you control a Mountain or a Forest. | $6.21 |
| Three Visits | 1 | 2 | Sorcery | Search your library for a Forest card, put that card onto the battlefield, then shuffle. | $8.40 |
| Training Center | 1 | 0 | Land | This land enters tapped unless you have two or more opponents. {T}: Add {U} or {R}. | $13.80 |
| Twinflame | 1 | 2 | Sorcery | Strive — This spell costs {2}{R} more to cast for each target beyond the first. Choose any number of target creatures you control. For each of them, create a token that's a copy of that creature with haste. Exile those tokens at the beginning of the next end step. | ~$1.50 |
| Underworld Breach | 1 | 2 | Enchantment | Each nonland card in your graveyard has escape. The escape cost is equal to the card's mana cost plus exile three other cards from your graveyard. At the beginning of the end step, sacrifice this enchantment. | $6.49 |
| Veil of Summer | 1 | 1 | Instant | Draw a card if an opponent has cast a blue or black spell this turn. Spells you control can't be countered this turn. You and permanents you control gain hexproof from blue and from black until end of turn. | $7.97 |
| Veyran, Voice of Duality | 1 | 3 | Legendary Creature | Magecraft — Whenever you cast or copy an instant or sorcery spell, Veyran gets +1/+1 until end of turn. If casting or copying an instant or sorcery spell causes a triggered ability of a permanent you control to trigger, that ability triggers an additional time. | $7.43 |
| Waterbending Lesson | 1 | 4 | Sorcery — Lesson | Draw three cards. Then discard a card unless you waterbend {2}. (While paying a waterbend cost, you can tap your artifacts and creatures to help. Each one pays for {1}.) | $0.20 |
| Wheel of Misfortune | 1 | 3 | Sorcery | Each player secretly chooses a number 0 or greater, then all players reveal those numbers simultaneously. Wheel of Misfortune deals damage equal to the highest number to each player who chose that number. Each player who didn't choose the lowest number discards their hand, then draws seven cards. | $7.47 |
| Willowrush Verge | 1 | 0 | Land | {T}: Add {U}. {T}: Add {G}. Activate only if you control a Forest or an Island. | $12.14 |
| Windfall | 1 | 3 | Sorcery | Each player discards their hand, then draws cards equal to the greatest number of cards a player discarded this way. | $4.30 |
| Yavimaya Coast | 1 | 0 | Land | {T}: Add {C}. {T}: Add {G} or {U}. Yavimaya Coast deals 1 damage to you. | $0.35 |
