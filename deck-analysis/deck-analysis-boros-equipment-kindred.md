# Commander Deck Analysis Instructions — Boros Equipment / Kindred Aggro

> **Archetype Focus**: This document adapts the standard analysis criteria from [deck-analysis.md](deck-analysis.md) for **Boros (RW) Equipment** decks and their **kindred (tribal) go-wide** cousins—strategies that win by **attacking**, with Equipment supplying the card advantage, evasion, and damage scaling that red and white cannot get from raw draw. The engine has three interlocking pillars: **bodies** (creatures worth equipping), **Equipment** (the payload), and **attach efficiency** (free equip, auto-attach, and mass-attach effects that dodge the equip tax). A fourth pillar, **card flow**, is the archetype's defining structural weakness and must be scored separately.
>
> The archetype splits sharply into **Voltron** (one creature carries everything, usually the commander) and **go-wide kindred** (a board of lords and tokens, Equipment as a force multiplier). These want **different creature counts, different Equipment, and different removal**, so identify the substyle before applying any target range. A **legends-matter** subpackage frequently rides along in Boros, since the color pair has the deepest pool of cheap legendary creatures—score it separately when the deck has payoffs for it. For lists where the commander is the only real threat, cross-ref the Voltron notes below; for artifact-combo-leaning builds, also consult [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) only if instants + sorceries climb above ~25 (rare in this archetype).

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **Universes Beyond** or crossover cards (Final Fantasy, LOTR, Avatar, Marvel), verify **Oracle text**—do not assume abilities from memory. This archetype draws heavily on recent UB sets, where a large share of the creatures are legendary and many Equipment have nonstandard attach triggers
- Flag which slot each card fills: **body**, **Equipment**, **attach enabler**, **lord/anthem**, **card flow**, **force multiplier**, or **support** (ramp/removal/land)

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: Prioritize **"whenever equipped creature attacks"**, **"whenever an Equipment enters"**, **"whenever a legendary creature you control enters"**, **ETB attach**, and **combat damage** triggers
- **Timing restrictions**: Equip is **sorcery speed** unless a card says otherwise—this is the archetype's single biggest tempo constraint. Note every card that breaks the rule (flash Equipment, `Sigarda's Aid`, instant-speed attach)
- **Cost requirements**: Track the **cast cost and the equip cost separately**. A {2} Equipment with equip {4} is a six-mana play the first time
- **Interaction patterns**: How the card survives board wipes, targeted removal, and artifact removal. Equipment survives creature wipes; creatures do not
- **Win conditions**: Whether the card closes games (anthem, damage multiplier, evasion enabler) or merely enables

### Step 3: Card Relationship Mapping

- Identify obvious synergies (attach enabler → Equipment, lord → tribe, legend → legends payoff)
- Note cards that support the commander specifically
- Recognize and map the **Boros Equipment packages**:
  - **Attach enablers (the critical package)**: Free equip (`Bruenor Battlehammer`, `Puresteel Paladin` with metalcraft, `Koll, the Forgemaster`, `Sram`-adjacent cost reducers), mass attach (`Ardenn, Intrepid Archaeologist`, `Forge Anew`), auto-attach on trigger (`Hero's Blade`, `Dáin Ironfoot`, `Dwarven Mattock`, `Raubahn`), and instant-speed attach (`Sigarda's Aid`)
  - **Equipment — card flow**: `Skullclamp`, `Mask of Memory`, `Sword of Truth and Justice`-style connect triggers, `Buster Sword`. In Boros these are **draw spells that happen to be artifacts**—count them in both categories
  - **Equipment — protection**: `Champion's Helm`, `Swiftfoot Boots`, `Lightning Greaves`, `Whispersilk Cloak`, `Darksteel Plate`. Voltron needs more of these than go-wide
  - **Equipment — evasion and damage**: Trample, menace, unblockable, double strike, `Blade of Selves` (myriad), `Umezawa's Jitte`
  - **Equipment tutors**: `Stoneforge Mystic`, `Steelshaper's Gift`, `Open the Armory`, `Stonehewer Giant`, `Enlightened Tutor`, `Cloud, Midgar Mercenary`
  - **Bodies**: Lords and tribal payoffs (go-wide) or a small set of resilient carriers (Voltron). Living-weapon and job-select Equipment that **bring their own body** count as both
  - **Anthems and multipliers**: `Shared Animosity`, `Vanquisher's Banner`, `Door of Destinies`, tribal lords, extra-combat effects, `Isshin`-style attack-trigger doublers
  - **Legends-matter subpackage**: `Relic of Legends`, `Mirror of Galadriel`, `Crown of Gondor`, `Hero's Blade`, `Champion's Helm`, `Hero's Heirloom`, `Mines of Moria`, `Plaza of Heroes`, `Mox Amber`
