# Commander Deck Analysis Instructions — Abzan Food / Lifegain Midrange

> **Archetype Focus**: This document adapts the standard analysis criteria from [deck-analysis.md](deck-analysis.md) for **Abzan (WBG) Food token + lifegain midrange** decks—strategies that convert **Food artifact tokens** into **mana**, **life**, **cards**, and **drain damage**, then close with **combat** or **lifegain payoffs**. The engine has four interlocking pillars: **Food producers** (Sam and the 99), **token multipliers** (Academy Manufactor, Peregrin Took), **value on sacrifice** (Trail of Crumbs, lifegain triggers, Well of Lost Dreams), and **payoffs** (Mirkwood Bats, Sanguine Bond, Blossoming Bogbeast). The deck wins through **incremental drain**, **Ring/card-advantage grind**, and **combat finishers**, not early aristocrats combos or spell chains.
>
> **Not full aristocrats:** Food sacrifice for 3 life or mana is the primary outlet—not creature death. Lists with Cauldron Familiar and drain payoffs may cross-ref [deck-analysis-orzhov-aristocrats.md](deck-analysis-orzhov-aristocrats.md) for that **slice only**; do not apply aristocrats outlet/payoff targets (6–9 free outlets, Pitiless Plunderer loops) to the whole deck.

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **LOTR**, **Hobbit**, or other **Universes Beyond** cards, verify **Oracle text**—Sam's Food discount, Frodo's Ring line, and Saga/Adventure cards are easy to misremember
- Flag which slot each card fills: **Food producer**, **token multiplier**, **lifegain payoff**, **sac outlet**, **draw engine**, **drain**, **ramp**, **Sam/commander protection**, or **support** (removal/land)

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: Prioritize **"whenever you gain life"**, **"whenever you create a token"**, **"whenever you sacrifice a Food"**, **Food token creation**, and **Sam's combat Food**
- **Timing restrictions**: Food's default `{2}, {T}, Sacrifice` ability; Sam reduces activated abilities on Foods by {1}; equip speed for Greaves/Boots
- **Cost requirements**: Manufactor at 3 CMC is a priority cast; Bogbeast at 6 needs ramp
- **Interaction patterns**: How the deck responds to **Sam removal**, **Manufactor removal**, **graveyard hate** (Cauldron Familiar), and **artifact hate** (Food tokens)
- **Win conditions**: Drain, combat (Bogbeast, Banquet Guests), Sanguine Bond (+ Exquisite Blood if present), Bilbo 111-life finisher, Frodo Ring draw grind

### Step 3: Card Relationship Mapping

- Identify obvious synergies (producer → multiplier → sacrifice → payoff)
- Note cards that support **Sam** specifically (legendary ramp, protection, uncounterable Delighted Halfling)
- Recognize and map the **Food / lifegain packages**:
  - **Food producers**: Sam (commander), Peregrin Took, Meriadoc, Gyome, Gilded Goose, Pippin, Farmer Cotton, Rosie Cotton, Savvy Hunter, Tireless Provisioner, Trail of Crumbs (ETB), Of Herbs and Stewed Rabbit, Treebeard, Field-Tested Frying Pan, Cooking Campsite
  - **Token multipliers**: Academy Manufactor (Clue + Food + Treasure on every token), Peregrin Took (extra Food on any token), splurge tier Anointed Procession / Parallel Lives
  - **Sacrifice / value**: Trail of Crumbs (draw on Food sac), Savvy Hunter, Peregrin (3 Food → draw), Food's mana ability (discounted by Sam), Food's 3-life ability, Cauldron Familiar, Diabolic Intent fodder
  - **Lifegain payoffs**: Mirkwood Bats, Sanguine Bond, Al Bhed Salvagers, Essence Warden, Prosperous Innkeeper, Dawn of Hope, The Gaffer, Well of Lost Dreams, Belladonna Took, Blossoming Bogbeast, Bilbo (doubler), Treebeard, Assemble the Entmoot
  - **Draw engines**: Trail of Crumbs, Belladonna Took, Cooking Campsite, Read the Bones, Dawn of Hope, The Gaffer, Well of Lost Dreams, Peregrin Took, Savvy Hunter, Frodo (Ring line)
  - **Drain payoffs**: Mirkwood Bats, Sanguine Bond, Al Bhed Salvagers (artifact/creature death)
  - **Combat finishers**: Blossoming Bogbeast, Banquet Guests, Feasting Hobbit, Motivated Pony, Assemble the Entmoot, Pippin's four-Food pump
