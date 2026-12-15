# Commander Deck Analysis Instructions — Temur (URG) Spell-slinger Archetype

> **Archetype Focus**: This document adapts the standard analysis criteria from [deck-analysis.md](deck-analysis.md) and the base [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) for **Temur (blue-red-green)** spell-slinger decks—strategies that gain advantage through instants and sorceries, but which use **green** to add **efficient land-based ramp**, **big-mana X-spell finishers**, **mana doublers**, and **untap effects** on top of the blue/red cantrip-and-copy core. Where the base spell-slinger doc covers the archetype broadly (mostly Izzet UR), this document layers the **third color (green)** and the **three-color mana base** considerations on top. **Always read the base spell-slinger doc alongside this one**—the storm package, cantrip, copy, recursion, and finisher frameworks there apply in full.

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read through the complete deck list
- Identify the commander(s) and understand their abilities, costs, and **three-color** identity (all Temur commanders are WUBRG-legal only within {U}{R}{G})
- Note any cards you are unfamiliar with and research their exact text and functionality
- If the deck uses **Universe Beyond** or newer cards (e.g. **Iroh, Grand Lotus**; **Storm, Force of Nature**; **Riku of Many Paths**), verify **Oracle text**—do not assume abilities from memory

### Step 2: Card Behavior Understanding

For each card in the deck, understand:

- **Exact abilities and effects**: What the card actually does mechanically
- **Trigger conditions**: When abilities activate (ETB, upkeep, combat, on cast, magecraft, landfall for ramp lands, etc.)
- **Timing restrictions**: Instant vs sorcery speed, activated abilities, flash. **Critical for Kalamax-style commanders** that only reward instant-speed casting on opponents' turns
- **Cost requirements**: Mana costs, additional costs, X costs, or restrictions
- **Interaction patterns**: How the card typically interacts with other common cards
- **Win conditions**: Whether the card directly wins games or enables wins

### Step 3: Card Relationship Mapping

- Identify obvious synergies between cards (combos, enabler–payoff relationships)
- Note cards that support the commander specifically
- Recognize **Temur spell packages** and map them:
  - **Cantrip / selection core**: Brainstorm, Ponder, Preordain, Consider, Opt, Expressive Iteration
  - **Green ramp package**: Rampant Growth, Nature's Lore, Farseek, Three Visits, Cultivate, Kodama's Reach, Growth Spiral, Explore, Roiling Regrowth, Crop Rotation
  - **Copy package**: Reverberate, Twincast, Fork, Narset's Reversal, Increasing Vengeance, Twinning Staff, plus copy commanders (Kalamax, Riku)
  - **Magecraft / "cast" payoffs**: Archmage Emeritus, Storm-Kiln Artist, Guttersnipe, Coruscation Mage, Veyran, Balmor, Young Pyromancer, Talrand, The Locust God, Niv-Mizzet Parun
  - **Big-mana engine**: Wilderness Reclamation, Seedborn Muse, Mana Reflection, Regal Behemoth, mana doublers—untap for instant-speed reuse and to fund X spells
  - **X-spell / finisher package**: Comet Storm, Electrodominance, Crackle with Power, Expansion // Explosion, Blue Sun's Zenith, Finale of Revelation, Hydras (Goldvein Hydra, Shivan Devastator)
  - **Storm / recursion**: rituals, Past in Flames, Underworld Breach, commander-based flashback (Iroh)
- Understand how these interact across game phases (ramp early → engines mid → copy/X-spell/storm finish late)
- Map "when you cast / copy" magecraft and storm payoffs to both **enablers** (cantrips, rituals, ramp spells) and **multipliers** (copy effects)

### Step 4: Archetype Recognition

Confirm the deck fits **Temur spell-slinger** and identify the **substyle(s)**. Decks blend; pick a **primary** and **secondary** substyle.

- **Core tenet**: Gains advantage through instants and sorceries, using green ramp and big mana to fuel copy chains, X-spell finishers, or storm turns
- **Typical colors**: {U}{R}{G} — blue (cantrips, counters, draw), red (rituals, burn, copy), green (ramp, big mana, X-spell payoffs)
- **Substyles**:

| Substyle | Archetypal commanders | Signature package | How it wins |
|----------|----------------------|-------------------|-------------|
| **Copy / Value (Proactive)** | Kalamax, the Stormsire; Riku of Two Reflections; Riku of Many Paths | Copy spells, magecraft draw, instant-speed interaction | Accumulated 2-for-1 value; commander or payoff creatures snowball |
| **Storm** | Kalamax (combo build); Iroh *only if* Lesson count is low and the 99 is rituals/cantrips | Rituals, cost reducers, recursion (Past in Flames, Underworld Breach), storm finisher | One explosive turn → Aetherflux/Grapeshot/Brain Freeze |
| **Lesson-value (Iroh)** | Iroh, Grand Lotus | Cheap Lessons, {1} flashback, threshold payoffs (Gran-Gran, Chakra Meditation), incremental pings; storm/combo as close | Recast Lessons every turn Iroh lives; optional storm or Dualcaster+Twinflame finish |
| **Big-Mana X-spell / Ramp-slinger** | Storm, Force of Nature; Lucea Kane-style shells | Heavy green ramp, mana doublers, huge X spells and Hydras | Ramp into a game-ending X spell (Comet Storm, Finale, Crackle with Power) |
| **Token spell-slinger (go-wide)** | Xyris, the Writhing Storm; The Locust God shells | Wheels + token-per-spell/draw payoffs (Young Pyromancer, Talrand, Locust God) | Spells make a wide board, then overrun / evasive swing or drain |
| **Reactive / Tempo** | Kalamax (draw-go build) | Counters, instant-speed removal, hold-up mana + untap effects | Attrition, then pivot to copy/X-spell finish |

- **Distinguish from pure Izzet spell-slinger**: Temur trades some counterspell density and ritual-storm consistency for **green ramp, mana doublers, and scalable X-spell finishers**. If the list has almost no green ramp and leans entirely on rituals, treat it as an Izzet-style build with a green splash and weight the base spell-slinger doc more heavily.
- **Distinguish from Temur creature decks** (Dragons, Animar +1/+1 counters): those are covered by generic/tribal analysis, not this doc. Only apply this doc when **instants + sorceries drive the game plan** (typically ≥ ~30, or a commander that explicitly rewards casting/copying noncreature spells).

### Step 5: Strategic Context

- Determine the deck's primary game plan based on card behaviors
- Identify the critical turns:
  - **Copy/Value**: commander online + protected (turns 3–5), value snowball (turns 5–8)
  - **Storm**: the "go-off" turn (turn 4–7 mid-power, 2–4 optimized) — verify the four storm components (see base doc)
  - **Big-Mana X-spell**: the ramp-to-payoff turn where accumulated mana + a doubler funds a lethal X spell
- Recognize protection/disruption elements and what they're protecting (commander-centric builds especially)
- Understand resilience: recursion (Iroh, Past in Flames, Underworld Breach), redundancy of copy effects, backup payoffs
- **Kalamax-specific pacing**: Kalamax rewards holding mana and casting **instants** on opponents' turns while tapped. Note whether the list respects that pacing (high instant count, untap effects like Seedborn Muse / Wilderness Reclamation) or fights it (sorcery-heavy, taps out on its own turn)

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Temur Spell-slinger Specific)

> These criteria **extend** the base spell-slinger criteria. Ranges that differ from the base doc are called out; everything else (storm package, cantrip counts, recursion, hate awareness) carries over unchanged from [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md).

### 1. Mana Base Analysis (34–37 lands; three-color fixing is the key tax)

- **Land count**: Same target as base spell-slinger—**34–37** (**31–34** for dedicated storm). Temur's biggest mana-base cost is **three-color fixing**, not land count.
- **Three-color fixing (critical)**: Temur must reliably produce {U}{R}{G}. Count and weight:
  - **Triomes** (Ketria Triome / Frontier Bivouac / Spire Garden-style) — premium, also fetchable by Farseek-into-nonbasic and land ramp
  - **Untapped duals / shocks** (Steam Vents, Stomping Ground, Breeding Pool), **pain lands** (Shivan Reef, Yavimaya Coast, Karplusan Forest), **filter lands** (Cascade Bluffs, Flooded Grove)
  - **Command Tower, Exotic Orchard, any-color rocks** (Arcane Signet, Chromatic Lantern, Fellwar Stone)
  - Flag lists that lean too hard on **tapped** duals—Kalamax/reactive builds need untapped sources to hold interaction
