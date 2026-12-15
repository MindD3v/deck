# The Hobbit: Mechanic Prominence in My Collection

Source document for building a Hobbit-themed EDH deck from owned cards.

**Collection scope:** `ManaBox_Collection.csv`, **binder rows only** (`Binder Type = binder`). Cards sitting in existing decks (`Binder Type = deck`) are excluded — those are already committed elsewhere.

After that filter: **1,739 binder rows**, **1,301 unique card names**, **2,898 total copies**. Because Commander is singleton, every figure below counts unique names, not copies.

**Conclusion up front:** build **Boros (R/W) Dwarves around Storied**, with hone counters and Equipment as the sub-theme, commanded by **Thorin Oakenshield**. Storied still looks like the *smallest* mechanic by raw card count and is still the only one the binder pool can support as a focused deck. The main new constraint vs earlier drafts is the **mana base** — only 29 Boros-legal lands sit in binders.

---

## 1. The six mechanics

Three new, three returning. Rules text from the [official mechanics article](https://magic.wizards.com/en/news/feature/the-hobbit-mechanics) and [release notes](https://magic.wizards.com/en/news/feature/the-hobbit-release-notes).

**Storied** (new keyword ability). You gain the *enduring story* designation once you control a permanent with storied plus three or more permanents that are legendary, Sagas, and/or artifacts. Two rulings matter for deckbuilding:

- Once gained, enduring story lasts **the rest of the game** and cannot be removed, even if you lose the storied permanent.
- A single permanent counts **only once**, so a legendary artifact is one enabler, not two.

**Recruit** (new keyword action). Draw a card, then discard a card. If the discarded card was nonland, create a 1/1 white Human Soldier token. Essentially connive that goes wide instead of tall.

**Hone counters** (new). Each hone counter on an Equipment grants +1/+0 to the equipped creature. Counters can sit on *any* Equipment, not just ones that mention hone.

**Adventure** (returning, the set's headline mechanic). Cast the Adventure half, exile it, cast the permanent later.

**Amass** (returning). Now builds Goblin Armies rather than Orcs. Mixing amass Goblins and amass Orcs produces a Goblin Orc Army.

**Landfall** (returning). Triggers whenever a land you control enters, from any source.

---

## 2. Raw prominence is misleading

| Mechanic | Unique cards | Total copies | Copies per card |
| --- | --- | --- | --- |
| Landfall | 22 | 69 | 3.14 |
| Amass | 21 | 52 | 2.48 |
| Adventure | 18 | 49 | 2.72 |
| Storied | 8 | 23 | 2.88 |
| Recruit | 7 | 19 | 2.71 |
| Hone | 1 | 2 | 2.00 |

By this table Landfall and Amass look like the obvious picks. They are not, for two reasons.

**Duplicates inflate the leaders.** Landfall's 69 copies still lean on a handful of heavily-duplicated names — `Gladiolus Amicitia` x9, `Rabaroo Troop` x7, `Mirkwood Meditator` x7. In singleton those collapse into a few deck slots. Landfall still has the worst copies-per-card ratio at 3.14.

**Raw counts ignore color.** A mechanic spread across three colors cannot go in one deck. That is the decisive filter.

---

## 3. Color coherence reverses the ranking

Color identity of the unique binder cards owned per mechanic:

| Mechanic | Color spread | Playable in one deck? |
| --- | --- | --- |
| **Storied** | W 3, R 3, RW 2 | **Yes — all 8 fit Boros** |
| Hone | RW 1 | Yes — same colors as Storied |
| Recruit | W 4, U 2, UW 1 | Partly — Azorius; only 4 of 7 are Boros-legal |
| Amass | B 10, R 6, U 2, BR 2, BU 1 | No — Grixis lean; only 6 of 21 fit Boros |
| Adventure | U 5, B 4, R 3, W 3, BW 1, GU 1, G 1 | No — five-color spread; 6 of 18 fit Boros |
| Landfall | G 10, GU 3, GR 2, W 2, R 2, U 2, GUW 1 | No — Green-dominant; only 4 of 22 fit Boros |

Amass is still a large binder package, but it is a Grixis package. Landfall is Green. Adventure has no color focus — it appears everywhere, which makes it a poor deck identity.

Storied is still the only mechanic where **100% of what I own in binders fits in a single two-color identity.** All eight cards are legendary Dwarves.

---

## 4. Why Storied wins

### The eight Storied cards, all in binders

| Card | Cost | Colors | Payoff while you have an enduring story |
| --- | --- | --- | --- |
| Dáin, Lord of the Iron Hills | {1}{W} | W | Creatures can't attack you unless controller pays {1} each |
| Óin the Brave | {1}{R} | R | +1/+0 and haste; also a repeatable loot outlet |
| Thorin Oakenshield | {R}{W} | RW | Artifacts and creatures you control have ward {1} |
| Ori, Keeper of Songs | {2}{W} | W | +1/+0 and vigilance |
| Bombur, Gentle Dreamer | {2}{R} | R | Untaps normally (drawback card, weakest of the eight) |
| Fíli the Pathfinder | {3}{W} | W | Creatures get +1/+1; makes a 2/2 Dwarf per nontoken Dwarf |
| Balin, Loremaster | {3}{R}{R} | R | Wheel on every Dwarf ETB, then damage each opponent |
| Bifur, Melodic Rider | {4}{R/W}{R/W} | RW | Dwarf triggered abilities trigger twice |

### The enabler condition is still easy

Storied needs three artifacts, legendary permanents, or Sagas on board. Within Boros color identity the binder pool has **183 non-land cards that qualify**:

- 102 artifacts
- 89 legendary permanents
- 11 Sagas

That is nearly three times the ~63 non-land slots in a Commander deck. Turning storied on is not a deckbuilding constraint — it is nearly automatic, and once on it is permanent for the rest of the game.

### Tribal depth is already there

**25 Dwarves** in Boros identity in binders, **17 of them legendary** (Hobbit company plus extras like `Giott, King of the Dwarves`, `Gimli, Counter of Kills`, `Tataru Taru`). `Fíli the Pathfinder`, `Balin, Loremaster`, and `Bifur, Melodic Rider` all reward Dwarves specifically, so the tribe and the mechanic are the same cards.

---

## 5. Hone and Equipment as the sub-theme

`Dwalin, Weaponmaster` ({1}{R/W}, first strike) puts a hone counter on **each** Equipment I control whenever it enters or attacks. It is still my only hone card, but it points at a real pool: **38 Boros-legal Equipment in binders**, including `Umezawa's Jitte`, `Lightning Greaves`, `Colossus Hammer`, `Blade of Selves`, `Sword of Truth and Justice`, `Long-Lost Lances`, `Dwarven Mattock`, and `The Black Arrow`.

Notable Equipment that are **not** available under this scope (they live in deck binders): `Skullclamp`, `Sword of the Animist`, `Swiftfoot Boots`, `Darksteel Plate`.

Two useful overlaps:

- Equipment are artifacts, so every Equipment is simultaneously a Storied enabler. The sub-theme feeds the main theme at no cost.
- `Dáin Ironfoot` ({2}{R}) creates an Axe Equipment token on ETB and grants double strike to equipped attackers, bridging Dwarves, Equipment, and hone.

---

## 6. Commander options

**Primary: Thorin Oakenshield** ({R}{W}, 3/2, trample, storied, "artifacts and creatures you control have ward {1}"). Two mana, both colors, on-theme as the leader of the company, and the ward blanket protects an Equipment-heavy board from targeted removal. Cheap enough to redeploy after removal.

Alternatives worth considering (all in binders):

- **Bifur, Melodic Rider** ({4}{R/W}{R/W}) — doubles every Dwarf triggered ability, the strongest raw payoff, but six mana is a slow commander.
- **Dáin Ironfoot** ({2}{R}) — best fit if the deck leans Equipment/hone over Storied, though mono-red identity would lock out the four White storied Dwarves.
- **Balin, Loremaster** ({3}{R}{R}) — a wheel engine on every Dwarf ETB plus reach as a damage source, but the mandatory-feel discard needs a graveyard payoff to be safe.

`Gimli of the Glittering Caves` is owned but sits in the **Riders of Rohan** deck binder, so it is out of scope here.

---

## 7. Buildability check

| Requirement | Needed | Owned (Boros-legal, binder, unique) |
| --- | --- | --- |
| Non-land cards | ~63 | 470 |
| Lands | ~36 | **29** |
| Removal | 8–10 | 113 |
| Card draw | 8–10 | 72 |
| Ramp | 8–10 | 54 |

Spells, interaction, and ramp are still plentiful from binders alone. I own **148** unique HOB/HOC cards in binders, **65** of which are Boros-legal.

**The thin spot is the mana base.** 29 Boros-legal lands is short of a typical 36-land EDH shell. Binders do include `Command Tower`, `Iron Hills`, `Fields of Strife`, `Sun-Blessed Peak`, `Wind-Scarred Crag`, `Rabanastre, Royal City`, `Mines of Moria`, `Dragon-Cursed Halls`, and basics — but shock/check duals like `Sacred Foundry`, `Clifftop Retreat`, and `Battlefield Forge` (plus every `Sol Ring`) are locked in other decks. Expect either a basics-heavy mana base, a short buy list for fixing, or a conscious exception to pull lands/rocks from a deck binder.

---

## 8. Open questions before building

1. **Strict binder-only, or allow pulling staples from deck binders / a short buy list?** Mechanics and creatures are fine binder-only; lands and a few Equipment/rocks are where the scope hurts.
2. **Power level target** — casual/precon-adjacent, or tuned? This decides whether `Bombur, Gentle Dreamer` (a drawback card) and similar filler make the cut.
3. **Storied-first or Equipment-first?** Both work with Thorin. Storied-first plays more legendary permanents and Sagas; Equipment-first plays more artifacts and leans on Dwalin and Dáin Ironfoot. Storied-first is still recommended — the enabler pool is deeper, and the Equipment staples are thinner once decks are excluded.