- Map every **Equipment** to the **attach enabler** that makes it free, and every **anthem** to the **body count** that makes it worth a card

### Step 4: Archetype Recognition

Confirm the deck fits **Boros Equipment / Kindred Aggro** and identify the **substyle(s)**. Decks blend; pick a **primary** and **secondary**.

- **Core tenet**: Win through **combat damage**, using Equipment to convert cheap bodies into real threats and to paper over Boros's lack of native card draw. Inevitability comes from **pressure**, not attrition—if the deck cannot close by roughly turn 10 it usually loses to any deck that draws cards
- **Typical colors**: Red (haste, artifact support, impulse draw, burn reach) + White (Equipment payoffs, anthems, tutors, premium removal, wraths). Neighboring options for contrast: Mardu (WBR, adds recursion and drain), Naya (WRG, adds real ramp and card draw), mono-white (loses haste and reach)
- **Substyles**:

| Substyle | Primary commanders | Signature package |
|----------|-------------------|-------------------|
| **Voltron equipment** | Wyleth, Soul of Steel; Rograkh & Ardenn; Halvar, God of Battle | Few but elite Equipment, heavy protection, evasion, free equip, commander-damage math |
| **Go-wide kindred** | Giott, King of the Dwarves; Thorin Oakenshield; Depala, Pilot Exemplar | Lords, anthems, cheap Equipment, `Shared Animosity`, token-making Equipment |
| **Living weapon / token equipment** | Nahiri, Forged in Fury; Koll, the Forgemaster | Equipment that bring their own bodies; wipe-resilient; artifact-count payoffs |
| **Legends matter** | Sisay, Weatherlight Captain; Jodah; storied/historic commanders | High legendary density, legend-specific Equipment and lands, `Relic of Legends` |

- **Distinguish Voltron from go-wide**: This is the most consequential call in the analysis. Voltron concentrates power and loses to a single exile effect; go-wide distributes it and loses to a single wrath. They want **different creature counts (15–20 vs 28–34)**, different protection density, and different removal suites. A list that hedges between them usually does neither well—flag it
- **Distinguish from artifact combo**: If the deck's artifacts are mana rocks and combo pieces rather than Equipment, and the win is a loop rather than combat, this is the wrong framework

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify **critical turns**: first meaningful attack (target turns 3–4), the turn the attach engine comes online, and the closer turn
- Recognize protection/disruption elements and what they protect (the carrier creature, the anthem, the commander)
- Understand resilience: **board wipes** are the archetype's primary threat in go-wide builds, **targeted exile** in Voltron builds. Equipment surviving a wipe is only worth something if the deck can redeploy bodies
- **Commander-as-building-block audit**: A good commander here is a **carrier** (worth equipping), an **attach enabler** (free equip), a **card-flow engine** (draws off Equipment or attacks), or a **lord**. Note which role(s) the commander fills and whether the 99 covers the missing ones. A commander that is only a lord, or only a static buff, puts the entire card-advantage burden on the 99
- **Commander tax / plan B**: Voltron lists must be assessed for how they function after the commander is answered 2–3 times. Go-wide lists usually degrade more gracefully—verify this rather than assuming it

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Boros Equipment / Kindred Specific)

### 1. Mana Base Analysis (35–37 lands typical)

- **Land count**: Verify total lands fall within **34–37**, with **35–36** optimal. The curve is low and mana rocks are dense, so this archetype runs **slightly fewer lands** than the generic **36–38** in [deck-analysis.md](deck-analysis.md). Voltron lists with average MV under 2.5 can go to **34**
- **Color distribution**: Usually white-heavy in the early turns (Equipment payoffs, removal) with red as the splash for haste and burn—but check the actual pip count rather than assuming. Double-pip two-drops on both sides are common and punish tapland-heavy bases
- **Untapped requirement**: This is an **aggro** archetype. Count lands that **always** enter untapped. Below roughly **60%** untapped sources, the deck consistently loses a full turn of pressure. Taplands are far more costly here than in a midrange or control deck
- **Mana fixing**: RW duals, shocks, checks, filters, painlands, `Command Tower`, `Path of Ancestry`, `Secluded Courtyard`, `Exotic Orchard`, `Spire of Industry`
- **Utility lands**: Value combat-relevant lands—`Slayers' Stronghold` and `Sunhome, Fortress of the Legion` (pump and haste), `Rogue's Passage` (Voltron finisher), `Windbrisk Heights` (go-wide payoff), `Kher Keep` (bodies), `Bonders' Enclave` (draw off a big carrier), `Mines of Moria` and `Plaza of Heroes` (legends). Weigh utility against entering tapped
- **Basic land ratio**: Enough basics for `Sword of the Animist`, `Myriad Landscape`, `Land Tax`, and `Archaeomancer's Map`. A deck running `Sword of the Animist` with 8 basics is running a worse card than it thinks
- **Equipment note**: A land that is a **haste enabler** or an **unblockable outlet** effectively adds a combat trick—count it toward evasion/reach, not just fixing