- Map every **payoff** to **Food density** and every **multiplier** to **draw** so the deck doesn't flood tokens with nowhere to go

### Step 4: Archetype Recognition

Confirm the deck fits **Abzan Food / Lifegain Midrange** and identify the **substyle(s)**. Decks blend; pick a **primary** and **secondary**.

- **Core tenet**: Make Food → sacrifice for value (life, mana, cards) → trigger lifegain/drain → win on incremental damage or a combat swing. **Sam is the setup engine; Frodo is a payoff.** Protect Sam.
- **Typical colors**: Abzan WBG—white (Food producers, removal, anthems), black (drain, tutors, spot removal), green (ramp, Nature's Claim, Bogbeast). Neighboring contrasts: Orzhov aristocrats (death not Food), Selesnya tokens (no black drain), Golgari Food (less white protection)
- **Substyles**:

| Substyle | Primary commanders | Signature package |
|----------|-------------------|-------------------|
| **Food + lifegain midrange** | Frodo // Sam | Manufactor, Trail, Peregrin, drain + Bogbeast, Greaves on Sam |
| **Token go-wide** | Merry // Pippin | Artifact ETB tokens, Pippin pump, fewer lifegain payoffs |
| **Lifegain alt-win** | Bilbo, Birthday Celebrant | Lifegain doublers, 111-life creature cheat |
| **Light aristocrats hybrid** | Any Abzan Food list | Cauldron Familiar + Bats + Bond; cross-ref Orzhov doc for Familiar loops only |

- **Distinguish from Orzhov aristocrats**: This archetype does **not** need 6–9 sacrifice outlets or death-trigger density. Food tokens **are** the fodder; creature death is incidental.
- **Distinguish from control**: Interaction supports the engine; the deck does not win by locking the table with counters and wraths alone.

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify **critical turns**: Sam on turn 3–4, Manufactor online, first Trail/Belladonna value loop, Bogbeast lethal swing
- Recognize protection for **Sam** (Lightning Greaves, Heroic Intervention)—EDHREC and community guides consistently rank Sam as more important than Frodo
- Understand resilience: symmetric wraths (Fumigate) can reset Food producers; **Manufactor + Trail** rebuild matters; **graveyard hate** shuts off Cauldron Familiar
- **Commander-as-building-block audit**: Sam = Food + cost reduction; Frodo = Ring + draw. Verify the 99 functions if Sam is removed twice (redundant producers, protection, tutors)
- **Ring line audit**: Frodo needs **3+ life gained in a turn** to tempt the Ring—count reliable lifegain per combat step

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Abzan Food / Lifegain Midrange Specific)

### 1. Mana Base Analysis (36–38 lands typical)

- **Land count**: Verify total lands fall within **35–38**, with **36–38** optimal. **37 lands** is acceptable after cutting a utility land for an artifact (e.g. Greaves for Access Tunnel). Below **35** without heavy ramp is a red flag.
- **Color distribution**: Abzan three-color—ensure enough sources for **Dusk // Dawn**, **Mortify**, **Anguished Unmaking**, and double-pip payoffs early. Green pips for ramp and Bogbeast; black for removal and tutors.
- **Mana fixing**: Command Tower, Exotic Orchard, Fellwar Stone, tri-lands (Sandsteppe Citadel), duals (Woodland Cemetery, Isolated Chapel, Canopy Vista), Path of Ancestry, pain/check lands (Brushland, Fortified Village, Snarls)
- **Utility lands**: Rogue's Passage (finisher evasion), Ghost Quarter, Shire Terrace, Cycling lands (Scattered Groves), Evolving Wilds + landfall (Tireless Provisioner)
- **Basic land ratio**: Enough basics for **Rampant Growth**, **Cultivate**, **Farseek**, and **Defile** (Swamp count matters)
- **Food note**: Sam discounts Food activations—lands that gain life on ETB (Graypelt Refuge, Scoured Barrens) are minor synergy, not engine pieces

### 2. Mana Ramp Assessment (Target: 9–12 sources)

