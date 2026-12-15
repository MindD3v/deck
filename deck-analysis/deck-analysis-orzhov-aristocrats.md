# Commander Deck Analysis Instructions — Orzhov Aristocrats Archetype

> **Archetype Focus**: This document adapts the standard analysis criteria from [deck-analysis.md](deck-analysis.md) for **Orzhov (WB) Aristocrats** decks—strategies that turn **creatures dying** into a resource. The engine has three interlocking pillars: **sacrifice outlets** (free ways to kill your own creatures), **death/drain payoffs** (Blood Artist-style triggers that punish every death), and **fodder** (tokens and recursive creatures that keep feeding the machine). The deck wins through **incremental drain**, **go-wide attrition**, or a **sacrifice combo**, not early combat. Black is the core color; white adds token production, anthems, lifegain, and premium removal/wraths. For lists that lean heavily on noncreature spell chains, cross-ref [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md); for grindy, interaction-first builds, also consult [deck-analysis-esper-control.md](deck-analysis-esper-control.md).

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **Universe Beyond** or crossover cards (Final Fantasy, LOTR, Avatar), verify **Oracle text**—do not assume abilities from memory
- Flag which slot each card fills in the engine: **outlet**, **payoff**, **fodder**, **force multiplier**, or **support** (ramp/draw/removal/land)

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate—prioritize **"whenever a creature dies"**, **"whenever a creature you control dies"**, **ETB**, **end step**, and **sacrifice** triggers
- **Timing restrictions**: Instant vs sorcery speed, activated abilities, whether the sacrifice outlet is **free** or **mana-gated**
- **Cost requirements**: Mana costs, additional costs, life payments, tap costs
- **Interaction patterns**: How the card interacts with board wipes (sac in response), targeted removal, and graveyard hate
- **Win conditions**: Whether the card directly wins games (drain payoff, combo piece, mill finisher) or merely enables

### Step 3: Card Relationship Mapping

- Identify obvious synergies (enabler → payoff, sac loop, combo lines)
- Note cards that support the commander specifically
- Recognize and map the **Aristocrats packages**:
  - **Sacrifice outlets**: Free/instant-speed (Viscera Seer, Carrion Feeder, Goblin Bombardment-style), mana-producing altars (Ashnod's Altar, Phyrexian Altar), and mana-gated outlets (evaluate as weaker)
  - **Death / drain payoffs**: Blood Artist, Zulaport Cutthroat, Cruel Celebrant, Bastion of Remembrance, Vito/Exquisite Blood-style lifegain amplifiers
  - **Fodder — tokens**: Token generators that make multiple bodies per card (Bitterblossom, Ophiomancer, Bastion's soldier, Denethor's end-step Human Soldier)
  - **Fodder — recursive creatures**: Cards that return themselves (Reassembling Skeleton, Gravecrawler, Persistent Specimen, Bloodsoaked Champion)
  - **Force multipliers**: Teysa Karlov (doubles death triggers), Grave Pact / Dictate of Erebos / edict effects, Skullclamp (converts 1-toughness deaths into cards)
  - **Recursion / reanimation**: Return-to-hand or return-to-battlefield for high-value bodies (Gravedigger, Liliana, reanimate spells)
  - **Mana-altar combo shells**: Pitiless Plunderer / altars + a cheap recursive creature + a drain payoff
- Map every **death payoff** to the **fodder density** feeding it, and every **outlet** to the **payoffs** it powers

### Step 4: Archetype Recognition

Confirm the deck fits **Orzhov Aristocrats** and identify the **substyle(s)**. Decks blend; pick a **primary** and **secondary**.

- **Core tenet**: Convert creature death into drain, cards, tokens, or a combo—inevitability through attrition, not racing
- **Typical colors**: Black (core outlets/payoffs) + White (tokens, anthems, lifegain, wraths, exile removal). Neighboring shards for contrast: Rakdos (BR, Mayhem Devil + Treasure), Golgari (BG, graveyard recursion), Mardu (WBR, aggressive), Abzan (WBG, +1/+1 counters)
- **Substyles**:

| Substyle | Primary commanders | Signature package |
|----------|-------------------|-------------------|
| **Go-wide tokens** | Teysa Karlov; Elenda, the Dusk Rose | Token generators + anthems + stacked drain payoffs |
| **Value / attrition grind** | Denethor, Ruling Steward; Ayara | Edicts (Grave Pact), spot payoffs, removal-as-sacrifice; control-leaning |
| **Combo aristocrats** | Teysa; Karmic Guide shells | Pitiless Plunderer/altar loops + finisher (Blood Artist / Altar of Dementia) |
| **Reanimator hybrid** | Alesha; Meren (Golgari) | Recursion-heavy, bigger bodies as fodder, reanimation payoffs |

- **Distinguish from spell-slinger / control**: Aristocrats wins off **permanents dying**, not spell chains or pure counter/removal. If instants + sorceries ≥ ~30 and death triggers are thin, re-check archetype.

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify **critical turns**: engine assembly (outlet + payoff + fodder online, typically turns 4–6), first meaningful drain, and the closer turn
- Recognize protection/disruption elements and what they protect (the payoff enchantments, the commander, the combo)
- Understand resilience: board wipes are often **upside** (sac in response, or drain off the wipe), but **graveyard hate** and **payoff removal** are the real threats
- **Commander-as-building-block audit**: A good Aristocrats commander is itself an outlet, a fodder-maker, or a payoff. Note which role(s) the commander fills and whether the 99 covers the missing roles. (Denethor is both a **fodder-maker**—end-step Human Soldier when a creature dies—and a **payoff+outlet**—`{2}, Sacrifice another creature: each opponent loses 1 life and you gain 1 life`.)
- **Commander tax / plan B**: If the commander is central, assess redundancy when it is removed 2–3 times

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Orzhov Aristocrats Specific)