### 2. Mana Ramp Assessment (Target: 8–12 sources)

- **Ramp count**: Total cards that accelerate mana. The archetype wants ramp for a different reason than most decks: not to cast big spells, but to **cast and equip in the same turn**. Score ramp against **equip costs**, not against top-end MV
- **Ramp curve**: Heavily weighted to **2 MV or less**. `Sol Ring`, `Arcane Signet`, signets, talismans. A turn-one `Sol Ring` in this deck often means a turn-two threat that is already equipped
- **Ramp type distribution**:
  - Artifact ramp (7–10): the backbone; also feeds metalcraft, affinity, and artifact-count payoffs
  - Cost reduction (1–3): `Herald's Horn`, `Cid, Freeflier Pilot`, `Bureau Headmaster`, `Nahiri, Forged in Fury`'s affinity. Count these as ramp when they reliably cut a mana
  - Treasure generation (0–4): `Magda, Brazen Outlaw`, `Storm-Kiln Artist`, `Dori, Bearer of Friends`, `Captain Lannery Storm`. Doubles as artifact count
  - Land ramp (0–2): `Sword of the Animist`, `Wayfarer's Bauble`, `Myriad Landscape`
- **Equip-cost audit**: Sum the equip costs of all Equipment in the deck and divide by the count. An average equip cost above **{3}** with fewer than three free-attach enablers is a structural mana problem, not a card-quality problem
- **Double-counting note**: In this archetype mana rocks are often also **artifact-count enablers** (metalcraft, affinity, storied, `Inspiring Statuary`). Count them in both places but track unique cards separately

### 3. Card Draw & Card Advantage (Target: 8–12 sources — the archetype's defining weakness)

**This is the single most important criterion for Boros.** Red and white are the two worst colors at drawing cards, and this archetype's failure mode is a board that stalls while a blue or green deck rebuilds. Score card flow **first** and weight it heaviest.

- **Equipment-based draw** (target **3–6**): The archetype's native solution. `Skullclamp` (elite in any deck with 1-toughness bodies or tokens), `Mask of Memory`, `Sram, Senior Edificer`, `Puresteel Paladin`, `Sword of Truth and Justice`-style connect triggers, `Buster Sword`, `Wyleth`/`Nahiri`-style commanders. These convert the Equipment plan directly into cards and are strictly better than generic draw here
- **Combat-contingent draw** (count separately, discount by ~30%): Anything requiring a connect. Reliable while ahead, dead while behind—which is exactly when the deck needs cards. A deck whose *entire* draw suite is combat-contingent has **no** card advantage plan, only a snowball plan. Flag this explicitly
- **Impulse / exile draw** (2–4): `Outpost Siege`, `Light Up the Stage`, `Valakut Awakening`, `Wild-Magic Sorcerer`. Real card advantage in red, but the cards must be **castable the turn they are exiled**—verify the curve supports it
- **Monarch and initiative** (0–2): `Crown of Gondor`, `Palace Jailer`, `Throne of the High City`. Repeating draw that also pressures the table. Strong in go-wide (you can defend the crown), risky in Voltron
- **Tribal draw** (go-wide only, 1–3): `Vanquisher's Banner`, `Herald's Horn`, `Depala`, `Giott`. Scales with body count
- **Looting vs drawing**: Red offers a lot of `discard then draw` filtering. This is **card selection, not card advantage**—score it separately and do not count it toward the target
- **Skullclamp audit**: If the deck makes any 1/1 tokens or runs X/1 bodies, `Skullclamp` is a top-priority engine. Flag its absence
- **Hard floor**: Below **7** real sources, no other strength rescues the deck. Report this as a red flag before discussing card choices

### 4. Interaction & Removal (Target: 7–10 dedicated pieces)

