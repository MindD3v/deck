# Commander Deck Analysis Instructions — Temur Iroh Lesson-Value

> **Archetype Focus**: This document is for **Iroh, Grand Lotus** lists whose **primary plan is Lesson-value** (cheap Lessons in the graveyard, recast for {1} on your turn) and whose **secondary plan is a storm or compact combo close**. It adapts [deck-analysis.md](deck-analysis.md), [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md), and [deck-analysis-temur-spell-slinger.md](deck-analysis-temur-spell-slinger.md).
>
> **Do not score this deck as dedicated Storm.** The base spell-slinger Storm column (31–34 lands, ≤2.0 CMC, 4–7 rituals, 40–50 instants+sorceries, go-off or die) is what made earlier Iroh lists feel like a glass cannon. Use **this** doc as the primary rubric. Use the Storm package checklist only as a **secondary close audit**, not as the pass/fail for the 99.
>
> **Not a generic Lesson pile:** EDHREC’s average Iroh “Lessons” list dumps 4–5 CMC Lessons (Waterbending Lesson, Zuko’s Exile, Sokka’s Haiku). Those raise Lesson *count* and lower *chain density*. This rubric wants **cheap, recastable Lessons**, not every Lesson with the subtype.

**Published practices this file encodes** (2025–2026):