### 1. Mana Base Analysis (36–37 lands typical)

- **Land count**: Verify total lands fall within **35–38**, with **36–37** optimal. Aristocrats runs a fairly normal count—the engine draws cards but also wants to hit early creature drops. Combo-leaning builds with low curves can shave to **35**.
- **Color distribution**: Black is the heavier requirement (double-black outlets/payoffs common); ensure enough black sources for turns 2–3 while supporting white anthems/wraths. Calculate pip demand and match production.
- **Mana fixing**: Count WB duals, shocks, checks, painlands, Command Tower, Path of Ancestry, filter lands (Fetid Heath), and any-color sources.
- **Utility lands**: Value sac-synergy and recursion lands—**Phyrexian Tower** (free sac outlet on a land), **Bojuka Bog** (grave hate), **Volrath's Stronghold**, creature-token lands (Realm of Koh-style), **High Market**. Weigh utility vs entering tapped.
- **Basic land ratio**: Ensure enough basics for fetches, land tutors (Wayfarer's Bauble, World Map), and painless fixing.
- **Aristocrats note**: A land that is also a **sacrifice outlet** (Phyrexian Tower, High Market) or **grave hate** effectively adds an engine slot—count it toward outlets/interaction, not just fixing.

### 2. Mana Ramp Assessment (Target: 8–11 sources)

- **Ramp count**: Total cards that accelerate mana. Slightly lower than the generic 10–14 because the engine generates value on its own and many "ramp" pieces (Treasure from deaths, altars) are also engine parts.
- **Ramp curve**: Majority at **2 CMC** ideal; Sol Ring / Signet / Talisman backbone.
- **Ramp type distribution**:
  - Artifact ramp (5–8): Sol Ring, Arcane Signet, Talisman of Hierarchy, mana rocks—the reliable backbone
  - Death-driven ramp (2–4): **Pitiless Plunderer**, Grim Hireling, Xorn, and Treasure/Blood-token makers that convert deaths into mana (double as combo pieces)
  - Creature/land ramp (0–2): mana dorks and Wayfarer's Bauble-style fixing where useful
- **Altars as ramp + combo**: Ashnod's Altar and Phyrexian Altar are ramp, sac outlet, and combo enabler simultaneously—flag them across all three categories.
- **Commander-specific ramp**: Assess castability of the commander on curve (Denethor at 3 is easy; higher-MV aristocrats commanders need more early rocks).

### 3. Card Draw & Card Advantage (Target: 6–10 dedicated sources; engine supplements)

- Aristocrats needs **fewer standalone draw pieces** than a generic deck because **the engine draws cards**. Count both dedicated draw and engine-based draw.
- **Engine draw** (count separately): Skullclamp (elite—2 cards per 1-toughness death), Grim Haruspex / Midnight Reaper / Deadly Dispute (draw on death or on sac), Blood Artist-adjacent card-draw payoffs. These convert the sacrifice engine directly into cards.
- **Dedicated draw** (4–7): Phyrexian Arena, Read the Bones, Night's Whisper, Painful Truths—black's efficient life-for-cards suite pairs with lifegain payoffs.
- **Card advantage type**: Pure draw; sacrifice-for-value (Deadly Dispute, Village Rites); recursion from graveyard (reuse bodies = virtual card advantage); tutors (count separately).
- **Draw curve**: Ensure a draw engine is online by turns 3–5 so the deck doesn't run out of fodder after committing the board.
- **Skullclamp audit**: If the deck makes 1/1 tokens, Skullclamp is a top-priority engine—flag its absence in token-heavy builds.

### 4. Interaction & Removal (Target: 6–10 dedicated pieces; engine adds more)

Aristocrats needs **fewer dedicated removal slots** than the generic 8–12 because **payoffs and edicts are removal**.

- **Engine removal** (count separately): Edict force-multipliers (Grave Pact, Dictate of Erebos, Butcher of Malakir) turn every death into opponent sacrifices; drain payoffs pressure the whole table; -X/-X and ping outlets (Yawgmoth, Goblin Bombardment) kill creatures.
- **Targeted removal** (4–7): Efficient black/white spot removal (Fatal Push, Heartless Act, Swords to Plowshares, Anguished Unmaking, Feed the Swarm).
- **Board wipes** (target **2–3**): Wraths are often **asymmetric upside** for aristocrats (sac in response, then drain off opponents' creatures dying)—Toxic Deluge, Damn, Day of Judgment. Do not over-wipe your own fodder without payoffs online.
- **Artifact/enchantment removal** (2–4): Needed to answer graveyard hate (Rest in Peace, Grafdigger's Cage), payoff-hate, and stax.
- **Instant-speed share**: Free/instant outlets double as responses (sac to dodge exile/steal); report instant-speed interaction percentage.

### 5. Win Conditions & Game Plan Coherence

- **Primary win condition**: Identify the main line—(a) **incremental drain** (multiple Blood Artist effects + repeatable sacrifice), (b) **go-wide + anthem/edict attrition**, or (c) a **sacrifice combo** (infinite death triggers → drain or mill).
- **Backup win conditions** (target **2–4** beyond commander): Decks that only win through the commander fail under repeated removal or Drannith Magistrate.
- **Combo lines** (identify explicitly): 
  - **Pitiless Plunderer + free sac outlet + a creature that recurs for ≤ its Treasure output** = infinite deaths → infinite drain/mill
  - **Gravecrawler + Phyrexian Altar + a second Zombie** = infinite sacrifice/ETB → drain
  - **Altar of Dementia** as the mill finisher for any infinite death loop
- **Inevitability check**: After a board wipe, can the deck rebuild fodder and re-drain? (recursion, token engines, payoff redundancy)
- **Closer requirement**: Pure incremental drain can stall—verify a decisive finisher (mass drain like Exsanguinate/Blood Tribute, combo, or overrun) exists.
- **Average turns to win**: Casual **8–11**, focused **6–9**, combo builds **5–7**.

### 6. Synergy & Card Quality

- **Commander synergy**: Percentage of the deck that feeds or is fed by the commander's role(s).
- **Internal synergy**: Outlet ↔ payoff ↔ fodder density; force multipliers (Teysa doubling triggers, Grave Pact + wide board). The **"1+1=3"** effect scales with simultaneous payoffs.
- **"Dead cards"**: Payoffs with no fodder, outlets with no payoffs, combo pieces with no tutors, big creatures with no recursion. Flag single-role cards that don't advance the engine.
- **Card efficiency**: Prefer cards that fill **multiple roles** (a payoff that is also removal; an outlet that makes mana; a token-maker that is also a payoff). This is why aristocrats can run lower dedicated draw/removal.
- **Tutors** (target **2–5**): Black excels—Demonic Tutor, Diabolic Intent (sac synergy), Beseech the Mirror. Count and assess for combo/payoff consistency vs redundancy.

### 7. Mana Curve Distribution

- **CMC breakdown**: Count cards at each CMC (0–7+). Aristocrats wants a **low-to-mid curve**—cheap fodder and outlets early, payoffs by turn 3.
- **Average CMC** (nonlands): Target **2.5–3.2**. Combo builds skew lower; reanimator hybrids higher.
- **Curve shape**: Enough 1–2 CMC fodder and outlets to establish the engine early; a few 5–6 CMC force multipliers/finishers (Teysa, Butcher of Malakir, mass drain).
- **Top-end**: Limit clunky high-CMC cards that don't loop or finish; each top-end slot should be a multiplier or closer.

### 8. Card Type Balance (Orzhov Aristocrats Specific)

| Type | Typical range | Notes |
|------|---------------|-------|
| Creatures | **28–36** | Fodder + outlets + payoffs are mostly creatures; below ~26 weakens the engine unless token-spell/enchantment payoffs carry it |
| Instants | **6–12** | Sacrifice-for-value (Village Rites, Deadly Dispute), spot removal, instant-speed protection |
| Sorceries | **6–12** | Board wipes, tutors, mass drain, reanimation |
| Enchantments | **5–12** | Payoffs (Bastion of Remembrance), force multipliers (Grave Pact, Dictate of Erebos), token engines (Bitterblossom) |
| Artifacts | **6–12** | Mana rocks, altars, Skullclamp, Treasure/Blood makers |
| Planeswalkers | **0–3** | Liliana-style recursion/tokens |

- **Combined Instants + Sorceries**: **14–24** typical—lower than spell-slinger/control because the win comes from permanents dying.
- **Overall balance**: The archetype is **creature-dense**; ensure it isn't soft to a single board wipe with **no payoff online** and **no recursion**.

### 9. Resilience & Protection

- **Payoff redundancy**: The most important resilience metric. Run **6–10 drain/death payoffs** so a single removal spell doesn't turn off the win. Prefer **enchantment-based** payoffs (harder to remove than creatures).
- **Commander protection**: Lightning Greaves, Swiftfoot Boots, and—crucially—**recursion** (the commander/key creatures returning). Free sac outlets protect creatures from exile/theft by sacrificing in response.
- **Board-wipe resilience**: Token engines and recursive creatures rebuild fodder; a payoff surviving a wipe converts the wipe into a drain. Flag builds where a wipe empties the board with no rebuild.
- **Graveyard interaction**: You lean on your own yard (recursion, reanimation) and must answer opponents' **grave hate** (Rest in Peace, Grafdigger's Cage) that shuts off recursion/combos—include **2–4** answers.
- **Combo protection**: For combo aristocrats, redundancy on outlet + payoff + loop piece, plus a little interaction to protect the go-off.

### 10. Power Level Assessment

- **Budget considerations**: Identify expensive staples (Skullclamp, Ashnod's/Phyrexian Altar, Pitiless Plunderer, Grave Pact, dual lands) vs budget alternatives.
- **Competitive viability**: Rate on scale (casual 1–3, focused 4–6, optimized 7–8, cEDH 9–10). Incremental-drain aristocrats sits mid; combo aristocrats can reach optimized/cEDH with tutors + fast mana.
- **Meta considerations**:
  - **Aggro**: Lifegain payoffs (Denethor, Vito) and early blockers/fodder buy time
  - **Combo**: Needs interaction and grave hate answers
  - **Go-wide mirrors**: Edicts and wraths break parity
  - **Graveyard decks**: Bojuka Bog / grave hate
- **Salt score**: Grave Pact-style repeated edicts, mass drain, and stax can feel oppressive—disclose for table fit.

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers** (for aristocrats, the **combo pillar** is the main driver):

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). Aristocrats staples that appear on it include **Skullclamp**, **Grave Pact**, **Demonic/Vampiric Tutor**, and fast mana (Mana Vault); many core payoffs (Blood Artist, Zulaport) are **not** on the list. **0 → B2 ceiling; 1–3 → B3; 4+ → B4.** (Sol Ring is *not* on the list.)
- **Two-card infinite death loops**: The decisive lever. An **early, reliable** loop — Pitiless Plunderer + free sac outlet + recursive creature, Gravecrawler + Phyrexian Altar + a Zombie, or any free-outlet + Blood Artist + reanimation loop feeding an Altar of Dementia finisher — reads as **Bracket 4** (and **Bracket 5** if fast, protected, and tutor-dense). **Incremental drain with no infinite** sits **Bracket 2–3**.
- **Force multipliers**: Teysa/Grave Pact-style doublers raise perceived bracket even short of an infinite.
- **Mass land denial / chained extra turns**: barred from B2–3.
- **Tutor density**: combo aristocrats' 4–7 tutors signal higher intent.

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + any death-loop combo).

---

## Orzhov Aristocrats Quick Reference

| Criterion | Go-wide tokens | Value / attrition grind | Combo aristocrats | Reanimator hybrid | General EDH |
|-----------|----------------|-------------------------|-------------------|-------------------|-------------|
| Lands | 36–37 | 36–37 | 35–36 | 36–38 | 36–38 |
| Ramp sources | 8–10 | 8–10 | 9–11 (altars) | 8–11 | 8–12 |
| Sacrifice outlets | 6–9 | 6–8 | 7–10 | 6–8 | — |
| Death / drain payoffs | 8–10 | 6–9 | 6–9 | 6–9 | — |
| Fodder (tokens + recursion) | 12–14 | 10–13 | 10–14 | 10–14 | — |
| Force multipliers | 3–5 | 3–5 | 2–4 | 2–4 | 0–2 |
| Dedicated card draw | 6–8 | 6–9 | 6–8 | 6–9 | 8–12 |
| Dedicated removal | 6–8 | 8–10 | 5–8 | 6–9 | 8–12 |
| Board wipes | 2–3 | 2–4 | 1–3 | 2–3 | 2–4 |
| Tutors | 2–4 | 2–4 | 4–7 | 2–5 | 0–3 |
| Creatures | 30–36 | 28–34 | 28–34 | 28–36 | 20–35 |
| Instants + Sorceries | 14–22 | 16–24 | 14–22 | 14–22 | Varies |
| Avg CMC (nonlands) | 2.4–3.0 | 2.6–3.2 | 2.2–2.8 | 2.8–3.4 | 2.5–3.5 |
| Turns to win (casual) | 7–10 | 8–11 | 5–7 | 8–11 | 6–10 |

> **Note on double-counting**: Aristocrats cards routinely fill multiple roles (a payoff that is removal, an outlet that makes mana, a token-maker that is a payoff). Count a card in every category it genuinely serves, but track the **unique-card** deck total separately so the 99 still adds up.

---

## Substyle Card Count Guidance

Use this table to narrow targets after identifying the primary substyle:

| Category | Go-wide tokens | Value / attrition | Combo | Reanimator hybrid |
|----------|----------------|-------------------|-------|-------------------|
| Priority slots | Token engines, anthems, stacked drain | Edicts, removal, payoffs | Altars, loop pieces, tutors, finisher | Recursion, reanimation, big fodder |
| Sacrifice outlets | 6–9 (some free, some altars) | 6–8 (free preferred) | 7–10 (altars mandatory) | 6–8 |
| Payoffs | 8–10 (redundant Blood Artists) | 6–9 (drain + edicts) | 6–9 (drain + mill finisher) | 6–9 |
| Fodder | 12–14 (token-heavy) | 10–13 (mixed) | 10–14 (cheap recursion) | 10–14 (recursion-heavy) |
| Force multipliers | 3–5 (Teysa, anthems) | 3–5 (Grave Pact) | 2–4 | 2–4 |
| Risk if underbuilt | Anthems/payoffs with too few bodies | Grinds without a closer | Missing a loop or finisher piece | Grave hate shuts off the plan |

---

## Commander Reference

Analyst orientation—not prescriptive decklists. Map the 99 against the **primary** commander's role(s).

### Denethor, Ruling Steward {#denethor-ruling-steward}

- **Substyle**: Value / attrition grind (Orzhov WB)
- **Key abilities**: At the beginning of your end step, if a creature died under your control this turn, create a 1/1 white Human Soldier token (**fodder-maker**). `{2}, Sacrifice another creature: Each opponent loses 1 life and you gain 1 life` (**payoff + sacrifice outlet**).
- **Analysis focus**:
  - **Fodder density** to trigger the end-step token every turn (tokens, recursive creatures, cheap ETB bodies)
  - **Payoff redundancy** beyond Denethor's own drain (Bastion of Remembrance, Blood Artist effects) so drain scales per death
  - **Free outlets** to complement Denethor's mana-gated `{2}` outlet (his outlet costs mana, so add Viscera Seer / altar-style free outlets)
  - **Lifegain synergy**: his drain gains life—pairs with Vito-style "when you gain life, each opponent loses life" and life-for-cards draw
- **Strengths**: Self-sustaining engine (makes its own fodder and pays off), color access to premium removal + wraths + tutors, resilient to board wipes
- **Weaknesses**: Denethor's outlet is **mana-gated** (traps if it's your only outlet); go-wide plan is slower than a dedicated token general like Teysa
- **Plan B**: With payoff and outlet redundancy in the 99, the deck functions if Denethor is removed—verify this