- **Targeted removal** (5–8): Boros has premium efficiency—`Swords to Plowshares`, `Path to Exile`, `Lightning Bolt`, `Dispatch` (near-unconditional with metalcraft), `Generous Gift`, `Chaos Warp`, `Boros Charm`. Cheap removal matters more than flexible removal because the deck wants to hold up mana for equipping
- **Board wipes** (target **1–3**, fewer than the generic 2–4): Symmetric wraths are **actively bad** in go-wide builds—you erase your own board and your Equipment sit naked. Prefer **asymmetric** options: `Fell the Mighty` (your creatures are small), `Austere Command` and `Cleansing Nova` (modal), `Slaughter the Strong`, `Divine Reckoning`. Voltron lists can support more wraths because their board is one creature
- **Artifact/enchantment removal** (2–4): Needed for opposing Equipment, stax pieces, and pillowfort effects (`Ghostly Prison`, `Propaganda`) that shut the archetype off entirely. `Vandalblast` overloaded is one-sided in an artifact-dense deck. **Pillowfort answers are not optional here**—a resolved `Propaganda` can be game over
- **Instant-speed share**: Report the percentage. Because equip is sorcery speed, this deck taps out constantly; instant-speed interaction it can never actually hold up is worth less than the count suggests
- **Protection as interaction** (count separately): `Boros Charm`, `Heroic Intervention`-style effects, `Teferi's Protection`, `Dawn's Truce`, indestructible grants. In go-wide these answer the wrath that would otherwise end the game—2–4 is healthy

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Identify the main line—(a) **commander damage** (Voltron, 21 to one player), (b) **go-wide combat** (anthems plus a damage multiplier), (c) **evasive single threat** (unblockable plus a large Equipment stack), or (d) **burn reach** as a finisher
- **Damage math check**: Actually compute it. For Voltron, how many turns of connecting does 21 commander damage take, and does the deck have the evasion to connect? For go-wide, what is board power times body count with anthems, and does `Shared Animosity` or an extra combat close it in one swing?
- **Evasion audit** (target **4–8** sources): Trample, menace, flying, unblockable, protection, `Rogue's Passage`. Go-wide decks stall out against a single large blocker without evasion; Voltron decks simply do not connect. This is the most commonly under-built category in the archetype
- **Reach / non-combat damage** (1–3): Burn, `Purphoros`-style drain, `Impact Tremors`. Insurance against a stalled board or a fogged alpha strike
- **Backup win conditions** (target **2–3** beyond the commander): Voltron lists in particular need a plan that survives repeated commander removal
- **Inevitability check**: This archetype has **none** by default. It does not grind, it does not loop, and it does not out-draw. Verify the deck can win by roughly **turn 8–10** or explicitly acknowledge that it cannot beat a durdle-and-rebuild opponent
- **Average turns to win**: Casual **8–11**, focused **6–9**, optimized Voltron **5–7**

### 6. Synergy & Card Quality

