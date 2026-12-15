# Commander Deck Analysis Instructions — Bant Flying Tribal + Land Matters

> **Archetype Focus**: This document adapts the standard analysis criteria for **Bant** decks that win primarily through **combat with flying creatures** (often **Birds** or a tight flying tribe), amplified by **anthem effects**, **tokens**, and sometimes **+1/+1 counters**—with a **landfall** or **lands-matter** subpackage powered by **ramp**, **fetch effects**, and extra land drops. It also covers **Universe Beyond / Final Fantasy**–flavored lists where deckbuilding is partly driven by **Vorthos** constraints.

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and color identity
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **Universe Beyond (Final Fantasy)** cards, verify each card’s **actual Oracle text**—do not assume abilities from memory or secondary sites

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate (ETB, upkeep, combat, landfall, on cast, etc.)
- **Timing restrictions**: Instant vs sorcery speed, activated abilities
- **Cost requirements**: Mana costs, additional costs, or restrictions
- **Interaction patterns**: How the card typically interacts with other common cards
- **Win conditions**: Whether the card directly wins games or enables wins
- **Tribal tags**: Creature types, token types (Bird vs Thopter vs Beast), and whether **flying** is granted globally or only to some bodies

### Step 3: Card Relationship Mapping

- Identify obvious synergies between cards (lords + tokens, landfall enabler + payoff)
- Note cards that support the commander specifically
- Recognize **packages**: anthem stack, token generators, land ramp, fetchlands, landfall payoffs, recursion for flyers
- Map **landfall triggers** to **sources of lands entering** (ramp spells, Evolving Wilds–style effects, **Myriad Landscape**, bounce lands, extra turns of land drops)
- Map **“flying matters”** payoffs (draw, counters, cost reduction) to **density of flyers** in the 99
- If present, separate **Universe Beyond / FF flavor** cards from **generic tribal staples** to assess opportunity cost

### Step 4: Archetype Recognition

Confirm the deck fits (or mixes) these patterns. **Commander-agnostic**—evaluate the 99 against the archetype, not only a single popular commander.