### Teysa Karlov (benchmark — Go-wide tokens)

- **Role**: Force multiplier commander—**doubles death triggers** and gives creature tokens haste-adjacent value; the gold standard Orzhov aristocrats payoff-doubler
- **Analysis focus**: Every Blood Artist effect fires twice; token engines and Skullclamp become explosive
- **Use as**: Benchmark for how much a force multiplier warps payoff counts

### Elenda, the Dusk Rose (benchmark — Go-wide / combo)

- **Role**: Grows with deaths, then floods the board with Vampires on death—doubles as fodder generator and finisher; enables sacrifice-loop combos
- **Analysis focus**: Token payoff density; sac-in-response lines

### Yawgmoth, Thran Physician (benchmark — outlet/draw engine)

- **Role**: Premier **free-ish sacrifice outlet** (pay 1 life) that is also **card draw** and **-1/-1 removal**; the archetypal multi-role aristocrats engine piece
- **Analysis focus**: Illustrates why a single card can count as outlet + draw + removal

### Meren of Clan Nel Toth (contrast — Golgari, reanimator hybrid)

- **Role**: BG contrast—experience-counter recursion loops; shows the reanimator-aristocrats hybrid failure mode (grave hate) and the value of self-recurring fodder
- **Analysis focus**: Recursion density; grave-hate resilience