- **Attach efficiency ratio** (the archetype's key quality metric): Count **free or automatic attach effects** against **Equipment count**. Target at least **3–5** enablers. A deck with 12 Equipment and one free-equip effect is paying the equip tax on nearly every attach, which is a tempo loss the archetype cannot afford
- **Commander synergy**: Percentage of the deck that feeds or is fed by the commander's role(s)
- **Internal synergy**: Enabler ↔ Equipment ↔ body density. Force multipliers (`Shared Animosity` on a wide board, attack-trigger doublers, extra combats) scale superlinearly—note them
- **"Dead cards"**: Equipment with no bodies, anthems with too few creatures, tribal payoffs below critical mass, protection with nothing worth protecting, `Sword of the Animist` with too few basics. Flag single-role cards that do not advance the plan
- **Equipment quality bar**: In a 100-card singleton format, an Equipment must clear a real bar. `+1/+1` for {1} with equip {1} is filler; the card must grant **evasion**, **protection**, **card flow**, or **a large stat swing** to justify a slot. Count filler Equipment explicitly—this is the most common source of bloat in the archetype
- **Card efficiency**: Prefer multi-role cards (an Equipment that draws; a creature that is also an attach enabler; a rock that is also artifact count). This is how the archetype survives its draw problem
- **Tutors** (target **2–5**): `Stoneforge Mystic`, `Steelshaper's Gift`, `Open the Armory`, `Stonehewer Giant`, `Enlightened Tutor`. Equipment tutors are unusually strong because they find the one card that matters and are narrow enough to stay bracket-friendly

### 7. Mana Curve Distribution

- **CMC breakdown**: Count cards at each MV (0–7+). This archetype wants the **lowest curve of any** in these documents
- **Average CMC** (nonlands): Target **2.2–2.9**. Voltron skews to the low end; go-wide kindred with lords sits mid; anything above **3.2** is too slow to be an aggro deck and should be re-evaluated as midrange
- **Curve shape**: Front-loaded. Want **12–20** cards at MV 1–2 so the deck can deploy and equip in the same turn from turn three onward
- **Effective curve vs printed curve**: The printed curve **understates** this deck's real costs because of equip. Compute an **effective curve** that adds the equip cost to each Equipment's first use, and report both. A deck with a printed average of 2.4 and an effective average of 3.6 plays like a four-drop deck
- **Top-end**: Limit to **3–5** cards above MV 5, and each must be a closer or a force multiplier

### 8. Card Type Balance (Boros Equipment / Kindred Specific)

| Type | Voltron | Go-wide kindred | Notes |
|------|---------|-----------------|-------|
| Creatures | **15–22** | **26–34** | Voltron needs enough carriers to survive removal; go-wide needs bodies for anthems |
| Equipment | **10–16** | **8–14** | Voltron runs more and better; go-wide trades Equipment slots for bodies |
| Other artifacts | **8–14** | **8–12** | Mana rocks, tribal payoffs, artifact-count enablers |
| Instants | **6–10** | **5–9** | Removal and protection; equip being sorcery-speed limits how much can be held up |
| Sorceries | **3–7** | **4–8** | Tutors, wipes, mass pump |
| Enchantments | **2–6** | **3–7** | `Sigarda's Aid`, `Forge Anew`, anthems, `Shared Animosity` |
| Planeswalkers | **0–3** | **0–2** | `Nahiri`, `Ajani` variants |

- **Total artifacts**: **20–30** is the community norm for Equipment decks across both substyles. Below 18 the artifact-count payoffs (metalcraft, affinity, improvise, storied) stop turning on
- **Combined Instants + Sorceries**: **10–18** typical—much lower than control or spell-slinger, because the win comes from permanents attacking
- **Overall balance**: The classic failure is **Equipment-heavy, body-light**. Verify the deck can present a threat on turn two or three **without** drawing an Equipment, and can redeploy after a wrath

### 9. Resilience & Protection

- **Board-wipe resilience** (go-wide's main test): After a wrath, how fast does the deck rebuild? Score **token-making Equipment** (living weapon, job select, `Batterskull`, `Ancestral Blade`), **recursion** (`Forge Anew`, `Open the Armory` on a stick), and **cheap redeploys**. Equipment surviving the wipe is only value if bodies follow
- **Targeted-removal resilience** (Voltron's main test): Count **protection** grants (hexproof, indestructible, shroud, ward, protection-from) and **carrier redundancy**. The classic Voltron loss is a single `Swords to Plowshares` in response to the equip
- **The two-for-one problem**: Equipment plus creature means two cards invested in one body. Any exile effect is a clean two-for-one. This is why **free equip** and **instant-speed attach** are protection as much as they are tempo—`Sigarda's Aid` lets you attach after blockers, and free equip lets you re-suit a new body the same turn
- **Commander protection**: `Lightning Greaves`, `Swiftfoot Boots`, `Champion's Helm` (legends), plus the ability to rebuild without the commander
- **Stax and pillowfort vulnerability**: `Propaganda`, `Ghostly Prison`, `Crawlspace`, `Kambal`-style taxes, and mass artifact removal (`Vandalblast` overloaded, `Farewell`) each attack a different pillar. Count answers—**2–4** is healthy, and note that this archetype has fewer outs to a resolved prison effect than almost any other
- **Graveyard**: Rarely relevant in either direction, which means graveyard hate is a **dead card** against you—a small but real resilience advantage worth noting

### 10. Power Level Assessment

- **Budget considerations**: Identify expensive staples (`Stoneforge Mystic`, `Umezawa's Jitte`, `Skullclamp`, `Kaldra Compleat`, `Sword` cycle, `Puresteel Paladin`, RW duals and fetches) vs budget alternatives. This archetype is unusually **budget-friendly** at its core—most attach enablers and tribal payoffs are bulk
- **Competitive viability**: Rate on a scale (casual 1–3, focused 4–6, optimized 7–8, cEDH 9–10). Boros Equipment tops out around **7–8**; it lacks the card advantage and interaction density for cEDH outside of specific `Rograkh & Ardenn` builds
- **Meta considerations**:
  - **Control / blue decks**: The bad matchup. They answer threats one-for-one and out-draw you. Needs speed and protection
  - **Other aggro**: Racing; first strike, lifelink Equipment, and cheap removal decide it
  - **Combo**: You are the clock, but you have thin interaction—rely on pressure
  - **Pillowfort / stax**: The worst matchup. Verify artifact and enchantment answers
- **Salt score**: Voltron commander-damage kills and repeated `Umezawa's Jitte` activations draw some salt; the archetype is generally regarded as fair

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers** (for this archetype, **speed and tutor density** are the main drivers, since true infinite combos are rare):

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). Boros Equipment cards that appear include **Enlightened Tutor**, **Ancient Tomb**, **Mox Diamond**, **Chrome Mox**, **Grim Monolith**, **Mana Vault**, and **Gamble**; **Farewell** was added in the [February 9, 2026 update](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-february-9-2026). Note that most core archetype staples—`Skullclamp`, `Stoneforge Mystic`, `Umezawa's Jitte`, `Sol Ring`—are **not** on the list, so this archetype can be genuinely powerful while staying in Bracket 3. **0 → B2 ceiling; 1–3 → B3; 4+ → B4**
- **Mass land denial**: `Armageddon` and `Ravages of War` are classic white aggro finishers ("swing, then Armageddon"). They are **barred from Brackets 2–3**. This is the most common accidental bracket violation in the archetype—check for it explicitly
- **Extra combats**: Chained extra combat steps (`Aggravated Assault` plus a mana engine) can read as a two-card infinite and push to Bracket 4
- **Speed**: A deck that reliably kills a player by turn five reads higher than its Game Changer count suggests
- **Tutor density**: Equipment tutors are narrow and generally do not inflate the bracket the way `Demonic Tutor` does—note the distinction when justifying placement

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + any combo or land denial).

---

## Boros Equipment / Kindred Quick Reference

| Criterion | Voltron equipment | Go-wide kindred | Living weapon / tokens | Legends matter | General EDH |
|-----------|-------------------|-----------------|------------------------|----------------|-------------|
| Lands | 34–36 | 35–37 | 35–36 | 35–37 | 36–38 |
| Ramp sources | 9–12 | 8–11 | 9–12 | 8–11 | 8–12 |
| Creatures | 15–22 | 26–34 | 18–26 | 24–32 | 20–35 |
| Equipment | 10–16 | 8–14 | 12–18 | 8–12 | — |
| Total artifacts | 22–30 | 20–28 | 24–32 | 20–28 | — |
| Attach enablers (free/auto) | 4–7 | 3–5 | 3–5 | 3–5 | — |
| Card draw sources | 8–11 | 9–12 | 8–11 | 8–12 | 8–12 |
| Evasion sources | 6–8 | 4–7 | 4–6 | 4–7 | — |
| Anthems / multipliers | 1–3 | 4–7 | 2–4 | 3–5 | 0–2 |
| Dedicated removal | 7–10 | 7–10 | 7–9 | 7–10 | 8–12 |
| Board wipes | 2–3 | 1–2 | 1–3 | 1–3 | 2–4 |
| Protection effects | 5–8 | 2–4 | 2–4 | 3–6 | 1–3 |
| Tutors | 3–5 | 2–4 | 3–5 | 2–5 | 0–3 |
| Instants + Sorceries | 10–17 | 10–18 | 9–15 | 10–17 | Varies |
| Avg MV (nonlands, printed) | 2.2–2.7 | 2.4–2.9 | 2.3–2.8 | 2.4–3.0 | 2.5–3.5 |
| Legendary permanents | 5–12 | 8–16 | 5–12 | **18–30** | ~11 avg |
| Turns to win (casual) | 6–9 | 7–10 | 7–10 | 8–11 | 6–10 |

> **Note on double-counting**: Equipment cards routinely fill multiple roles (`Skullclamp` is Equipment, draw, and artifact count; `Sword of the Animist` is Equipment and ramp; `Puresteel Paladin` is a body, an attach enabler, and draw). Count a card in every category it genuinely serves, but track the **unique-card** deck total separately so the 99 still adds up.

---

## Substyle Card Count Guidance

Use this table to narrow targets after identifying the primary substyle:

| Category | Voltron equipment | Go-wide kindred | Living weapon / tokens | Legends matter |
|----------|-------------------|-----------------|------------------------|----------------|
| Priority slots | Protection, evasion, free equip, tutors | Lords, anthems, bodies, `Shared Animosity` | Self-bodied Equipment, artifact payoffs | Cheap legends, legend-specific payoffs |
| Bodies | 15–22 (redundant carriers) | 26–34 (critical mass for lords) | 18–26 (many are tokens) | 24–32 (mostly legendary) |
| Equipment | 10–16 (quality over count) | 8–14 (cheap, auto-attach) | 12–18 (living weapon core) | 8–12 (legend-tagged) |
| Attach enablers | 4–7 (mandatory) | 3–5 | 3–5 | 3–5 |
| Protection | 5–8 | 2–4 | 2–4 | 3–6 (`Champion's Helm`) |
| Anthems | 1–3 | 4–7 | 2–4 | 3–5 |
| Risk if underbuilt | One removal spell ends the plan | Anthems with too few bodies | Not enough artifact payoffs | Below critical legend mass, payoffs are blank |

---

## Commander Reference

Analyst orientation—not prescriptive decklists. Map the 99 against the **primary** commander's role(s).

### Thorin Oakenshield {#thorin-oakenshield}

- **Substyle**: Go-wide kindred (Dwarves) with a legends-matter core
- **Key abilities**: `{R}{W}` 3/3 trample. **Storied** (if you control three or more artifacts, legendaries, and/or Sagas, you have an **enduring story** for the rest of the game). As long as you have an enduring story, **artifacts and creatures you control have ward {1}**
- **Analysis focus**:
  - **Storied turn-on speed**: Count nonland cards that are artifacts, legendary permanents, or Sagas. Because enduring story is **permanent once achieved**, the metric is how fast it turns on, not how long it is sustained. A deck with 45+ enablers turns it on by turn two or three and never thinks about it again—verify this rather than assuming
  - **Ward {1} is a tax, not protection**: Do not score it as a protection effect. It blanks nothing; it buys a mana. The deck must generate value elsewhere and treat ward as marginal upside
  - **Storied payoff density**: The `storied` Dwarves are the actual reward. Count them and check each one's on-condition text, since several are near-vanilla until the story endures
  - **Card flow**: `Giott`, `Balin`, `Skullclamp`, `Mask of Memory`, `Crown of Gondor`. Thorin himself draws nothing—this is the deck's weak point
- **Strengths**: Trivially easy to turn storied on; deep overlap between mana rocks, Equipment, and legends; very cheap curve; budget-friendly
- **Weaknesses**: Commander contributes no card advantage and no evasion; ward {1} is the weakest payoff among the storied Dwarves; folds to a wrath without a rebuild plan
- **Plan B**: With lords and Equipment in the 99, the deck functions without Thorin—verify the storied count still reaches three without counting him

### Giott, King of the Dwarves (benchmark — go-wide kindred)

- **Role**: `{R}{W}` 1/1 double strike that **loots whenever a Dwarf or an Equipment enters**, not limited to once per turn. The strongest pure Dwarf-Equipment commander and the correct benchmark for card flow in this substyle
- **Analysis focus**: Illustrates how much a commander-level draw engine changes the archetype's math. Compare any go-wide RW kindred deck's card flow against Giott's baseline

### Wyleth, Soul of Steel (benchmark — Voltron)

- **Role**: Draws a card for **each Aura and Equipment attached** when it attacks. The gold standard for Voltron card advantage and the reason Voltron can function in Boros at all
- **Analysis focus**: Shows why combat-contingent draw is acceptable in Voltron (the deck is attacking anyway) but insufficient as a go-wide deck's only plan

### Ardenn, Intrepid Archaeologist (benchmark — attach efficiency)

- **Role**: `{1}{W}` legend that attaches **any number** of Equipment to any creatures **for free, every combat**. The single most efficient attach enabler in the color pair
- **Analysis focus**: Use as the benchmark for the attach-efficiency ratio; a deck that could run Ardenn and does not should justify the omission

### Nahiri, Forged in Fury (benchmark — living weapon / tokens)

- **Role**: Affinity for Equipment, and equipped creatures attacking exile cards for free casting. Illustrates the artifact-count payoff axis and why living-weapon Equipment are wipe-resilient

### Bruenor Battlehammer / Koll, the Forgemaster (benchmarks — free equip)

- **Role**: Bruenor gives **+2/+0 to equipped creatures and one free equip each turn**; Koll returns nonlegendary creatures that die while equipped. Both illustrate multi-role Dwarf bodies that are also enablers

---

## Common Pitfalls

Avoid these frequent Boros Equipment / Kindred deckbuilding mistakes:

- **Too few cards, full stop**: The archetype's number-one failure. Running the generic "10 draw sources" when a third of them are combat-contingent means the deck functionally has six. Score combat-contingent draw at a discount and set a hard floor of **7 real sources**
- **Equipment bloat**: Filling slots with `+1/+1 for {1}, equip {1}` Equipment. Every Equipment must grant evasion, protection, card flow, or a large stat swing. Filler Equipment are worse than a basic land because they cost a card and a turn
- **Paying the equip tax**: Running 12+ Equipment with one or two free-attach effects. The deck spends every turn casting one thing and equipping another, and never develops. Target **3–5 attach enablers** minimum
- **Body-light builds**: Equipment with nothing to hold them. After one wrath the deck has a hand of artifacts and no board. Verify the deck can threaten on turn three without drawing an Equipment
- **No evasion**: A board of 3/3 Dwarves does nothing against one large blocker or a pillowfort. Count evasion sources explicitly; **4–8** depending on substyle
- **Symmetric wraths in a go-wide deck**: Running `Day of Judgment` and `Wrath of God` in a deck whose plan is a wide board. Use asymmetric or modal sweepers instead
- **Ignoring pillowfort**: `Propaganda` and `Ghostly Prison` shut this archetype off more completely than any other. Two to four enchantment answers are mandatory, not optional
- **Accidental mass land denial**: `Armageddon` after an alpha strike is a classic Boros line and an automatic **Bracket 3 violation**. Check for it before assigning a bracket
- **Hedging between Voltron and go-wide**: Fifteen creatures is too few for anthems and too many carriers to protect properly. Commit to a substyle
- **Anthems below critical mass**: `Shared Animosity` and lords are dead cards on a board of three. Match anthem count to body count
- **Legends-matter payoffs below critical mass**: `Relic of Legends`, `Mox Amber`, and `Mines of Moria` need roughly **18+** legendary permanents to be reliable. Below that they are worse than the generic card they replaced

### Substyle-Specific Pitfalls

- **Voltron**: One carrier and no redundancy; protection that costs mana you already spent equipping; no answer to exile; ignoring that 21 commander damage only kills one of three opponents
- **Go-wide kindred**: Lords without bodies; no wrath insurance; no evasion so the board stalls; tribal payoffs that only hit one creature type in a deck running three
- **Living weapon / tokens**: Not enough artifact-count payoffs to justify the lower-power Equipment; germ tokens that die to any ping
- **Legends matter**: Below critical mass, so payoffs are blank; legend rule collisions with token copies (`Blade of Selves` on a legend does nothing extra)

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, **primary and secondary substyle** (Voltron / go-wide kindred / living weapon / legends matter), key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above—include **actual card counts** for each category vs the Quick Reference targets
3. **Equipment Engine Assessment**: Evaluate the pillars—**bodies** (count, redundancy, post-wipe rebuild), **Equipment** (count, quality bar, filler tally), **attach efficiency** (free/auto enablers vs Equipment count, average equip cost), and **card flow** (real sources vs combat-contingent). Identify the expected engine-online turn and flag any missing pillar
4. **Curve Reality Check**: Report both the **printed** and **effective** (equip-inclusive) mana curves, plus the untapped-land percentage
5. **Damage Math**: Show the actual clock—commander damage per connect and turns to 21 for Voltron, or board power times bodies with anthems for go-wide—and state whether the deck can close by turn 10
6. **Recommendations**: Specific cards to add/cut with reasoning—at least **5 add** and **5 cut** candidates with justification
7. **Power Level & Bracket**: Estimated power level (1–10) **and** the Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + any mass land denial or extra-combat loop); compare to the substyle targets
8. **Red Flags**: Critical structural issues first (card flow, attach efficiency, body count, evasion, pillowfort answers) over individual card choices

---

*Strategy references: [EDHREC Equipment tag](https://edhrec.com/tags/equipment) and [Giott, King of the Dwarves Deck Tech](https://edhrec.com/articles/giott-king-of-the-dwarves-deck-tech); EDHREC "Beyond the Multiverse — Boros Equipment"; EPIC EDH "Rograkh & Ardenn EDH Primer"; Abe Sargent "Boros Equipment Musical Chairs" (CoolStuffInc); Card Kingdom "Why Play Boros in Commander?"; Murphy's Vault "Solving the Boros Problem Part 1: Card Draw"; EDHREC "Solve the Equation — Can You Play Legendary Matters Cards in Any Deck?" (legend-density baselines); Wake Up Gaming "Archetype Spotlight: Boros Aggro and its Variants".*