- **Color pip demand**: Temur spell-slinger is frequently **blue-heavy** (cantrips, counters) and **red-heavy** (rituals, burn, copy) with **green as a splash for ramp**. Verify green sources support double-green ramp/payoffs while blue/red doubles are castable early.
- **Utility lands**: Alchemist's Refuge (flash enabler for Kalamax), Cephalid Coliseum, Otawara/Boseiju-style channel lands, and creature/token lands
- **MDFCs**: Spell-lands (Valakut Awakening, Bala Ged Recovery, Kazuul's Fury, Beanstalk Giant-adjacent) count as land + spell—strong density boosters (see base doc)
- **Green ramp interaction**: Because green land-fetch ramp thins and fixes, Temur can run a slightly **lower basic-heavy** manabase if it has enough fetchable duals/triomes. Verify fetch targets exist (e.g. Farseek needs a Mountain/Island-typed dual; Nature's Lore/Three Visits need a Forest-typed dual)

### 2. Mana Ramp Assessment (Target: 10–14 total sources; green land ramp is the differentiator)

Temur's defining edge over Izzet spell-slinger is **green spell-based ramp**, which is the most efficient ramp in the format and **doubles as sorcery-count and magecraft triggers**.

- **Green land ramp (target 4–7, the Temur core)**: Rampant Growth, Nature's Lore, Farseek, Three Visits, Cultivate, Kodama's Reach, Growth Spiral (instant!), Explore, Roiling Regrowth, Crop Rotation. **Prefer these over artifact rocks**—they trigger magecraft/"cast" payoffs and fix all three colors. Growth Spiral and Crop Rotation at instant speed also feed Kalamax.
- **Artifact ramp (3–6)**: Sol Ring, Arcane Signet, Izzet/Simic/Gruul Signets, Talismans, Mind Stone, Chromatic Lantern (fixing). Fewer than an Izzet build needs because green ramp covers the slot.
- **Rituals / temporary mana (2–4 proactive; 4–7 storm)**: Desperate Ritual, Pyretic Ritual, Seething Song, Rite of Flame, Jeska's Will, Mana Geyser. Storm builds lean high; big-mana/copy builds lean low.
- **Mana doublers & untap effects (0–3, uniquely strong in Temur)**: Wilderness Reclamation, Seedborn Muse, Mana Reflection, Regal Behemoth, Mirari's Wake-adjacent. These enable **instant-speed reuse** (great for Kalamax) and **fund X-spell finishers**. Evaluate as ramp **and** as build-around payoffs.
- **Ramp curve**: Majority at 2 CMC ideal; green ramp mostly sits at 2–3.
- **Cost reducers (0–2)**: Goblin Electromancer, Baral, Stormcatch Mentor. Audit benefit rate as in the base doc (~50% of spells).
- **Commander-specific ramp**: Assess whether ramp casts the commander on curve—Kalamax (4), Riku (5), **Iroh (5)**, Xyris (5). Iroh wants ramp online by turn 3–4. **Iroh Lesson-value lists:** score cost reducers and Lesson ramp with [deck-analysis-temur-iroh-lesson-value.md](deck-analysis-temur-iroh-lesson-value.md), not the Storm land/ritual bands.

### 3. Card Draw & Card Advantage (Target: 10–14 draw sources + 6–12 cantrips)

Same targets as base spell-slinger. Temur nuances:

- **Green card draw is mostly board/permanent-based** (Beast Whisperer, Guardian Project, Garruk's Uprising, The Great Henge, Sylvan Library, Mystic Remora, The One Ring). Most of these **care about creatures**, so they fit **token/creature-supported** substyles far better than lean copy/storm builds. Do **not** over-count creature-draw engines in a low-creature list.
- **Blue is still the draw backbone**: Rhystic Study, Fact or Fiction, Frantic Search, Treasure Cruise, Dig Through Time, Windfall.
- **Magecraft draw engines** (Archmage Emeritus, Enduring Curiosity, Chakra Meditation) convert every cast/copy into cards—top priority.
- **Token substyle draw**: The Locust God, Xyris (wheels), Chasm Skulker turn spells/draws into bodies **and** advantage.
- **Cantrips (6–12)**: unchanged from base doc—the engine of the archetype.

### 4. Interaction & Removal (Target: 9–13 pieces)

- **Counterspells (4–9)**: Slightly **lower ceiling** than mono-Izzet spell-slinger because green contributes **zero** counters—green's slots go to ramp. Reactive/Kalamax builds still want the high end (7–9); big-mana and token builds sit lower (4–6).
- **Green removal is fight/bite and artifact/enchantment hate, not spot creature removal**: Beast Within, Nature's Claim, Return to Nature, Krosan Grip, fight spells. Temur lacks efficient unconditional creature removal—lean on **red burn** (Lightning Bolt, Comet Storm, Blasphemous Act) and **blue bounce/counter**.
- **Board wipes (1–3)**: Blasphemous Act (efficient in Temur), Cyclonic Rift, Chain Reaction.
- **Instant-speed share**: High percentage preferred, especially for Kalamax (interaction on opponents' turns builds the commander).
- **Hate answers**: Green gives Temur **excellent enchantment/artifact removal**—a meaningful edge for answering Rule of Law, Rest in Peace, and stax (see Anti-Storm Hate Awareness in the base doc). Nature's Claim / Return to Nature at instant speed can answer hate on the go-off turn.

### 5. Win Conditions & Game Plan Coherence

Apply the base doc's framework, then add Temur-specific finishers:

- **Copy effects as scaling wins (2–6)**: Kalamax/Riku plus Reverberate, Twincast, Fork, Narset's Reversal, Increasing Vengeance, Twinning Staff. Central to the proactive substyle.
- **X-spell finishers (Temur's signature)**: Comet Storm, Electrodominance, Crackle with Power, Expansion // Explosion, Blue Sun's Zenith, Finale of Revelation, plus creature-X (Goldvein Hydra, Shivan Devastator, Ingenious Prodigy). These scale directly with green ramp + mana doublers and end games without combat. **Copying an X spell copies the chosen X** (huge with Kalamax/Riku/Twinning Staff).
- **Magecraft damage**: Guttersnipe, Coruscation Mage, Balmor as incremental/closer damage (see base doc's Practical Storm Count Guidance).
- **Storm finishers**: Aetherflux Reservoir, Grapeshot, Brain Freeze (storm builds only—use the base doc's finisher comparison table).
- **Token overrun**: Xyris/Locust God go-wide plans can win via evasive swing or Impact Tremors-style drain.
- **Backup win conditions (2–4 in the 99)**: Especially important for commander-centric copy builds (Kalamax/Riku fold if the commander is repeatedly removed).

### 6. Synergy & Card Quality

- **Commander synergy**: High for Temur—copy commanders want high instant/sorcery density; Iroh wants a full graveyard; Xyris wants wheels. Verify the 99 matches the commander's axis.
- **Green ramp double-duty**: Land-fetch sorceries count as both ramp **and** spell-count/magecraft triggers—rate them higher than equivalent artifact rocks.
- **"Dead cards"**: In lean copy/storm builds, watch for green creature-draw engines and Hydras that need a creature-heavy board to pay off—flag if under-supported.
- **Tutors (2–5)**: Green adds Gamble (red), Mystical Tutor (blue), and land tutors (Crop Rotation); black-tier tutors are unavailable, so Temur compensates with cantrips and copy redundancy.

### 7. Mana Curve Distribution

- **Average CMC (nonlands)**: Target **2.2–2.9** — slightly higher ceiling than base spell-slinger (2.0–2.8) because green ramp (2–3 CMC) and X-spell/Hydra finishers pull the curve up. Storm builds still want ≤2.0.
- **Curve shape**: Cheap cantrips + 2-CMC ramp bulge, few high-CMC finishers (X spells, mana doublers, big commanders).
- **Top-end**: 2–5 impactful high-CMC payoffs (Seedborn Muse, big X spells, Niv-Mizzet Parun).

### 8. Card Type Balance (Temur Spell-slinger Specific)

Use the base spell-slinger ranges, adjusted for green:

- **Creatures (6–20)**: Copy/storm builds lean low (6–12); token and big-mana builds run more payoff/Hydra bodies (12–20). Green mana dorks (Birds of Paradise, Gilded Goose) are acceptable ramp-creatures here even though the base doc discourages creature ramp—Temur's are efficient and enable green fixing.
- **Instants (12–24)**: Reactive/Kalamax builds skew high; instant-speed ramp (Growth Spiral) and interaction matter.
- **Sorceries (10–24)**: Green ramp, X spells, wheels, and recursion payoffs are sorceries—**expect a higher sorcery count than mono-Izzet** because the ramp package lives here.
- **Combined Instants + Sorceries (28–48)**: Same critical-mass logic as base doc.
- **Artifacts (6–12)**: Fewer than Izzet (green ramp displaces some rocks) unless artifact-payoff (Storm-Kiln Artist, Aetherflux) build.
- **Enchantments (3–8)**: Value engines, mana doublers (Wilderness Reclamation, Mana Reflection), Underworld Breach.
- **Copy effects (2–6)**: Core to proactive builds.
- **Planeswalkers (0–3)**: Ral variants, Kiora—often spell-support or extra copy.

### 9. Resilience & Protection

- Apply the base doc's spell-recursion (3–6) and combo-protection framework.
- **Commander protection is elevated for copy commanders**: Kalamax/Riku are the engine—Lightning Greaves, Swiftfoot Boots, Heroic Intervention, and counters protect the plan. Iroh is less fragile (works from graveyard recursion angle).
- **Green protection**: Heroic Intervention, Veil of Summer (protects the go-off turn and combats blue/black interaction), Blossoming Defense.
- **Untap effects double as resilience**: Seedborn Muse / Wilderness Reclamation let you hold counters up while advancing.
- **Anti-storm hate**: Apply the base doc's hate table; note Temur answers enchantment/artifact hate better than Izzet thanks to green.

### 10. Power Level Assessment

- Apply the base doc's guidance.
- **Green ramp raises consistency and speed**, which can nudge power/bracket up versus an equivalent Izzet build.
- **Salt**: Extra turns (blue/green available), stax, storm kills, Cyclonic Rift overload.

### 11. Commander Bracket Placement (WotC 2025)

Use the bracket table and levers from the base spell-slinger doc unchanged. Temur-specific notes:

- **Game Changers** commonly seen: Rhystic Study, Mystic Remora, Seedborn Muse-adjacent (not listed—verify current list), The One Ring, Jeska's Will, Underworld Breach, and copy/extra-turn enablers. Count against WotC's [Game Changers list](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta). **0 → B2 ceiling; 1–3 → B3; 4+ → B4.**
- **Combo lever**: The archetype's main bracket driver—reliable early copy loops (Dualcaster Mage + Twinflame/Ghostly Flicker), Kalamax instant loops, or storm kills → B4, and B5 if fast/protected/tutor-dense.
- **Report both** the 1–10 score and the bracket with a one-line pregame statement.

---

## Temur Spell-slinger Quick Reference

| Criterion | Copy / Value | Storm | Big-Mana X-spell | Token (go-wide) | Base Spell-slinger (all) |
|-----------|--------------|-------|------------------|-----------------|--------------------------|
| Lands | 34–37 | 31–34 | 35–37 | 34–37 | 34–37 |
| Ramp sources (total) | 10–13 | 10–14 | 12–16 | 10–13 | 10–13 |
| — green land ramp | 4–6 | 3–5 | 5–8 | 4–6 | 2–4 |
| — rituals | 2–4 | 4–7 | 1–3 | 2–4 | 2–4 |
| — mana doublers / untap | 1–3 | 0–2 | 2–4 | 1–2 | 0–1 |
| Card draw / advantage | 10–14 | 12–16 | 10–14 | 11–15 | 10–14 |
| Cantrips (additive) | 8–12 | 10–15 | 6–10 | 8–12 | 6–12 |
| Tutors | 2–4 | 4–8 | 2–4 | 2–4 | 2–5 |
| Interaction / removal | 9–13 | 8–12 | 8–12 | 8–12 | 10–14 |
| Counterspells | 5–9 | 2–4 | 3–6 | 3–6 | 6–10 |
| Copy effects | 4–6 | 2–4 | 2–5 | 2–4 | 2–6 |
| Creatures | 6–14 | 6–10 | 10–18 | 14–22 | 5–20 |
| Instants | 15–24 | 15–22 | 12–20 | 12–20 | 15–25+ |
| Sorceries | 10–18 | 20–30 | 14–24 | 12–20 | 8–25 |
| Instants + Sorceries | 30–44 | 40–50 | 30–44 | 28–40 | 28–50 |
| Spell recursion | 3–5 | 4–6 | 3–5 | 3–5 | 3–6 |
| X-spell finishers | 1–3 | 0–2 | 3–6 | 1–3 | 1–3 |
| Avg CMC (nonlands) | 2.3–2.8 | ≤2.0 | 2.5–3.2 | 2.3–2.9 | 2.0–2.8 |

> **Note**: These narrow the base spell-slinger ranges for Temur substyles. The green land-ramp row is the key Temur addition—if a "Temur" list runs fewer than ~3 green ramp spells, it is effectively an Izzet build with a green splash; weight the base doc accordingly.

---

## Temur Commander Reference

Analyst orientation—not prescriptive decklists. Map the 99 against the **primary** commander's typical substyle. Verify Oracle text for newer cards.

### Kalamax, the Stormsire

- **Substyle**: Copy / Value (Proactive), often Reactive/Tempo
- **Key abilities**: Whenever you cast your **first instant** each turn, if Kalamax is **tapped**, copy it (new targets allowed); whenever you **copy an instant**, put a +1/+1 counter on Kalamax
- **Analysis focus**: **Instant density** (sorceries are near-useless for the copy trigger—expect very few); ways to **tap Kalamax safely** (attack, convoke, tap-for-mana) and **untap effects** (Seedborn Muse, Wilderness Reclamation) for multiple copies; instant-speed ramp (Growth Spiral, Crop Rotation) and interaction that pull double duty
- **Strengths**: Turns interaction into a growing commander threat; controls the stack; huge copied X spells
- **Weaknesses**: Needs Kalamax tapped *and* untapped in the right windows; commander-dependent; sorcery-heavy lists fight the design
- **Combo note**: Copying X spells / instant loops can enable Bracket 4 lines

### Riku of Two Reflections

- **Substyle**: Copy / Value (Proactive)
- **Key abilities**: Pay {U}{R} to copy each instant/sorcery you cast; pay {G}{U} to copy each nontoken creature that enters (new targets on spell copies)
- **Analysis focus**: **Mana efficiency**—Riku wants extra mana every turn to copy, so **ramp and mana doublers are payoffs**, not just enablers; adventure/MDFC packages boost spell density without cutting creatures; both halves (spell copy + creature copy) reward a balanced list
- **Strengths**: Doubles high-impact spells and ETB creatures; extremely flexible
- **Weaknesses**: Mana-hungry (each copy costs mana); five-drop commander; folds to repeated removal without protection

### Riku of Many Paths

- **Substyle**: Copy / Value, modal-spell focused
- **Key abilities**: When you cast an instant/sorcery, an effect based on **how many modes** you chose (draw, tokens, damage/scaling)
- **Analysis focus**: **Modal spell density** (Charms, Commands, escalate/entwine, "choose one or more"); rewards a different card pool than storm—favor flexible multi-mode spells over raw cantrips
- **Strengths**: Turns modal spells into extra value; less all-in than storm
- **Weaknesses**: Payoff scales with modal count—thin on modal spells = weak commander

### Iroh, Grand Lotus

- **Substyle**: **Lesson-value primary** (see dedicated doc). Storm or Dualcaster+Twinflame is the **close**, not the scoring rubric, unless the 99 is actually a ritual-storm list with few Lessons.
- **Key abilities**: Firebending 2; **your turn only** — non-Lesson I/S flashback at mana cost; Lessons flashback {1}. CMC **5** (`{2}{G}{U}{R}`).
- **Analysis focus**: Lesson count and **cheap vs expensive** Lessons; threshold engines (3+ Lessons in GY); Iroh protection; cheap non-Lessons (full-price flashback); backups if Iroh dies. Do **not** apply the Storm land/ritual/CMC column as pass/fail.
- **Strengths**: Recasts utility every turn he lives; {1} Lessons are real card advantage; firebending 2 pays for instants in combat
- **Weaknesses**: Graveyard hate; your-turn-only flashback (yard is not interaction on opponents’ turns); 5-drop needs ramp and protection
- **Cross-ref**: **Primary rubric:** [deck-analysis-temur-iroh-lesson-value.md](deck-analysis-temur-iroh-lesson-value.md). Use the base storm framework only to audit the *secondary* close.

### Xyris, the Writhing Storm

- **Substyle**: Token spell-slinger (wheels)
- **Key abilities**: Flying; whenever an **opponent draws** cards except the first each turn, create that many 1/1 Snake tokens
- **Analysis focus**: **Wheel density** (Windfall, Wheel of Fortune, Whispering Madness, Prosperity), token payoffs and overrun/drain finishers; note this is a hybrid group-draw / go-wide plan, not a pure spell-chain
- **Strengths**: Explosive token generation off symmetrical draw; refills own hand
- **Weaknesses**: Gives opponents cards; needs a finisher to convert tokens; fragile flyer commander

### Storm, Force of Nature

- **Substyle**: Value spell-slinger (flow over spectacle)
- **Key abilities**: Verify Oracle text—rewards continued spellcasting with escalating value/pressure (magecraft-adjacent)
- **Analysis focus**: Steady cantrip + green-ramp core; magecraft/"cast" payoff creatures (Young Pyromancer, Talrand, Locust God, Archmage Emeritus); can win via incremental escalation or a single climactic turn
- **Strengths**: Flexible, resilient value engine; stays ahead on cards/tempo
- **Weaknesses**: Less explosive than dedicated storm; can spin wheels without enough closers

---

## Common Pitfalls

Apply all base spell-slinger pitfalls (spinning wheels, commander dependency, diluted spell density, no closer, insufficient recursion, top-heavy curve, neglecting artifact/enchantment interaction), plus these Temur-specific traps:

- **Under-fixing three colors**: The single most common Temur failure. Too few triomes/duals/any-color rocks strands green ramp or double-pip blue/red spells. Prioritize fixing over raw land count.
- **Over-ramping without payoff**: Green makes it easy to load 14+ ramp sources and then lack finishers or spell density. Ramp must feed X spells, copy chains, or a storm turn—ramp is not a game plan by itself.
- **Treating green creature-draw engines as spell-slinger draw**: Beast Whisperer / Guardian Project / The Great Henge need creatures. In a lean copy/storm shell they are near-dead—use blue draw and magecraft engines instead.
- **Ignoring the counterspell gap**: Green adds no counters, so a Temur build has fewer than a mono-Izzet list of the same size. Reactive/Kalamax builds must consciously reserve slots for interaction.
- **Sorcery overload in a Kalamax deck**: Kalamax only copies **instants** on the copy trigger. A sorcery-heavy Temur list actively fights Kalamax—flag it and recommend an instant-forward rebuild or a different commander (Riku, Storm).
- **Mana doublers with no instant-speed sink**: Wilderness Reclamation / Seedborn Muse untap mana that is wasted without instant-speed spells or X-spell finishers to dump it into.
- **Misclassifying a Temur creature deck**: Dragons and Animar +1/+1 counter decks are **not** spell-slinger—do not force this doc onto them. Require instant/sorcery-driven game plans (typically I+S ≥ ~30 or an explicit noncreature-cast commander).

---

## Output Format

Provide analysis in this structure:

1. **Executive Summary**: Overall viability rating, **primary and secondary substyle** (Copy/Value / Storm / Big-Mana X-spell / Token / Reactive), key strengths and weaknesses
2. **Detailed Breakdown**: Numerical scores and observations for each criterion above—include **actual card counts** for each category vs. the Temur quick-reference targets
3. **Three-Color Mana & Ramp Assessment**: Fixing sources (triomes, duals, any-color rocks) vs. color-pip demand; green land-ramp count; mana-doubler/untap package; whether the deck can cast its commander on curve
4. **Storm Package Assessment** *(dedicated Storm only)*: Evaluate the four storm components using the base doc. **Iroh Lesson-value lists skip this as a pass/fail** — use [deck-analysis-temur-iroh-lesson-value.md](deck-analysis-temur-iroh-lesson-value.md) instead.
5. **Copy / X-spell Assessment**: Copy-effect inventory and the biggest copy targets; X-spell finishers and how ramp/doublers fund them
6. **Combo Lines Identified**: List 2–4 card combo lines (infinite copies, infinite mana, storm kills) with the cards involved
7. **Recommendations**: Specific cards to add/cut with reasoning—at least **5 add** and **5 cut** candidates, prioritizing fixing and payoff coherence
8. **Power Level & Bracket**: Estimated power level (1–10) **and** Commander Bracket (1–5) with a one-line pregame bracket statement (bracket + Game Changer count + combo/storm line); compare to substyle targets
9. **Red Flags**: Critical structural issues first (three-color fixing, counterspell gap, missing finishers, commander dependency) over individual card choices

> **Base-doc crossover**: Always apply [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) in full for storm package, cantrip/ritual math, copy scaling, recursion targets, anti-storm hate, and the storm finisher comparison table. This document only layers the Temur (green + three-color) considerations on top.