---

## Common Pitfalls

Avoid these frequent Orzhov Aristocrats deckbuilding mistakes:

- **Mana-gated outlets only**: Running outlets that cost mana to activate (Bloodthrone Vampire, Nantuko Husk) as your primary outlets—you run out of mana before you run out of creatures. Prioritize **free** or **mana-producing** outlets.
- **Too few payoffs**: One or two Blood Artist effects means a single removal spell turns off the win. Run **6–10** with **enchantment-based redundancy**.
- **Fodder starvation**: Payoffs and outlets with too few bodies to feed them. Run **10–14** token generators and recursive creatures; tokens for numbers, recursion for repeatability.
- **No closer**: Pure incremental drain that never actually kills—stalls into topdeck wars. Include a decisive finisher (combo, mass drain, or overrun).
- **Ignoring grave hate**: Recursion/combo plans fold to Rest in Peace and Grafdigger's Cage—include **2–4** artifact/enchantment answers.
- **Over-wiping your own board**: Too many symmetric wraths without payoffs online; you erase your own fodder for no drain.
- **Single-role cardpile**: Filling slots with cards that only do one thing. Favor multi-role cards (payoff-that-is-removal, outlet-that-makes-mana) to keep draw/removal counts efficient.
- **Combo without protection or tutors**: Combo aristocrats that can't find or protect the loop; add **4–7 tutors** and a few instant-speed answers.