- Iroh flashback is **only on your turn**. Interaction on opponents’ turns must live in **hand**, not the graveyard ([EDHREC, Owain Roberts, Jan 2026](https://edhrec.com/articles/iroh-grand-lotus-teaching-lessons-in-universes-beyond)).
- Non-Lesson instants/sorceries flash back at **full price** — keep them cheap so Iroh can actually recast them (same article).
- You need **enough Lessons in the bin** for the {1} flashbacks and for threshold cards (Chakra Meditation, Accumulate Wisdom, Gran-Gran at 3+ Lessons) ([EDHREC primer](https://edhrec.com/articles/learning-lessons-with-iroh-grand-lotus-in-commander); [CoolStuffInc, Cummings, Dec 2025](https://www.coolstuffinc.com/a/mikecummings-seo-12152025-learning-lessons-with-iroh-grand-lotus)).
- Wins are **incremental magecraft damage** (Guttersnipe / Longshot / Fiery Inscription) plus an **optional explosive turn** once Lessons are set up — not a goldfish of 20 spells from an empty board (both articles).
- Cost reducers + Iroh make Lesson flashback **free**. One I/S reducer is enough for that; extra reducers are for non-Lessons and for Lessons from **hand**.
- Commander is **{2}{G}{U}{R}** (CMC **5**). Older notes calling Iroh a six-drop are wrong; still treat him as a **high-CMC commander** that wants ramp by turn 3–4 and **protection**.

---

## Phase 0: Card Set Familiarization (REQUIRED FIRST STEP)

Before performing any analysis, you must thoroughly familiarize yourself with the deck list and understand each card's functionality. If you don't know the card, search the web.

### Step 1: Card Inventory

- Read the complete list; commander is **Iroh, Grand Lotus** (Temur, firebending 2, flashback on your turn).
- Tag every nonland as one of: **Lesson**, **cheap non-Lesson I/S** (CMC ≤2), **expensive non-Lesson I/S** (CMC ≥3), **cost reducer**, **magecraft/cast payoff**, **threshold engine** (cares about 3+ Lessons in GY), **storm/combo close**, **ramp**, **protection**, **rock**, **land**.
- Verify Oracle text for Avatar / Strixhaven Lessons. Do not assume draft Lessons are Commander-playable.

### Step 2: Card Behavior Understanding

For each card, understand:

- **Exact abilities**: Especially Lesson vs non-Lesson (Iroh’s flashback cost differs).
- **Front-face CMC vs flashback cost**: Lesson flashback is always {1} with Iroh, regardless of printed cost. A 5-mana Lesson is still **5 mana the first time**.
- **Threshold**: Accumulate Wisdom, Chakra Meditation, Gran-Gran (and similar) turn on at **3 Lesson cards in the graveyard** — not 3 Lessons in the deck.
- **Your-turn restriction**: Iroh does not give flashback on opponents’ turns. Instant Lessons in the yard cannot be flashed back as interaction on someone else’s turn.
- **Win conditions**: Incremental ping, Reservoir, Grapeshot/Brain Freeze, Dualcaster+Twinflame, Mizzix’s Mastery / Past in Flames / Breach.

### Step 3: Card Relationship Mapping

Map packages:

- **Lesson engine**: Cheap Lessons that ramp, cantrip, bounce, protect, or answer permanents; Iroh recasts them.
- **Threshold engines**: Gran-Gran, Chakra Meditation, Accumulate Wisdom — they need Lessons **in the graveyard**, so looting/cantrips that mill or discard Lessons are enablers.
- **Cost reduction**: Baral, Goblin Electromancer, Stormcatch Mentor, Gran-Gran, Uncle Iroh, Doc Aurlock. Audit whether Lesson flashback is already free.
- **Cast payoffs**: Archmage Emeritus, Storm-Kiln Artist, Guttersnipe, Coruscation Mage, Veyran, Secrets of the Dead.
- **Yard setup**: Faithless Looting, Frantic Search, cantrips, Iroh attacking (firebending 2 is combat mana for instants).
- **Closes**: Dualcaster+Twinflame; Reservoir; Grapeshot/Brain Freeze; Mizzix’s Mastery; Past in Flames; Underworld Breach.

### Step 4: Archetype Recognition

Confirm **primary = Lesson-value**, **secondary = storm and/or compact combo**.

| Substyle | What “good” looks like | Fail mode |
| --- | --- | --- |
| **Lesson-value (this doc)** | 12–16 cheap Lessons, Iroh protected, threshold online, incremental pings | Glass cannon: no cards/mana unless a 20-spell turn |
| **Dedicated Storm** | Use [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) Storm column | Flimsy if Lesson density is low and Iroh is the only recursion |
| **Lesson-bloat tribal** | 18–25 Lessons including 4–5 CMC utility | High Lesson count, low spell velocity; Iroh recasts blanks |

If the list has **fewer than ~10 Lessons**, it is Iroh-as-Past-in-Flames, not this archetype — score it as Temur Storm instead.

### Step 5: Strategic Context

- **Turns 1–3**: Cantrips, 2-mana ramp (including Lesson ramp), Gran-Gran, rocks. Get Lessons into the yard.
- **Turns 4–5**: Iroh. Protect him (Octopus Form, Greaves, counters). Start flashing Lessons for {1}.
- **Mid game**: Threshold engines (3 Lessons in GY). Incremental Guttersnipe/Kiln Artist damage. Play Magic even if the table does not “let you storm.”
- **Close**: Dualcaster+Twinflame, Reservoir, or a real storm turn once the yard is full.
- **Iroh dies**: Past in Flames, Underworld Breach, Mizzix’s Mastery, Dualcaster line. If none of these exist, flag commander dependency.

**Only after completing this familiarization phase should you proceed to the analytical criteria below.**

---

## Analysis Criteria (Iroh Lesson-Value Specific)

### 0. Lesson package (the criterion the other docs do not have)

- **Total Lessons (target 12–16)**: Below 10, Iroh’s unique ability is underused. Above 18, you are usually adding expensive Lessons that fail the first-cast test.
- **Cheap Lessons (printed CMC ≤3) (target 10–14 of those 12–16)**: These are the ones you will cast *and* recast.
- **Expensive Lessons (printed CMC ≥4) (target 0–2)**: Solstice Revelations can stay as a one-of impulse. Waterbending Lesson, Zuko’s Exile, Sokka’s Haiku, Introduction to Annihilation, Lost Days, Whirlwind Technique are **red flags** unless the list is explicitly grinding, not chaining.
- **Lesson roles (need coverage, not a copy of EDHREC’s average list)**:
  - Ramp: Shared Roots, Cycle of Renewal, Aang’s Journey (hand only — worse)
  - Selection / cantrip: Accumulate Wisdom, Energybending, Energybending-style
  - Interaction: Origin of Metalbending, Combustion Technique, Boomerang Basics, It’ll Quench Ya!, Firebending Lesson
  - Protection: Octopus Form, Redirect Lightning
  - Draw: Waterbending Lesson (optional, high CMC)
- **Yard velocity**: Count discard/loot/surveil that can put Lessons in the GY by the time Iroh enters. Faithless Looting, Frantic Search, Gran-Gran loot, cantrips. If Lessons only hit the yard after being cast from hand, Iroh’s first turns are slower.
- **Threshold readiness**: With 12+ Lessons and some loot, 3 in GY by turn 4–5 should be realistic. If the Lesson suite is 8 cards and no loot, Gran-Gran/Chakra/Accumulate are **conditional**.

### 1. Mana Base Analysis (35–37 lands)

- **Land count**: **35–37**. Iroh is a 5-drop; do **not** use the Storm 31–34 band. EDHREC average Iroh Lessons lists sit near **35**.
- **Temur fixing**: Same as the Temur spell-slinger doc (shocks, pain lands, filters, Command Tower, Exotic Orchard). Flag always-tapped tri-lands.
- **Basics**: Enough for Shared Roots / Farseek / Nature’s Lore / Three Visits.
- **Utility**: Alchemist’s Refuge (flash on *your* long turn), Cephalid Coliseum. White Lotus Hideout is the signature Lesson land if owned.
- **MDFCs**: Same as base spell-slinger — count as land + potential spell.

### 2. Mana Ramp Assessment (Target: 10–13 sources)

- **Green land ramp (3–6)**: Prefer **Lesson ramp** (Shared Roots, Cycle of Renewal) over a fourth rock. Farseek, Nature’s Lore, Three Visits still count and are cheap non-Lessons Iroh can recast at full price.
- **Artifact ramp (3–5)**: Sol Ring, Arcane Signet, Talismans, Signets. Fewer than Izzet storm because Lesson ramp exists.
- **Rituals (2–4)**: Secondary close only. **Do not** require 4–7. Mana Geyser, Seething Song, Desperate/Pyretic Ritual, Rite of Flame are enough for a storm turn without defining the deck.
- **Cost reducers (2–4)**: **More important here than in generic spell-slinger.** Lesson flashback {1} becomes **{0}** with one reducer. Audit: if you already have three I/S reducers, Uncle Iroh is redundant for flashback (still reduces Lessons from **hand**). Gran-Gran is the 1-mana Lesson-matter body.
- **Hermitic Herbalist**: Extra mana **only** for Lessons — optional, not a ramp staple for hybrid lists.

### 3. Card Draw & Card Advantage (Target: 10–14 draw + 6–10 cantrips)

- **Do not require Storm’s 10–15 cantrips.** Lesson flashbacks *are* extra spells; the floor is “always have a {1} play,” not “goldfish 15 cantrips.”
- **Magecraft / GY draw engines (2–4)**: Archmage Emeritus, Chakra Meditation, Secrets of the Dead. These convert Iroh turns into cards — the actual fix for “not enough resources.”
- **Burst (2–4)**: Windfall, Frantic Search, Expressive Iteration, optional Waterbending Lesson.
- **Cantrips (6–10)**: Opt, Consider, Ponder, Preordain, Brainstorm, Gitaxian Probe, Sleight of Hand. Prefer CMC 1. Anticipate at 2 is a cut candidate.
- **Tutors (2–4)**: Mystical Tutor, Gamble. Temur has no black tutors.

### 4. Interaction & Removal (Target: 8–12 pieces)

- **Counterspells (3–6)**: Between Storm (2–4) and generic slinger (6–10). You need answers **from hand** because Iroh is your-turn only. It’ll Quench Ya! counts as a Lesson counter.
- **Permanent answers**: Nature’s Claim, Origin of Metalbending, Beast Within, Boomerang Basics. Green is the anti-stax color (Rule of Law, Rest in Peace).
- **Board wipes (1–2)**: Blasphemous Act.
- **Hate**: Same table as the base spell-slinger Anti-Storm list — this deck still dies to Rule of Law and graveyard hate.

### 5. Win Conditions & Game Plan Coherence

**Primary (must be real without a 20-spell turn):**

- Magecraft damage: Guttersnipe, Coruscation Mage, Veyran doubling. Each Iroh Lesson flash is a ping.
- Repeatable Iroh turns that advance board, cards, and lands.

**Secondary closes (need at least two of these families):**

- Compact combo: Dualcaster Mage + Twinflame (disclose; two-card infinite).
- Storm finishers: Aetherflux Reservoir, Grapeshot, Brain Freeze.
- Recast: Mizzix’s Mastery, Past in Flames, Underworld Breach.

**Do not** fail the deck for missing a complete four-piece Storm package if Lesson-value and one compact close are present. **Do** fail it if the only win is “maybe we chain 20 spells.”

### 6. Synergy & Card Quality

- **Commander synergy**: High — most instants/sorceries should be worth recasting. Expensive non-Lessons that you will never flash back are dead in the yard.
- **Lesson quality > Lesson count**.
- **Dead cards**: X-token Lessons, 5-mana exile-and-draw-them-a-card, combat Lessons with no spell synergy.

### 7. Mana Curve Distribution

- **Average CMC (nonlands)**: **2.1–2.6**. Higher than Storm (≤2.0), lower than generic Temur X-spell (2.5–3.2).
- **Shape**: Heavy 1–2. Iroh at 5 is the main top-end permanent besides Kiln Artist / Emeritus / Reservoir / Mastery.
- **Flag**: Every 4+ CMC Lesson that is not a one-of finisher.

### 8. Card Type Balance

| Category | Lesson-value (this doc) | Storm (do not use as primary) |
| --- | --- | --- |
| Lands | 35–37 | 31–34 |
| Creatures | 10–16 | 5–8 |
| Instants | 14–22 | 15–22 |
| Sorceries | 12–20 | 20–30 |
| Instants + Sorceries | 32–42 | 40–50 |
| Lessons | 12–16 | incidental |
| Artifacts | 6–10 | 8–15 |
| Enchantments | 3–6 | 3–8 |
| Copy effects | 1–3 (Dualcaster; Mastery) | 2–4 |
| Rituals | 2–4 | 4–7 |

### 9. Resilience & Protection

- **Iroh protection (required)**: At least **2–3** of: Octopus Form, Lightning Greaves, Swiftfoot Boots, Redirect Lightning, counters. Iroh is the Lesson engine; without him you have a worse Temur slinger.
- **Spell recursion beyond Iroh (2–4)**: Past in Flames, Underworld Breach, Mizzix’s Mastery, Chakra Meditation ETB. Iroh *is* recursion, but graveyard hate and commander tax need backups.
- **Your-turn limitation**: Do not count yard Lessons as interaction on opponents’ turns.

### 10. Power Level Assessment

- Lesson-value hybrid with a two-card infinite and Reservoir sits **focused/upgraded**, not cEDH storm.
- Salt: storm kills, Twinflame infinite, Windfall, Breach.

### 11. Commander Bracket Placement (WotC 2025)

Use the base spell-slinger bracket table.

- **Dualcaster + Twinflame** is a two-card infinite. Intent is typically **Bracket 3** if it is not early, tutored, and protected; pods may read it as **Bracket 4**. Disclose.
- **Underworld Breach** is a Game Changer. Count GCs: 0 → B2 ceiling; 1–3 → B3; 4+ → B4.
- Pregame line: bracket + GC count + “Lesson-value Iroh, Dualcaster+Twinflame, storm finishers.”

---

## Quick Reference vs Other Rubrics

| Criterion | Iroh Lesson-value | Temur Storm | Spell-slinger (all) |
| --- | --- | --- | --- |
| Lands | 35–37 | 31–34 | 34–37 |
| Lessons | 12–16 (mostly CMC ≤3) | not a target | n/a |
| Ramp total | 10–13 | 10–14 | 10–13 |
| Rituals | 2–4 | 4–7 | 2–4 |
| Cost reducers | 2–4 (Lesson flashback math) | 0–2 (audit harshly) | 0–2 |
| Draw + cantrips | 10–14 + 6–10 | 12–16 + 10–15 | 10–14 + 6–12 |
| Counterspells | 3–6 | 2–4 | 6–10 |
| I+S | 32–42 | 40–50 | 28–50 |
| Spell recursion besides Iroh | 2–4 | 4–6 | 3–6 |
| Avg CMC (nonlands) | 2.1–2.6 | ≤2.0 | 2.0–2.8 |
| Primary win | Incremental pings + Iroh turns | One turn kill | Varies |
| Secondary win | Twinflame / Reservoir / storm | — | Varies |

---

## Common Pitfalls

- **Scoring the list with the Storm column.** That is how you cut Octopus Form, keep 7 rituals, and call 35 lands “too many.”
- **Too few Lessons.** Iroh becomes Past in Flames in the command zone; games are feast-or-famine.
- **Too many expensive Lessons.** High inclusion on EDHREC ≠ first-castable. Flashback {1} does not fix a 5-mana dead draw.
- **Assuming Uncle Iroh is mandatory** when Baral / Electromancer / Stormcatch Mentor already make Lesson flashback free.
- **Cost-reducer skepticism from the generic slinger doc.** That doc assumes many 1-pip cantrips with no generic mana. Iroh Lesson flashback is **{1} generic** — reducers are on-rate.
- **Counting GY Lessons as instant-speed interaction.** Iroh is your turn only.
- **No closer except storm.** If Guttersnipe is the only non-storm win and Twinflame is cut, the deck is still a glass cannon.
- **No Iroh protection.** 5 mana and the whole engine.
- **No answer to Rule of Law / Rest in Peace.** Same as storm, because you still cast many spells and recast from the yard.

---

## Output Format

1. **Executive Summary**: Viability; **primary = Lesson-value**, **secondary = storm/combo**; strengths/weaknesses. State explicitly if the list still plays like Storm.
2. **Lesson Package**: Total Lessons, cheap vs expensive, roles, threshold readiness, yard velocity.
3. **Detailed Breakdown**: Counts vs this doc’s quick reference (not the Storm column).
4. **Iroh / Recursion**: Protection; backups if Iroh is removed; your-turn limitation.
5. **Secondary Close Audit**: Twinflame line; Reservoir/Grapeshot/Brain Freeze; Mastery/PiF/Breach. Storm’s four components as a *close*, not a requirement.
6. **Combo Lines**: Dualcaster+Twinflame and any others.
7. **Recommendations**: Adds/cuts that raise **Lesson quality and floor**, not storm count.
8. **Power Level & Bracket**: 1–10 and bracket; disclose infinite + GCs.
9. **Red Flags**: Lesson count, expensive Lessons, missing protection, missing non-storm win, treating 31 lands as a target.

> **Crossover**: For three-color fixing, green ramp, and Temur commander notes, still read [deck-analysis-temur-spell-slinger.md](deck-analysis-temur-spell-slinger.md). For storm *finisher math* (Grapeshot vs Reservoir) and hate cards, use [deck-analysis-spell-slinger.md](deck-analysis-spell-slinger.md) as a **reference table**, not the scoring targets.