- **Core tenet**: Win through **combat damage** in the air (usually), using **evasion** to avoid ground blockers; damage is scaled by **anthems**, **lords**, **tokens**, and sometimes **counters** or **double strike** (if present).
- **Bant (WUG)**: Access to **white** (anthems, efficient removal, small flyers), **blue** (draw, countermagic, bounce), **green** (mana acceleration, land-based strategies, fight-style interaction). No **black/red**—direct **burn** or **mass discard** finishes are rare; **non-combat win lines** are uncommon unless explicitly built in.
- **Tribal**: Synergy scales when **creature types** align (e.g. **Herald's Horn**, type-specific lords). **Changelings** can act as glue if the deck cares about a specific type. EDHREC/community lists in pure tribal often run **high creature counts** (many successful lists use **roughly 30+ creatures**); thin creature counts weaken the “1+1=3” tribal effect.
- **Land matters / landfall**: **Landfall** rewards **lands entering the battlefield under your control**. Enablers include **land ramp** (**Cultivate**, **Kodama's Reach**, **Farseek**), **fetchlands** and **Evolving Wilds** effects, **extra land drops**, and **Land** token creators if present. Payoffs range from **tokens** (**Emeria Angel**–style) to **draw** (**Tatyova**-style) to **+1/+1 counters** (**Felidar Retreat**). A **small landfall package** (few payoffs + solid ramp) is valid; a **dedicated landfall deck** needs **both** high **trigger count per turn** and **multiple payoffs**.
- **Substyles** (may overlap):
  - **Go-wide flyers**: Many small bodies + anthems; wins by **crunching** in one or two turns
  - **Anthem midrange**: Fewer creatures, stronger lords/enchantments; grinds with **card draw** and **protection**
  - **Landfall value midrange**: Emphasizes **extra land plays** and **payoffs**; flying may be **output** of payoffs (Bird tokens) rather than only “natural” flyers
  - **Tribal tokens**: Commander and spells that **make tokens** every turn; **Soulcatchers' Aerie**–style scaling
- **Commanders that care about “first spell each turn”** (or similar pacing): Create tension between **burst turns** (many spells) and **maximizing triggers**—analysis should note **whether the list respects that pacing** or fights it (e.g. **Seedborn Muse** enabling multiple “first spell” windows across turns).

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify **critical turns**: when the commander comes down, when **anthems** stack, when **landfall** engines outpace **one-spell-per-turn** constraints
- Recognize protection/disruption elements and what they're protecting against
- Understand resilience: **board wipes**, **flying hate** (reach, **spiders**, **archon** effects, **wind** effects—mention sparingly as meta), **anti-graveyard** for recursion plans
- **Community patterns** (EDHREC-style flying tribal): cards like **Empyrean Eagle**, **Watcher of the Spheres**, and **Kastral, the Windcrested** often show high synergy in flying decks; commanders such as **Kangee**, **Sephara**, and **Inniaz** illustrate different axes of the same broad archetype—use them as **benchmarks for card roles**, not as mandatory includes

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Bant Flying Tribal + Land Matters)

### 1. Mana Base Analysis (36–38 lands typical; landfall lists may skew)

- **Land count**: Verify total lands fall within **33–40** (often **36–38** for midrange tribal). **Landfall** decks sometimes want **enough lands** to **hit land drops** while also running **nonland land search**—avoid double-counting **spell-based** ramp as “lands in deck.”
- **Color distribution**: Calculate **color pip** requirements across the deck; ensure **Bant** fixing is sufficient for **double-pip** spells in early turns.
- **Mana fixing**: Duals, **checks**, **pain lands**, **Path of Ancestry**-style command lands, **triomes**/**Seaside Citadel**-style fixing, **fetches** where applicable
- **Utility lands**: Lands that **create Bird tokens**, **animate as flyers**, **scale creatures** (**Gavony Township**), or **conditional any-color** if you control a **flying** creature—evaluate **synergy vs. entering tapped**
- **Basic land ratio**: Enough **basics** for **Rampant Growth**-style effects and **fetch** targets
- **Fetchlands / Evolving effects**: **Evolving Wilds**, **Terramorphic Expanse**, **Fabled Passage** (if present), and **fetches** each **trigger landfall** twice in a turn (sacrifice + land) when used that way—count them as **landfall enablers**, not just fixing
- **Landfall package audit** (optional subsection): List **payoffs** (cards with **landfall** or similar) vs **enablers** (ramp, fetches, extra land drops). If **payoffs ≥ 3** but **enablers** are mostly **one land per turn**, flag **low trigger rate** unless the deck has **multiple land drops** or **high fetch density**

### 2. Mana Ramp Assessment (Target: 10–14 sources; prioritize land ramp for landfall)

- **Ramp count**: Total cards that accelerate mana (artifacts, creatures, enchantments, spells)
- **Land ramp vs rocks**: For **landfall** decks, **land ramp** (**Cultivate**, **Kodama's Reach**, **Farseek**, **Three Visits** where legal) **feeds payoffs**; **pure rocks** do not trigger landfall. Recommend a **mix**: rocks for **early turns**, **land ramp** for **mid-game** and **synergy**
- **Flying mana dorks**: **Birds of Paradise**, **Gilded Goose**, etc. **count as creatures with flying**—they turn on **flying-matters** cards and **attack** for **Kastral**-style payoffs where relevant
- **Ramp curve**: Majority at **1–2 CMC** ideal for keeping pace with aggressive tables
- **Mana doubling**: **Mirari's Wake**–style effects are **anthems + ramp**—evaluate both roles
- **Commander-specific ramp**: Ensure the deck can cast **4–5 CMC** commanders on curve when the plan depends on them

### 3. Card Draw & Card Advantage (Target: 8–14 sources; weight conditional payoffs)

- Bant flying tribal often uses **conditional** engines that **exceed** generic “draw” counts when built around:
  - **Flying-matters burst draw** (**Airborne Aid**): scales with **board**—evaluate **flying creature count**, not only spell count
  - **Landfall draw** (**Tatyova, Benthic Druid**): scales with **lands per turn**—pair with **ramp/fetches**
  - **ETB flying** draw (**Murmuration**): scales with **token makers** and **cheap flyers**
- **Repeatable draw** vs **one-shot**: Count both; **Herald's Horn** (with correct type) is **conditional** but repeatable
- **Tutors**: **Worldly Tutor**–style effects find **creatures**—high value in **tribal** lists
- **Filtering**: **Scry** on **Path of Ancestry**, **Hermes**-style scry, **Preordain** if present
- Do **not** dismiss a deck for “only 8 draw spells” if **three** of them are **high-ceiling engines** tied to the **actual** board plan

### 4. Interaction & Removal (Target: 8–12 pieces; quality and flexibility matter)

- **Targeted removal**: **Path to Exile**, **Swords to Plowshares**, **Beast Within**—premium **Bant** tools
- **Counterspells**: Often **fewer** than pure control; **conditional** counters that **reward flying** are **on-theme**
- **Board wipes**: **Flexible** modes (**Austere Command**) that **protect** your **high-impact** flyers or **tokens** are **strong**; **symmetric** wraths hurt **go-wide** lists
- **Tempo**: **Cyclonic Rift** (overload) is a **pseudo-win** when you **swing** in the same turn cycle—note **salt** / table norms
- **Artifact/enchantment**: **Bant** can run **Nature's Claim**, **Disenchant**, **Destiny Spinner**—verify **answers** to **Rest in Peace**, **Stony Silence**, **Propaganda**
- **Instant-speed share**: Combat decks benefit from instant-speed protection and removal—report the percentage of interaction at instant speed

### 5. Win Conditions & Game Plan Coherence

- **Primary win**: **Combat** with **flying** creatures (**anthem**-scaled). **Kastral, the Windcrested**–style turns **snowball** tokens into **lethal** quickly.
- **Secondary**: Commander damage (if the commander has flying and protection), +1/+1 counter plans (**Felidar Retreat**, **Gavony Township**), or rare alternate wins (**Approach of the Second Sun**, etc.) only if actually present
- **Backup plan**: Many lists lack non-combat finishes—flag no combo, no mill, no storm as a structural issue if true and the deck is slow to rebuild after wipes
- **Plan A vs Plan B**: Can the deck go tall (e.g. one large **Patchwork Banner** creature) vs go wide (tokens)? Inconsistent token types (e.g. Beast tokens from **Beast Within**) weaken pure tribal payoffs

#### Landfall Win Bridge

When landfall creates Bird or flying tokens (e.g. **Emeria Angel**), landfall feeds the combat plan directly. When landfall only draws cards (**Tatyova, Benthic Druid**), it feeds the hand, not the board—still strong, but a different failure mode if you draw lands and no payoff creatures.

### 6. Synergy & Card Quality

- **Commander synergy**: Percentage of the deck that cares about the commander (tokens, cost reduction, first spell each turn).
- **Internal synergy**:
  - **Anthem stacking**: e.g. **Favorable Winds** + **Empyrean Eagle** + **Soulcatchers' Aerie**—multiplicative.
  - **Off-tribe tokens**: Non-flying tokens (e.g. Beast tokens from **Beast Within**, or **Ride the Shoopuf**) may not benefit from effects that only buff **flying** creatures—flag off-theme bodies.
- **Dead cards**: High-CMC flyers without ramp to cast them; landfall payoffs without enough land enters-the-battlefield events.
- **Tutors**: Creature tutors find lords or finishers—note density.
- **FF / Universe Beyond slot audit** (optional subsection): Count cards included mainly for flavor (setting, art, names). For each, ask whether it flies, makes flying tokens, triggers landfall, or ramps. If not, document the opportunity cost versus generic staples (**Reconnaissance Mission**, **Bident of Thassa**, etc., where appropriate).

### 7. Mana Curve Distribution

- **CMC breakdown**: Creature-heavy lists often skew 1–4 with few 7+ spells except finishers (**Cyclonic Rift**).
- **Average CMC**: Often ~2.5–3.2 nonland for tribal midrange (tighter than big-mana ramp, looser than ultra-low aggro).
- **Curve shape**: Low drops establish a board for anthems; too few two-drops hurts against aggressive decks.
- **Top end**: Finisher creatures (**Gwaihir the Windlord**), mass bounce, wraths—avoid a pile of uncastable 7+ drops without ramp.

### 8. Card Type Balance

- **Creatures**: For tribal, target roughly **25–35** creatures including commander. **Fewer than 22** creatures is a red flag unless the deck explicitly relies on spell tokens or noncreature engines.
- **Instants/sorceries**: Removal, wraths, combat tricks, token sorceries.
- **Enchantments**: Anthems, landfall payoffs, **Doubling Season** (if present).
- **Artifacts**: Equipment, **Herald's Horn**, mana rocks.
- **Planeswalkers**: Uncommon in budget lists; evaluate role if present.

### 9. Resilience & Protection

- **Commander protection**: e.g. **Swiftfoot Boots**, **Esior, Wardwing Familiar**-style tax, **Heroic Intervention**.
- **Board wipe protection**: Often sparse—**Heroic Intervention**, **Teferi's Protection** (if present). Flag overreliance on a single effect.
- **Recursion**: Returning flying creatures from the graveyard (**Gwaihir the Windlord**, **Bartz and Boko**-style) helps against wraths.
- **Graveyard hate**: Opponent reanimation decks can out-value your creatures—ensure answers to **Rest in Peace** where relevant.
- **Stack protection**: Enough counterspells to protect a key turn (optional; depends on power level).

### 10. Power Level Assessment

- **Budget considerations**: Flag expensive staples (**Cyclonic Rift**, fetches, **Birds of Paradise**) and reasonable budget swaps.
- **Competitive viability**: Rate casual (1–3) through cEDH (9–10). Pure combat tribal rarely reaches cEDH without combo layers.
- **Meta**: Strong against slow creature strategies; weak to combo if interaction is light; note flying punishment if your meta runs it.
- **Salt**: Mass land destruction, extra turns, **Cyclonic Rift** overload—disclose for table fit.

### 11. Commander Bracket Placement (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five official brackets** (beta; **intent matters more than any single checklist**). Assign a bracket **alongside** the 1–10 score.

| Bracket | Name | Defining constraints |
|---|---|---|
| 1 | Exhibition | Ultra-casual/theme; no real win focus; 0 Game Changers |
| 2 | Core | Modern precon level; **0 Game Changers**; no two-card infinite combos; no mass land denial; no chained extra turns; tutors sparse |
| 3 | Upgraded | Beyond precon; **up to 3 Game Changers**; combos okay but not early-game; no mass land denial |
| 4 | Optimized | High power; **no restrictions** — all Game Changers, any combos |
| 5 | cEDH | Tournament/meta-tuned; wins as early as possible |

**Bracket levers**: Bant combat tribal/landfall usually sits **Bracket 2–3** — a fair creature deck with few Game Changers and no fast combo.

- **Game Changers**: Count cards on WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). The usual suspects here are **Cyclonic Rift**, **Craterhoof Behemoth**, and **The Great Henge**; landfall/ramp shells can add Gaea's Cradle. **0 → B2 ceiling; 1–3 → B3; 4+ → B4.** (Sol Ring is *not* on the list.)
- **Combos**: Landfall/flicker shells can hide loops (e.g., Retreat to Coralhelm + Scute Swarm/land untappers, or infinite-token + overrun kills). An early, reliable two-card infinite → **Bracket 4**.
- **Mass land denial / chained extra turns**: barred from B2–3.
- **Overrun finishers**: Craterhoof/Finale-style "win now" payoffs raise perceived bracket even without combos.

**Rough 1–10 ↔ bracket map**: 1–3 ≈ B1–2, 4–6 ≈ B2–3, 7–8 ≈ B4, 9–10 ≈ B5. Report **both**, then give a one-line **pregame bracket statement** (bracket + Game Changer count + any combo/overrun line).

---

## Bant Flying Tribal + Landfall Quick Reference

| Criterion | Generic EDH (reference) | Bant flying tribal + landfall |
|-----------|-------------------------|--------------------------------|
| Lands | 36–38 | 35–38 (often 36–37; landfall wants land drops + fetches) |
| Ramp (total) | 8–12 | 10–14; favor a mix of land ramp and rocks |
| Land ramp vs rocks | Mixed | Prioritize land ramp when landfall payoffs ≥ 2–3 |
| Card draw / advantage | 8–12 | 8–14; weight conditional engines (flying, landfall, ETB) |
| Interaction / removal | 8–12 | 8–12; flexible wraths and premium spot removal |
| Creatures | 20–35 | 25–35 typical for tribal; &lt;22 is a risk |
| Anthem / lord effects | 0–4 | 4–8 stackable pieces common in focused lists |
| Token generators | Varies | 5–12 if go-wide; commander often one |
| Landfall payoffs | 0–2 | 2–6 for dedicated landfall; 1–3 for a light subpackage |
| Landfall enablers | — | Ramp spells, fetches, **Myriad Landscape**, extra land drops |
| Avg CMC (nonlands) | 2.5–3.5 | ~2.5–3.2 common for creature midrange |

---

## Substyle Guidance

| Category | Go-wide flyers | Anthem midrange | Landfall-heavy | FF-flavor constrained |
|----------|----------------|-----------------|----------------|------------------------|
| Creatures | 28–35 | 22–30 | 24–32 | Often −2 to −6 vs optimal tribal |
| Tokens | High | Medium | High (from payoffs) | Varies |
| Land ramp | Medium | Medium | High | Medium |
| Landfall payoffs | 1–3 | 1–2 | 4–8 | 1–4 |
| Anthems | High | Very high | Medium | Medium |
| Interaction | Medium | Medium–high | Lower–medium | Often light |

---

## Common Pitfalls

Avoid these frequent mistakes in Bant flying tribal + land matters lists:

- **Too few creatures**: Tribal synergy breaks down below ~25 creatures unless tokens or spells carry the plan.
- **Landfall payoffs without triggers**: Running **Emeria Angel** and **Felidar Retreat** but only one land per turn without fetches or extra land drops.
- **Anthems without bodies**: **Favorable Winds** does nothing without creatures on board.
- **Off-tribe tokens**: Beast tokens from **Beast Within** or sorceries that make non-flyers dilute flying-only payoffs.
- **Ignoring noncreature permanents**: **Propaganda**, **Ghostly Prison**, **Moat** (where legal)—need answers.
- **Overvaluing Seedborn Muse**: Untapping everything does not win by itself without mana sinks, interaction, or a clear use of extra main phases.
- **Flavor over function**: Universe Beyond cards that do not advance flying or lands matters cost slots that could be tribal staples or removal.
- **No plan B**: Pure combat lists rarely lose to fogs alone but often lose to infinite combo if interaction falls below ~8 quality pieces.

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, substyle (go-wide / anthem midrange / landfall-heavy / hybrid), key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above—include actual counts vs quick reference targets
3. **Landfall Package Assessment**: Enablers (listed) vs payoffs (listed); estimated landfall triggers per turn early / mid / late game
4. **Tribal Cohesion**: Creature count; percentage of creatures with flying; off-tribe token sources; **Herald's Horn** creature type if present
5. **Flavor (FF / Universe Beyond) Integration** *(optional)*: Flavor slots counted; which cards earn their slots vs which are cute
6. **Recommendations**: Specific cards to add or cut with reasoning
7. **Power Level & Bracket**: Estimated power level (1–10) **and** the Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + any combo/overrun line)
8. **Red Flags**: Critical issues that could cause the deck to fail—prioritize structural gaps (creature count, landfall balance, interaction) over individual card choices