### Substyle-Specific Pitfalls

- **Go-wide tokens**: Anthems and payoffs with too few token engines; no Skullclamp in a 1/1-token deck; folds to a single board wipe with no rebuild
- **Value / attrition grind**: Grinds forever with no finisher; Denethor-style decks that rely on the commander's mana-gated outlet as the only outlet
- **Combo**: Missing one of outlet / loop piece / finisher; no answer to graveyard hate; too few tutors for consistency
- **Reanimator hybrid**: Over-reliant on the graveyard with no hate answers; too few free outlets to loop; curve too high to establish the engine early

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, **primary and secondary substyle** (go-wide / value grind / combo / reanimator hybrid), key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above—include **actual card counts** for each category vs the Quick Reference targets
3. **Aristocrats Engine Assessment**: Evaluate the three pillars—**sacrifice outlets** (count, free vs mana-gated), **death/drain payoffs** (count, creature vs enchantment redundancy), **fodder** (tokens vs recursion)—plus **force multipliers**; identify the expected engine-online turn and flag any missing pillar
4. **Combo Lines Identified**: List any 2–3 card infinite/loop combos present (e.g., Pitiless Plunderer + free outlet + recursive creature; Gravecrawler + Phyrexian Altar + Zombie; Altar of Dementia finisher) with the cards involved
5. **Recommendations**: Specific cards to add/cut with reasoning—at least **5 add** and **5 cut** candidates with justification
6. **Power Level & Bracket**: Estimated power level (1–10) **and** the Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + any death-loop combo); compare to the substyle targets
7. **Red Flags**: Critical structural issues first (payoff redundancy, fodder density, free-outlet count, closer, grave-hate answers) over individual card choices

---

*Strategy references: [EDHREC Tags](https://edhrec.com/tags) (Aristocrats, Sacrifice, Tokens, Lifegain, Lifedrain); GrimDeck "Best Aristocrats Cards in Commander EDH"; Commander Deck Maker "Aristocrats" archetype guide; deckstats "Aristocrats in EDH" primer (8x8 deckbuilding theory).*
