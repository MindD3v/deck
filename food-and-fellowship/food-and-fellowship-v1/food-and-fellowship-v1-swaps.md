# Food and Fellowship — v1 Upgrade Swaps

**Commanders:** [Frodo, Adventurous Hobbit](https://scryfall.com/search?q=Frodo%2C+Adventurous+Hobbit) // [Sam, Loyal Attendant](https://scryfall.com/search?q=Sam%2C+Loyal+Attendant)  
**Baseline list:** [food-and-fellowship-v1.md](food-and-fellowship-v1.md)  
**Upgraded list:** [food-and-fellowship-v2.md](../food-and-fellowship-v2/food-and-fellowship-v2.md)  
**Collection source:** [ManaBox_Collection.csv](../../ManaBox_Collection.csv) — **binder rows only** (`Binder Type = binder`)

---

## Goals and methodology


| Setting         | Decision                                                                     |
| --------------- | ---------------------------------------------------------------------------- |
| **Power level** | Budget **Bracket 3** (**$50 max** on singles — **~$35 spent**, purchases complete) |
| **Posture**     | Binder + Secret Lair + purchased singles + Abzan shocks sleeved; remaining Tier D optional |
| **Theme**       | **Balanced** — cut clear dead weight; prefer LTR/Hobbit adds from collection |
| **Deck size**   | Stay at **98 mainboard + 2 commanders** — every add is a **1-for-1** cut     |
| **Land count**  | Restored to **38** (F8 Forest + F9 Swamp for Lobelia / Gwaihir)              |


Swaps prioritize:

1. **Food density and multipliers** (Peregrin Took, Academy Manufactor, Meriadoc)
2. **Card draw** (Trail of Crumbs, Belladonna Took, Cooking Campsite)
3. **Drain / sacrifice value** (Al Bhed Salvagers, Cauldron Familiar, Scavenging Ooze)
4. **Ramp and fixing** (Delighted Halfling, Rampant Growth)
5. **Interaction gaps** (Nature's Claim, Prismatic Ending)

**Synergy heuristic:** EDHRec synergy = (% decks with card for Frodo/Sam) − (% decks with card in Abzan). High positive synergy = defines the Food/lifegain plan, not just a good-stuff staple.

---

## Online research summary


| Source               | Link                                                                                                                                                       | Key takeaways                                                                                                                                   |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| EDHREC Precon Primer | [Food and Fellowship - Precon Primer](https://edhrec.com/articles/food-and-fellowship-precon-primer)                                                       | Sam is the real engine; protect him; deck lacks draw outside Frodo                                                                              |
| EDHREC Upgrade Guide | [Food and Fellowship - Precon Upgrade Guide](https://edhrec.com/articles/food-and-fellowship-precon-upgrade-guide)                                         | Adds Manufactor, Trail of Crumbs, Peregrin Took, Gyome, Bogbeast; cuts Treefolk, Call for Unity, Eagles, Crypt Incursion, Mentor, Hithlain Rope |
| EDHREC Precon page   | [Frodo precon upgrades](https://edhrec.com/precon/food-and-fellowship/frodo-adventurous-hobbit)                                                            | Category cut/add suggestions                                                                                                                    |
| Draftsim             | [19 Easy Changes](https://draftsim.com/food-and-fellowship-upgrade-guide/)                                                                                 | Cauldron Familiar, Battle of Bywater, budget Food staples                                                                                       |
| Card Kingdom         | [LTC Food and Fellowship upgrade](https://blog.cardkingdom.com/the-lord-of-the-rings-tales-of-middle-earth-food-and-fellowship-precon-upgrade-guide/)      | Mondrak as budget Doubling Season; Tireless Tracker + Manufactor                                                                                |
| TCGplayer            | [LOTR upgrade guide](https://www.tcgplayer.com/content/article/LOTR-Food-and-Fellowship-MTG-Commander-Upgrade-Guide/a045411c-4407-40c6-affc-91cbde928f5a/) | Witch of the Moors, Nadier's Nightblade, Gyome                                                                                                  |
| Cool Stuff Inc       | [Samwise Gamgee's Book of Legends](https://www.coolstuffinc.com/a/matthewlotti-07062023-samwise-gamgees-book-of-legends)                                   | On-theme LTR Food options (Meriadoc, Peregrin, Samwise Gamgee)                                                                                  |


**EDHRec top synergy adds (budget-friendly):**

- Academy Manufactor (~64% of Frodo/Sam decks)
- Trail of Crumbs, Peregrin Took, Gyome Master Chef, Blossoming Bogbeast
- Cauldron Familiar, Scavenging Ooze
- Meriadoc Brandybuck (on-theme LTR)

**Splurge tier:** see **Tier D** below (Anointed Procession, fetches, etc.). Abzan shocks + Exquisite Blood already applied.

---

## Collection scan (binder adds)

Verified in `ManaBox_Collection.csv` with `Binder Type = binder`:


| Add                                         | Binder                | Qty     | Notes                                |
| ------------------------------------------- | --------------------- | ------- | ------------------------------------ |
| Peregrin Took                               | Bulk (Chocobo)        | 1       | LTR — token doubler for Food         |
| Meriadoc Brandybuck                         | Bulk (Chocobo)        | 1       | LTR — Food on Halfling attack        |
| Delighted Halfling                          | Cactuar Binder        | 1       | LTR — ramp for legends (Sam/Frodo)   |
| Rampant Growth                              | Cactuar Binder        | 1       | TDC — land ramp                      |
| Nature's Claim                              | SLD                   | 1       | foil — artifact/enchantment + 4 life |
| Belladonna Took                             | The Hobbit            | 1       | HOB — token/lifegain/draw engine     |
| Al Bhed Salvagers                           | FIN Bulk / FIN Binder | 4 total | use 1 copy — drain on artifact death |
| Sidequest: Catch a Fish // Cooking Campsite | FIN Bulk / FIN Binder | 3 total | use 1 copy — Food + card selection   |
| Prismatic Ending                            | SLD                   | 1       | foil — flexible removal              |


**Not in binders (purchase tier):** Academy Manufactor, Trail of Crumbs, Cauldron Familiar, Scavenging Ooze, Blossoming Bogbeast, Gyome Master Chef

**Excluded:** Vito, Thorn of the Dusk Rose — committed to Y'shtola deck, not in binders.

---

## Primary swap table (15 swaps)

### Tier A — from binders ($0)


| #   | Remove                    | Add                                             | Owned?               | Why cut                                                           | Why add                                                               |
| --- | ------------------------- | ----------------------------------------------- | -------------------- | ----------------------------------------------------------------- | --------------------------------------------------------------------- |
| 1   | Crypt Incursion           | **Peregrin Took**                               | Yes — Bulk (Chocobo) | Narrow graveyard hate; weak vs non-recursion strategies           | Doubles every token with extra Food; core EDHRec staple               |
| 2   | Mentor of the Meek        | **Meriadoc Brandybuck**                         | Yes — Bulk (Chocobo) | Awkward draw tax; needs 2-power creatures + spare mana            | On-theme Food on Halfling attacks; stacks with Sam/Frodo/Pippin       |
| 3   | Butterbur, Bree Innkeeper | **Delighted Halfling**                          | Yes — Cactuar Binder | Slow 4-drop backup Food maker; redundant once engine is online    | {T} ramp; makes legendary spells uncounterable — protects Sam         |
| 4   | Harmonize                 | **Rampant Growth**                              | Yes — Cactuar Binder | 4 CMC sorcery draw is slow; Dawn of Hope / Frodo cover draw later | 2 CMC ramp; smoother Sam on turn 4 after land drop                    |
| 5   | Go for the Throat         | **Nature's Claim**                              | Yes — SLD foil       | Third creature-only removal; deck already has Swords/Path/Mortify | 1 CMC artifact/enchantment answer; controller gains 4 life (synergy)  |
| 6   | Call for Unity            | **Belladonna Took**                             | Yes — The Hobbit     | Revolt counter engine is too slow; +1/+1 once per turn cycle      | Token → life → draw → team counters; rewards Food/Halfling tokens     |
| 7   | Hithlain Rope             | **Al Bhed Salvagers**                           | Yes — FIN Binder     | Group-hug ramp/draw gives away value; Manufactor line replaces it | Drain when Food is sacrificed or dies; aristocrats-adjacent payoff    |
| 8   | Generous Ent              | **Sidequest: Catch a Fish // Cooking Campsite** | Yes — FIN Binder     | 6 CMC 1 Food + Forestcycling is below rate                        | Upkeep dig for artifacts/creatures; creates Food; on-flavor “cooking” |


### Tier B — purchases (TCGplayer market via Scryfall, Aug 2026)


| #   | Remove              | Add                    | TCGplayer | Why cut                                           | Why add                                                          |
| --- | ------------------- | ---------------------- | --------- | ------------------------------------------------- | ---------------------------------------------------------------- |
| 9   | Eagles of the North | **Academy Manufactor** | $8.79     | 6 CMC draft-beater; weak Food synergy             | ~64% EDHRec inclusion; turns each Food into Food+Clue+Treasure   |
| 10  | Orchard Strider     | **Trail of Crumbs**    | $0.44     | 6 CMC for two Foods; landcycling doesn't fix draw | Draw on every Food sacrifice — fixes precon's biggest weakness   |
| 11  | Great Oak Guardian  | **Cauldron Familiar**  | $3.11     | 6 CMC flash reach; one-shot team pump             | Sac outlet + lifegain loop with Food; pairs with Manufactor/Bats |
| 12  | Woodfall Primus     | **Scavenging Ooze**    | $0.31     | 8 CMC beatstick; persist removal is slow          | Graveyard hate + grows on Food lifegain; flexible 2-drop         |


### Tier C — binder + purchases (TCGplayer market via Scryfall, Aug 2026)


| #   | Remove          | Add                     | Cost              | Why cut                                        | Why add                                                    |
| --- | --------------- | ----------------------- | ----------------- | ---------------------------------------------- | ---------------------------------------------------------- |
| 13  | Fell the Mighty | **Blossoming Bogbeast** | $0.36 buy         | Redundant with Dusk/Dawn and Fumigate          | EDHRec finisher: lifegain → massive trample team           |
| 14  | Night's Whisper | **Gyome, Master Chef**  | $1.30 buy         | Generic draw; Dawn of Hope is on-theme draw    | Food on ETB; tap-down blockers or defensive Food use       |
| 15  | Trading Post    | **Prismatic Ending**    | $0 — SLD binder   | 4 CMC mana sink; three modes dilute Food focus | Flexible exile for artifacts/enchantments/small permanents |


**Tier B + C purchase subtotal: $14.31** (prices from [Scryfall](https://scryfall.com) USD market / TCGplayer, Aug 2026)

### Tier E — Secret Lair arrivals (**received** — sleeve into v2)

**Marvelous Mathoms superdrop** — boxes in hand. These are **$0 marginal cost** (already purchased). **Tier D stays separate** for future singles splurges.

#### Drop contents & deck fit


| Drop | Contents | For this deck? |
| ---- | -------- | -------------- |
| **Smaug's Spoils** (foil) | Fellwar Stone (*Erebor Heirloom*), Lightning Greaves, Liquimetal Torque, Sol Ring, Thought Vessel · bonus: Wayfarer's Bauble | **4 in + 2 foil upgrades** |
| **Heart of the Mountain** | Arcane Signet (Hobbit promo) | **Foil upgrade** |
| **Desolation** (foil) | Defile, Diabolic Intent, Dread Return, Mirkwood Bats, Read the Bones · bonus: Plumb the Forbidden | **3 in + 1 foil upgrade** |
| **Second Breakfast** (foil) | 7× Food tokens (Breakfast → Supper) | **Use as Food tokens** (not deck slots) |
| **He Who Walks Unseen** (foil) | Arcane Heist, Contentious Plan, Curiosity, Solve the Equation, Windfall · bonus: Slip Out the Back | **None** — all blue, wrong for WBG |


#### Tier E swap table (from v2 list)


| #   | Remove (v2)                 | Add (Secret Lair)                    | Drop           | Why |
| --- | --------------------------- | ------------------------------------ | -------------- | --- |
| E1  | Commander's Sphere          | **Fellwar Stone** (Erebor Heirloom)  | Smaug's Spoils | WBG fixing off opponents' lands; better 2-drop rock |
| E2  | Pristine Talisman           | **Thought Vessel**                   | Smaug's Spoils | Same ramp + unlimited hand size for draw-heavy lines |
| E3  | Access Tunnel               | **Lightning Greaves**                | Smaug's Spoils | Haste + shroud on **Sam** (protect the engine) |
| E4  | Revive the Shire            | **Read the Bones**                   | Desolation     | Scry 2, draw 2 — real card advantage |
| E5  | Landroval, Horizon Witness  | **Defile**                           | Desolation     | Flexible -X/-X removal; hits big threats |
| E6  | Prize Pig                   | **Diabolic Intent**                  | Desolation     | Tutor; sac Halfling tokens or Familiar fodder |
| E7  | Arcane Signet               | **Heart of the Mountain**            | Signet promo   | Same card, Hobbit foil art |
| E8  | Sol Ring                    | **Sol Ring** (Smaug's Spoils foil)   | Smaug's Spoils | Same card, foil upgrade |
| E9  | Mirkwood Bats               | **Mirkwood Bats** (Desolation foil)  | Desolation     | Same card, foil upgrade |


**Skip from Secret Lair (other decks / binder):** Dread Return, Liquimetal Torque, Wayfarer's Bauble, Plumb the Forbidden, entire He Who Walks Unseen drop.

#### Tier E — sleeve from Secret Lair (import)

```
1 Fellwar Stone
1 Thought Vessel
1 Lightning Greaves
1 Read the Bones
1 Defile
1 Diabolic Intent
1 Heart of the Mountain
1 Sol Ring
1 Mirkwood Bats
```

*(Use Second Breakfast Food tokens in the token box — not deck slots.)*

### Tier F — purchased optional adds (**bought** — apply on top of A–C + E)

Full $50 cart purchased (required B+C + recommended + Heroic Intervention). Cuts below are from the post–Tier E list.


| #   | Remove (post E)            | Add                      | TCGplayer | Why cut                              | Why add                                                              |
| --- | -------------------------- | ------------------------ | --------- | ------------------------------------ | -------------------------------------------------------------------- |
| F1  | Gollum, Obsessed Stalker   | **Samwise Gamgee**       | $3.14     | Skulk win line; weak Food synergy    | On-theme LTR Food lord; Food on nontoken creature ETB                |
| F2  | Evolving Wilds             | **Fabled Passage**       | $1.09     | Same role, always enters tapped land | Untaps the basic when you control 4+ lands                           |
| F3  | Shire Shirriff             | **Witch of the Moors**   | $0.42     | Narrow token-sac exile               | Lifegain → opponent sac + recursion                                  |
| F4  | Rapacious Guest            | **Nadier's Nightblade**  | $0.35     | Slow Food on combat damage           | Drain on every token leaving; pairs with Food/Familiar/Manufactor    |
| F5  | Dusk // Dawn               | **Tireless Tracker**     | $0.29     | Third wipe; resets your Food board   | Landfall Clues + grows on Clue sac; absurd with Manufactor           |
| F6  | Rogue's Passage            | **Heroic Intervention**  | $15.53    | Utility land; deck has Greaves       | Hexproof + indestructible for Sam / Manufactor on wraths             |
| F7  | Motivated Pony             | **Witch's Oven**         | $1.01     | 5 CMC; narrow Food attack trigger    | Free sac outlet; Completes Familiar loop; feeds Bats / Nightblade    |
| F8  | Lobelia, Defender of Bag End | **Forest**             | $0        | Theft package; weak Food synergy     | Land count fix — green for ramp / Bogbeast                           |
| F9  | Gwaihir, Greatest of the Eagles | **Swamp**           | $0        | 5 CMC; conditional Bird tokens       | Land count fix — black for Defile / removal                          |


**Tier F purchase subtotal: ~$21.83** · **All Tier B + C + F purchased (~$36.14 total singles)** · **Land count restored to 38** (F8–F9)

#### Tier F — sleeve from purchases (import)

```
1 Samwise Gamgee
1 Fabled Passage
1 Witch of the Moors
1 Nadier's Nightblade
1 Tireless Tracker
1 Heroic Intervention
1 Witch's Oven
```

#### Tier F — land-count fix (sleeve basics)

```
1 Forest
1 Swamp
```

*(Cut Lobelia and Gwaihir — already reflected in v2.)*

---

### Tier D — non-budget splurges (consider after v2+)

Apply **after** the full sleeved list (Tiers A–C + E + F) is tested. These push toward **Bracket 3+ / 4** — stronger finishers, token multipliers, mana, and protection. Not required for a fun deck; pick by budget and playstyle.

**Note:** Tier F optional cart (Samwise, Fabled Passage, Tracker, Witch of the Moors, Nadier, Heroic Intervention, **Witch's Oven**) is **already purchased and applied**. Land fix F8–F9 (**Forest**, **Swamp**) applied — sleeved list is **38 lands**. **Abzan shocks D6–D8** and **Exquisite Blood (D1)** applied from owned collection.

**Bracket note:** Remaining options here (Anointed Procession, Jeweled Lotus) are **Game Changers** or near that power level — confirm your pod’s bracket. **Bond + Blood** is now online — disclose the combo in pregame.

#### Priority 1 — highest impact (engine + win)


| Priority | Add                     | ~Price | Suggested cut (from v2) | Why                                                                                              | Status |
| -------- | ----------------------- | ------ | ----------------------- | ------------------------------------------------------------------------------------------------ | ------ |
| D1       | **Exquisite Blood**     | owned  | Assemble the Entmoot    | Infinite with **Sanguine Bond** already in deck; EDHRec’s top splurge for this commander pair    | **Applied** |
| D2       | **Anointed Procession** | ~$28   | Merry, Warden of Isengard | Doubles Food/Clue/Treasure from **Academy Manufactor** + Sam; stacks with Peregrin Took          | Open |
| D3       | **Mox Amber**           | ~$30   | Path of Ancestry        | Taps for WBG when Frodo/Sam/legendary out; enables turn-3 Sam + Food line (EDHRec upgrade guide) | Open |
| D4       | **Archangel of Thune**  | ~$40   | Merry, Warden of Isengard | Every lifegain event puts +1/+1 on your whole team; closes combat games with Bogbeast            | Open |


#### Priority 2 — consistency (draw, rocks, lands)


| Priority | Add                  | ~Price | Suggested cut (from v2) | Why                                                                        | Status |
| -------- | -------------------- | ------ | ----------------------- | -------------------------------------------------------------------------- | ------ |
| D5       | **Smothering Tithe** | ~$25   | Merry, Warden of Isengard | Treasures feed Manufactor/Peregrin; best white card draw/ramp in Commander | Open |
| D6       | **Temple Garden**    | owned  | Graypelt Refuge         | Untapped GW fixing                                                         | **Applied** |
| D7       | **Overgrown Tomb**   | owned  | Ash Barrens             | Untapped BG fixing                                                         | **Applied** |
| D8       | **Godless Shrine**   | owned  | Scoured Barrens         | Untapped WB fixing                                                         | **Applied** |
| D9       | **Windswept Heath**  | ~$10   | Shire Terrace           | Fetch for Abzan basics / shocks                                            | Open |
| D10      | **Mondrak, Glory Dominus** | ~$10 | Merry, Warden of Isengard | Budget-ish **Doubling Season** stand-in; doubles tokens + ward           | Open |


#### Priority 3 — protection & remaining power


| Priority | Add                        | ~Price | Suggested cut (from v2)    | Why                                                            |
| -------- | -------------------------- | ------ | -------------------------- | -------------------------------------------------------------- |
| D11      | **Teferi's Protection**    | ~$25   | Scattered Groves           | One-shot survival; sets up Bogbeast lethal swing               |
| D12      | **Parallel Lives**         | ~$30   | Merry, Warden of Isengard | Token doubler; stacks with Manufactor / Peregrin             |


*(Heroic Intervention, Samwise Gamgee, Witch of the Moors, Nadier's Nightblade, Tireless Tracker, Fabled Passage — already sleeved via Tier F.)*


#### Already in binders — no purchase (Tier D-adjacent)


| Add                            | Binder         | Suggested cut (from v2)           | Why                                                        |
| ------------------------------ | -------------- | --------------------------------- | ---------------------------------------------------------- |
| **Lightning Greaves**          | SLD / SL foil  | —                                 | **Already sleeved** (Tier E Smaug's Spoils)                |
| **Sword of Truth and Justice** | SLD            | Merry, Warden of Isengard         | Proliferate + lifelink on combat damage                    |
| **Umezawa's Jitte**            | SLD            | Merry, Warden of Isengard         | Combat value on Ring-bearer Frodo                            |
| **Staff of the Storyteller**   | SLD            | Merry, Warden of Isengard         | Draw on token creation; pairs with Belladonna Took           |
| **Teferi's Ageless Insight**   | Cactuar Binder | —                                 | **Not WBG** — skip for this deck                           |


**Skip:** **Xorn** (red-only), **Gilded Lotus** (5 CMC rock — too slow for this curve), **Vito, Thorn of the Dusk Rose** (in Y'shtola deck).

#### Tier D — purchase list (import)

Remaining splurges only (Tier F cards already owned):

```
1 Anointed Procession
1 Mox Amber
1 Archangel of Thune
1 Smothering Tithe
1 Windswept Heath
1 Mondrak, Glory Dominus
```

*(Temple Garden / Overgrown Tomb / Godless Shrine / **Exquisite Blood** — **owned and applied**; do not repurchase.)*

Optional higher-end (confirm bracket with pod):

```
1 Teferi's Protection
1 Doubling Season
1 Parallel Lives
1 The One Ring
1 Jeweled Lotus
```

#### Tier D — binder pulls (import)

```
1 Sword of Truth and Justice
1 Umezawa's Jitte
1 Staff of the Storyteller
```

---

## Cards kept (balanced theme)

Do **not** cut lightly — on-theme or active synergy still in the sleeved list:

- Merry / Pippin, Treebeard, Savvy Hunter
- Sanguine Bond, **Exquisite Blood**, Well of Lost Dreams

**Cut in Tier F:** Gollum, Shire Shirriff, Rapacious Guest, Motivated Pony, Lobelia, Gwaihir (plus Dusk // Dawn, Evolving Wilds, Rogue's Passage).  
**Cut in Tier D:** Assemble the Entmoot (for Exquisite Blood); Graypelt / Scoured / Ash Barrens (for shocks).

---

## Clear dead weight (safe cuts per EDHRec consensus)

Crypt Incursion, Mentor of the Meek, Call for Unity, Eagles of the North, Great Oak Guardian, Orchard Strider, Generous Ent, Woodfall Primus, Hithlain Rope, Butterbur (replaced by stronger engine), Harmonize, Go for the Throat, Fell the Mighty, Night's Whisper, Trading Post

---

## Gap analysis (post-swaps)


| Area                         | Stock v1                        | After A–C + E + F (sleeved v2)                              |
| ---------------------------- | ------------------------------- | ----------------------------------------------------------- |
| Food producers               | Sam + ~12 cards                 | +Peregrin, Meriadoc, Gyome, Cooking Campsite, Samwise Gamgee |
| Draw engines                 | Dawn of Hope, Gaffer, Well      | +Trail, Belladonna, Read the Bones, Tireless Tracker         |
| Token multiplier             | None                            | Academy Manufactor                                           |
| Artifact/enchantment removal | Mortify, Anguished Unmaking     | +Nature's Claim, Prismatic Ending, Defile                    |
| Drain payoffs                | Mirkwood Bats, Sanguine Bond    | +Salvagers, Familiar, Nadier's Nightblade, Witch of the Moors |
| Sac outlets                  | Food tokens only                | +Cauldron Familiar + **Witch's Oven** (loop)                 |
| Ramp / protection            | Birds, rocks, Cultivate/Farseek | +Delighted Halfling, Fellwar, Greaves, **Heroic Intervention** |
| Tutor                        | None                            | Diabolic Intent (Tier E)                                     |
| Lands                        | 38                              | **38** (Forest + Swamp for Lobelia / Gwaihir)                    |


Light aristocrats framing: Food = **fodder**, Mirkwood Bats / Salvagers / Sanguine Bond = **payoffs**, Cauldron Familiar = **outlet**. Still midrange, not a full aristocrats combo deck. Full archetype criteria: [deck-analysis-abzan-food-lifegain-midrange.md](../../deck-analysis/deck-analysis-abzan-food-lifegain-midrange.md); optional aristocrats cross-ref: [deck-analysis-orzhov-aristocrats.md](../../deck-analysis/deck-analysis-orzhov-aristocrats.md).

---

## Purchase list ($50 max budget) — **COMPLETE**

Prices: **TCGplayer market** via [Scryfall](https://scryfall.com) USD. Secret Lair cards are **not** counted — already owned. All singles below are **purchased**.

### Purchased — Tier B + C + F


| Card                 | TCGplayer | Tier | Out (cut)                  | Status |
| -------------------- | --------- | ---- | -------------------------- | ------ |
| Academy Manufactor   | $8.79     | B    | Eagles of the North        | Bought |
| Cauldron Familiar    | $3.11     | B    | Great Oak Guardian         | Bought |
| Gyome, Master Chef   | $1.30     | C    | Night's Whisper            | Bought |
| Trail of Crumbs      | $0.44     | B    | Orchard Strider            | Bought |
| Blossoming Bogbeast  | $0.36     | C    | Fell the Mighty            | Bought |
| Scavenging Ooze      | $0.31     | B    | Woodfall Primus            | Bought |
| Samwise Gamgee       | $3.14     | F    | Gollum, Obsessed Stalker   | Bought |
| Fabled Passage       | $1.09     | F    | Evolving Wilds             | Bought |
| Witch of the Moors   | $0.42     | F    | Shire Shirriff             | Bought |
| Nadier's Nightblade  | $0.35     | F    | Rapacious Guest            | Bought |
| Tireless Tracker     | $0.29     | F    | Dusk // Dawn               | Bought |
| Heroic Intervention  | $15.53    | F    | Rogue's Passage            | Bought |
| Witch's Oven         | $1.01     | F    | Motivated Pony             | Bought |
| **Total singles**    | **~$36.14** |    |                            | **Done** |

~$14 remaining under the $50 cap for future Tier D (shocks are **owned** — not counted against the singles budget).

### Purchase list (import) — all purchased

```
1 Academy Manufactor
1 Cauldron Familiar
1 Gyome, Master Chef
1 Trail of Crumbs
1 Blossoming Bogbeast
1 Scavenging Ooze
1 Samwise Gamgee
1 Fabled Passage
1 Witch of the Moors
1 Nadier's Nightblade
1 Tireless Tracker
1 Heroic Intervention
1 Witch's Oven
```

---

## Binder pulls (import)

Cards to move from binders — no purchase needed.

```
1 Peregrin Took
1 Meriadoc Brandybuck
1 Delighted Halfling
1 Rampant Growth
1 Nature's Claim
1 Belladonna Took
1 Al Bhed Salvagers
1 Sidequest: Catch a Fish // Cooking Campsite
1 Prismatic Ending
```

---

## Future tiers

**Tier D** — remaining splurges (Anointed Procession, fetches, etc.) — Abzan shocks **D6–D8** and **Exquisite Blood (D1)** already applied.

**Tier E + F** — **done** (Secret Lair received; optional cart purchased; land count restored to **38** via Forest + Swamp).

Quick land reference still open: Windswept Heath / other fetches; The Shire / Jungle Hollow if swapping extras.

---

## Implementation checklist

**Phase 1 — binders (Tier A)**
- [x] Pull 9 binder cards + Prismatic Ending

**Phase 2 — singles ($50 budget)**
- [x] Purchase required Tier B + C
- [x] Purchase Tier F optional adds + Heroic Intervention + Witch's Oven
- [x] Land-count fix: +Forest / +Swamp for Lobelia / Gwaihir

**Phase 3 — sleeve v2**
- [x] Apply Tiers A + B + C + E + F (incl. Oven + 38-land fix) → [food-and-fellowship-v2.md](../food-and-fellowship-v2/food-and-fellowship-v2.md)
- [x] Apply Abzan shocks D6–D8 (Temple Garden / Overgrown Tomb / Godless Shrine)
- [x] Apply Exquisite Blood (D1) for Assemble the Entmoot

**Phase 4 — Secret Lair (Tier E)**
- [x] Apply Tier E swaps (Greaves, Fellwar, Thought Vessel, Read the Bones, Defile, Diabolic Intent, foil upgrades)
- [x] Swap in Second Breakfast Food tokens
- [ ] Update ManaBox: move cards from binders / SL / purchases / shocks / Blood into Food and Fellowship deck
- [ ] Sleeve shocks; pull Graypelt Refuge, Scoured Barrens, Ash Barrens
- [ ] Sleeve Exquisite Blood; pull Assemble the Entmoot
- [ ] Sleeve +1 Forest and +1 Swamp; pull Lobelia and Gwaihir