- **Ramp count**: Rocks, dorks, and land ramp combined. Food decks want Sam on **turn 3–4** and Manufactor soon after.
- **Ramp curve**: Majority at **1–2 CMC** (Sol Ring, Signet, Fellwar Stone, Delighted Halfling, Birds of Paradise)
- **Ramp type distribution**:
  - Artifact ramp (4–7): Sol Ring, Arcane Signet, Fellwar Stone, Thought Vessel, Chromatic Lantern
  - Creature ramp (1–3): Birds of Paradise, Delighted Halfling
  - Land ramp (2–4): Rampant Growth, Cultivate, Farseek
  - Food-as-ramp (engine): Gilded Goose, discounted Food tokens—count as **engine ramp**, not dedicated sources
- **Sam curve audit**: With 2 CMC ramp, Sam turn 3 is realistic; without it, the engine starts turn 5+

### 3. Card Draw & Card Advantage (Target: 8–12 sources; engine supplements)

Food midrange **must** fix the precon's draw weakness—score dedicated draw **and** engine draw separately.

- **Engine draw** (count separately): Trail of Crumbs, Belladonna Took, Cooking Campsite, Dawn of Hope, The Gaffer, Well of Lost Dreams, Peregrin Took (3 Food), Savvy Hunter (2 Food), Frodo Ring line (conditional)
- **Dedicated burst draw** (4–7): Read the Bones, Night's Whisper, Harmonize-tier—prefer **Food-linked** draw over generic black draw
- **Manufactor draw**: Clues from Manufactor count as **conditional** engine draw—verify sacrifice outlets for Clues (Food, Familiar, Trail)
- **Draw curve**: At least one draw source online by turn 4–5 or the token engine stalls
- **Hard floor**: Below **7** real sources after upgrades, flag as red flag (stock precon's main weakness)

### 4. Interaction & Removal (Target: 8–12 spot + 2–3 wraths + 2–4 artifact/enchantment)

- **Targeted removal** (6–9): Swords to Plowshares, Path to Exile, Anguished Unmaking, Mortify, Defile, Toxic Deluge, Shire Shirriff (conditional)
- **Board wipes** (2–3): Fumigate, Toxic Deluge, Dusk // Dawn—symmetric wraths **reset Food producers**; prefer holding Food/sac value before wiping yourself
- **Artifact/enchantment removal** (2–4): Nature's Claim, Prismatic Ending—critical for grave hate and stax
- **Instant-speed share**: Report percentage; Deluge and Defile add flexibility
- **Graveyard interaction**: Scavenging Ooze counts as both removal and grave hate

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Identify the main line—(a) **incremental drain** (Bats + Bond + lifegain), (b) **combat** (Bogbeast, Banquet Guests, counters), (c) **Ring grind** (Frodo draws into finisher)
- **Backup win conditions** (target **2–4**): Sanguine Bond without Exquisite Blood is **slow**—flag as incomplete combo; Assemble the Entmoot, Bilbo 111 (if built around), Pippin pump (Merry/Pippin builds)
- **Combo lines** (identify if present):
  - **Exquisite Blood + Sanguine Bond** = infinite drain (Tier D splurge for this archetype)
  - **Cauldron Familiar + Witch's Oven** = Food loop (often not in budget lists; Familiar alone is fine)
  - **Manufactor + Trail + Peregrin** = value engine, not infinite—do not over-rate as combo
- **Closer requirement**: Pure drain without Exquisite Blood or Bogbeast can stall—verify a decisive finisher exists
- **Average turns to win**: Casual **8–11**, focused upgraded **7–9**

### 6. Synergy & Card Quality

- **Commander synergy**: Percentage of deck that cares about Food, lifegain, or artifacts/tokens
- **Internal synergy**: Producer → multiplier → sac → payoff chains; flag **flavor slots** (Gollum, Landroval-tier) that don't advance Food/lifegain
- **"Dead cards"**: Slow Treefolk without Food synergy, redundant wraths, mana rocks without follow-up, payoffs without lifegain density
- **Card efficiency**: Prefer **multi-role** cards (Nature's Claim = removal + life; Trail = Food + draw; Familiar = outlet + life)
- **Tutors** (target **1–3** at B3): Diabolic Intent (sac synergy), Diabolic Tutor tier—enough to find Manufactor or Bond, not cEDH density

### 7. Mana Curve Distribution

- **CMC breakdown**: Midrange creature-heavy; peak at **2–3 CMC**
- **Average CMC** (nonlands): Target **2.6–3.3**
- **Curve shape**: Early Halflings and ramp → Sam turn 3–4 → Manufactor/Trail → payoffs → Bogbeast top end
- **Top-end**: Limit clunky 6+ without Food/lifegain synergy (Gwaihir, Motivated Pony are borderline flavor/stats)

### 8. Card Type Balance (Abzan Food / Lifegain Specific)

| Type | Typical range | Notes |
|------|---------------|-------|
| Creatures | **28–34** | Producers + payoffs + some finishers |
| Instants | **6–10** | Removal, Nature's Claim, Defile |
| Sorceries | **8–12** | Ramp, wraths, tutors, Read the Bones |
| Enchantments | **5–10** | Trail, Dawn, Bond, Saga payoffs |
| Artifacts | **6–10** | Rocks, Greaves, Well, Equipment Food makers |

- **Combined Instants + Sorceries**: **14–22** typical—not spell-slinger
- **Food producer count**: **14–20** cards that create Food or materially care about Food (including commander)
- **Token multipliers**: **1–3** (Manufactor + Peregrin minimum for upgraded lists)

### 9. Resilience & Protection

- **Sam protection** (target **2–4**): Lightning Greaves, Swiftfoot Boots, Heroic Intervention, Teferi's Protection tier—**Sam is the engine**
- **Payoff redundancy**: Multiple drain pieces (Bats, Bond, Salvagers) so one removal doesn't turn off the plan
- **Engine redundancy**: Multiple Food producers if Sam is removed twice
- **Board-wipe recovery**: Token producers and Manufactor rebuild; flag if wipe leaves no Food line
- **Graveyard hate**: Cauldron Familiar folds to Rest in Peace—need **Nature's Claim / Prismatic Ending** answers

### 10. Power Level Assessment

- **Budget considerations**: Delighted Halfling, Academy Manufactor, Toxic Deluge, Birds of Paradise; shock lands and Exquisite Blood as splurges
- **Competitive viability**: Rate casual (1–3) through cEDH (9–10). Food midrange sits **4–6** upgraded; Exquisite Blood + tutors pushes **6–7**
- **Meta considerations**:
  - **Aggro**: Lifegain stabilizes; early Ooze/ removal
  - **Combo**: Needs interaction; Bond alone is too slow
  - **Artifact hate**: Vulnerable to mass artifact removal (Food tokens)
- **Salt score**: Sanguine Bond + Exquisite Blood, repeated drain—disclose for table fit

### 11. Commander Bracket Placement (WotC 2025)

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; 0 Game Changers |
| 2 | Core | Precon level; 0 Game Changers; no early two-card infinite combos |
| 3 | Upgraded | Up to 3 Game Changers; combos okay but not early-game |
| 4 | Optimized | No restrictions |
| 5 | cEDH | Tournament-tuned |

**Bracket levers for Food / lifegain midrange:**

- **Game Changers**: Toxic Deluge may appear on list; count [Game Changers](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). **0 → B2 ceiling; 1–3 → B3.** Sol Ring is *not* on the list.
- **Exquisite Blood + Sanguine Bond**: Present and tutored early → **B4** intent; Bond alone without Blood → **B3**
- **Incremental drain + combat**: Default **B2–3** for upgraded Food lists

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement**.

---

## Abzan Food / Lifegain Midrange Quick Reference

| Criterion | Food + lifegain (Frodo/Sam) | Token go-wide (Merry/Pippin) | Lifegain alt-win (Bilbo) | General EDH |
|-----------|----------------------------|------------------------------|--------------------------|-------------|
| Lands | 36–38 | 36–38 | 36–38 | 36–38 |
| Ramp sources | 9–12 | 9–12 | 9–11 | 8–12 |
| Food producers | 14–20 | 16–22 | 12–18 | — |
| Token multipliers | 1–3 | 2–4 | 1–2 | 0–2 |
| Lifegain payoffs | 8–14 | 6–10 | 12–18 | — |
| Sac outlets | 2–5 | 2–5 | 2–4 | — |
| Card draw | 8–12 | 8–12 | 8–12 | 8–12 |
| Spot removal + wraths | 8–12 + 2–3 | 7–10 + 2–3 | 8–12 + 2–3 | 8–12 |
| Sam/commander protection | 2–4 | 1–3 | 1–3 | — |
| Tutors | 1–3 | 1–3 | 1–3 | 0–3 |
| Creatures | 28–34 | 30–36 | 26–32 | 20–35 |
| Instants + Sorceries | 14–22 | 12–20 | 14–22 | Varies |
| Avg CMC (nonlands) | 2.6–3.3 | 2.5–3.1 | 2.7–3.4 | 2.5–3.5 |
| Turns to win (casual) | 8–11 | 7–10 | 9–12 | 6–10 |

> **Note on double-counting**: Trail of Crumbs is Food producer + draw engine; Manufactor is multiplier + Clue draw; Nature's Claim is removal + lifegain enabler. Count in every category served, but track **unique-card** totals.

---

## Substyle Card Count Guidance

| Category | Food + lifegain | Token go-wide | Bilbo lifegain |
|----------|-----------------|---------------|----------------|
| Priority slots | Manufactor, Trail, Sam protection, drain | Pippin/Merry synergy, anthems | Doublers, Bond, Bogbeast |
| Risk if underbuilt | No draw after Food flood | No lifegain payoffs | Never reaches 111 |
| Risk if overbuilt | Too many 6+ drops without ramp | Ignores Frodo/Sam line | Weak interaction |

---

## Commander Reference

### Frodo, Adventurous Hobbit // Sam, Loyal Attendant (benchmark — Food + lifegain midrange)

- **Sam**: Setup—Food at combat start, discounts Food activations. **Protect Sam first.**
- **Frodo**: Payoff—Ring tempt on 3+ life in turn, draw if Ring tempted twice+. Vigilance on Frodo enables safe attacks.
- **Analysis focus**: Food producer density, Sam protection, lifegain per turn for Ring, Trail/Manufactor alignment
- **Strengths**: Partner synergy, on-theme Food engine, Ring inevitability
- **Weaknesses**: Plan collapses if Sam removed repeatedly without protection/redundancy

### Merry, Warden of Isengard // Pippin, Warden of Isengard (benchmark — token go-wide)

- **Analysis focus**: Artifact ETB token makers, Pippin Food pump, fewer lifegain payoffs needed

### Bilbo, Birthday Celebrant (benchmark — lifegain alt-win)

- **Analysis focus**: Lifegain doublers, path to 111 life, instant-speed win if achieved

---

## Common Pitfalls

- **Ignoring Sam protection**: Greaves/Boots/Intervention are higher priority than Frodo buffs
- **Manufactor without draw**: Flooding Clues/Food/Treasure with no Trail, Belladonna, or Crumbs—tokens become mana sinks
- **Treating as full aristocrats**: Running aristocrats outlet counts and cutting Food producers for Blood Artist slots muddles the plan
- **Slow flavor creatures**: 5–6 CMC bodies without Food or lifegain (Landroval-tier)—cut for engine pieces
- **Sanguine Bond without density**: Bond alone is slow; need lifegain every turn or Exquisite Blood
- **Too few artifact/enchantment answers**: Grave hate shuts Familiar; stax shuts Food
- **Land count drift**: Cutting lands for artifacts (Greaves) without compensating—**37** is minimum acceptable with 9+ ramp
- **Symmetric wraths without recovery**: Fumigate + Dusk // Dawn + thin producers = stall

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability, **primary substyle**, key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores vs Quick Reference (actual card counts, Pass/Low/High grades)
3. **Food Engine Assessment**: Producers → multipliers → sac/value → payoffs; expected engine-online turn
4. **Win Vectors Identified**: Drain, combat, Ring, combo (Blood/Bond if present)
5. **Goldfish Report**: Turn 1–3 consistency, Sam on curve, mulligan notes
6. **Recommendations**: Specific **5+ cuts** and **5+ adds** with reasoning (tie to budget tiers when relevant)
7. **Power Level & Bracket**: 1–10 **and** Bracket 1–5 with pregame statement
8. **Red Flags**: Structural issues first (draw, Sam protection, land count, closer) over pet cards

---

*Strategy references: [EDHREC Food and Fellowship Precon Primer](https://edhrec.com/articles/food-and-fellowship-precon-primer); [EDHREC Upgrade Guide](https://edhrec.com/articles/food-and-fellowship-precon-upgrade-guide); [Draftsim 19 Easy Changes](https://draftsim.com/food-and-fellowship-upgrade-guide/); [MTGGoldfish LOTR upgrades](https://www.mtggoldfish.com/articles/food-and-fellowship-precon-lotr-only-upgrades-and-bonus-regular-upgrades); [MTGPrice Hobbit Banquet](https://blog.mtgprice.com/2023/06/11/hobbit-banquet-your-complete-guide-to-upgrading-the-food-fellowship-commander-deck/).*
