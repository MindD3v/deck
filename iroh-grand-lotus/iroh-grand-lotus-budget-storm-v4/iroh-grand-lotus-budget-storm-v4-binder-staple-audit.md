# Independent EDHREC + Binder Audit — Budget Storm V4 → Budget Lessons V5

**Date:** 2026-09-10  
**Source deck:** [iroh-grand-lotus-deck-budget-storm-v4.md](iroh-grand-lotus-deck-budget-storm-v4.md)  
**Implemented list:** [iroh-grand-lotus-deck-budget-lessons-v5.md](../iroh-grand-lotus-budget-lessons-v5/iroh-grand-lotus-deck-budget-lessons-v5.md)  
**Collection:** [ManaBox_Collection.csv](../../ManaBox_Collection.csv) — **`Binder Type = binder` only**  
**Sources:**
- [EDHREC — Iroh, Grand Lotus](https://edhrec.com/commanders/iroh-grand-lotus) (`json.edhrec.com`, **14,753** decks, rank **#132**, snapshot 2026-09-10)
- [EDHREC — Iroh / Spellslinger](https://edhrec.com/commanders/iroh-grand-lotus/spellslinger) (**964** decks)

This is a third-party pass. It does not assume the July 2026 power-up list or older budget swap docs were correct. Inclusion % is reported as data.

---

## Deck identity (the scoring rule)

**Primary plan: Lesson-value.** Iroh’s unique text is {1} flashback on Lessons. The 99 should give him cheap Lessons every game so that while he lives you keep casting spells, drawing, ramping, and answering permanents. That is how the deck stops being a glass cannon.

**Secondary plan: storm.** Reservoir, Grapeshot, Brain Freeze, Kiln Artist, rituals, Past in Flames, Breach, and Mizzix’s Mastery remain the *close* when a turn actually goes long. They are not the reason to keep a card that does nothing on a normal turn.

V4 failed on the floor: either the table allowed a 20-spell turn, or there were not enough cheap Lessons and cards to play Magic. V5 spends binder slots on that floor. It does not turn the list into a 4–5 mana Lesson-value pile (Waterbending Lesson, Zuko’s Exile). Those still punish the secondary storm close.

Recommendations are scored for: **cheap Lessons Iroh can recast, card selection, land drops, protection, then a storm finish.** Not for matching a 20-spell goldfish.

---

## 1. How to read EDHREC for this commander

Most Iroh decks are **Lesson-value**. High-synergy cards are Avatar Lessons (70–87%). Spellslinger is only **6.5%** of Iroh decks (964 / 14,753). That majority is the right *engine*. It is a bad guide for *curve*: the average list also runs 4–5 mana Lessons that would make this 99 even clunkier.

| EDHREC is useful for | EDHREC is a bad guide for |
| --- | --- |
| Cheap Lessons that cantrip, ramp, protect, or interact (flashback {1}) | 4–5 CMC Lesson value (Waterbending Lesson, Zuko’s Exile, Sokka’s Haiku) as must-includes |
| Confirming Storm-Kiln Artist, Archmage Emeritus, Guttersnipe, Stormcatch Mentor as the *close* | Game Changers with low inclusion (Fierce Guardianship 12.5%, Rhystic Study 8.6%) |
| Gran-Gran, Shared Roots, Origin of Metalbending, Boomerang Basics | Extra 3-mana Lesson reducers when this list already has three I/S reducers |

**Important interaction already on the list:** Iroh gives Lessons flashback **{1}**. **Baral**, **Goblin Electromancer**, and **Stormcatch Mentor** each reduce instant/sorcery costs by {1}. **One** of those reducers already makes Lesson flashback **free**. Uncle Iroh is not required to unlock the primary plan.

---

## 2. What V4 already has (do not cut for “staples”)

Keep the Lesson core and the storm close. Do not cut either package to make room for expensive EDHREC Lessons.

| Card | EDHREC inclusion | Why it stays |
| --- | --- | --- |
| Abandon Attachments | 87.0% (highest synergy) | Best Iroh cantrip-Lesson. Do **not** cut for Origin of Metalbending. |
| Accumulate Wisdom | 81.0% | Lesson selection that scales with Lesson count. |
| Octopus Form | 69.2% (#1 Top Card) | 1-mana hexproof Lesson. Protects Iroh so the value turns happen. |
| It’ll Quench Ya! | 69.4% | Cheap Lesson counter. |
| Combustion Technique | 67.5% | Cheap Lesson removal. |
| Iroh’s Demonstration | 65.9% | Flexible Lesson damage. |
| Storm-Kiln Artist | 57.1% | Treasure engine; also the storm close. |
| Stormcatch Mentor | 54.2% | Haste reducer. Free Lesson flashback with Iroh. |
| Archmage Emeritus | 54.8% | Draw engine for both plans. |
| Guttersnipe | 53.1% | Incremental damage from Lesson flashes; storm payoff. |
| Chakra Meditation | 46.4% | Lesson-aware draw. Turns on harder in V5 with more Lessons. |
| Solstice Revelations | 40.7% | Lesson impulse. |
| Grapeshot | 30.0% | **Secondary** storm finisher. |
| Veyran, Voice of Duality | 17.7% | Doubles Lesson and storm triggers. |
| Brain Freeze | 13.7% | **Secondary** mill finish. |
| Aetherflux Reservoir | 8.5% | **Secondary** kill. Low on EDHREC because most Iroh lists are not storm. **Keep.** |
| Baral, Chief of Compliance | 8.7% | Best reducer. **Keep.** |
| Underworld Breach | 6.2% (Game Changer) | Recursion if Iroh dies; storm backup. |
| Past in Flames | (not on commander Top 10) | Storm backup. **Keep.** |
| Rituals (Rite of Flame, Desperate/Pyretic Ritual, Seething Song, Mana Geyser) | low on commander page | Fuel for the **secondary** close. **Keep Mana Geyser.** |

---

## 3. Missing EDHREC staples (not in V4)

Inclusion = `num_decks / potential_decks` on the commander page. **Binder** = copies with `Binder Type = binder` only.

### A. High inclusion — Lesson engine vs Lesson bloat

| Card | Incl. | Synergy | Binder | Verdict |
| --- | --- | --- | --- | --- |
| Shared Roots | 83.3% | +0.73 | 1 | **Add (V5).** Rampant Growth as a Lesson. Puts a land into play. Flashback {1} is a land drop on a value turn. |
| Origin of Metalbending | 81.8% | +0.73 | 4 | **Add (V5).** Instant Lesson: Naturalize **or** indestructible. Complements Nature’s Claim; does not replace Abandon Attachments. |
| Cycle of Renewal | 79.7% | +0.72 | 3 | **Skip for V5 (Twinflame kept).** Instant Roiling Regrowth. Best unused Lesson ramp if you later cut a rock or Dualcaster. |
| Waterbending Lesson | 77.0% | +0.71 | 5 | **Next sleeve, not V5.** Best raw-draw Lesson. Primary plan wants it. Front face is {3}{U}, which still clogs storm hands. Add after V5 if the floor is still “no cards.” Cut Dualcaster or a ritual, not a cheap Lesson. |
| True Ancestry | 72.1% | +0.66 | 3 | **Skip.** Recursion + Clue. Fine in a grindier Iroh list; this 99 already recasts via Iroh. |
| Zuko’s Exile | 70.1% | +0.64 | 5 | **Skip.** {5} catch-all. Beast Within is cheaper and hits lands. |
| Uncle Iroh | 69.5% | +0.64 | 1 | **Skip.** 3-mana Lesson reducer. Baral / Electromancer / Stormcatch Mentor already make Lesson flashback free. Gran-Gran is the 1-mana Lesson-matter body. |
| Redirect Lightning | 64.9% | +0.57 | **0** | **Buy-list only.** Best missing protection staple. Not in binder. |
| Seismic Sense | 59.5% | +0.54 | 3 | **Skip.** Finds a creature or land. Lessons and cantrips need to find *spells*. |
| Hermitic Herbalist | 59.3% | +0.54 | 2 | **Skip.** Extra mana **only** for Lessons. Rocks and reducers already cover that. |
| Gran-Gran | 58.4% | +0.54 | 4 | **Add (V5).** 1-mana loot. Noncreature spells cost {1} less once 3+ Lessons are in the graveyard. Turns the primary plan on. |
| Boomerang Basics | 57.9% | +0.53 | 3 | **Add (V5).** {U} Lesson bounce; draws if you bounce your own permanent. Flashback {1}. |
| Price of Freedom | 56.3% | +0.52 | 2 | **Skip.** Nature’s Claim is the 1-mana version. |
| White Lotus Hideout | 55.9% | +0.51 | 0 | **Buy-list.** Signature Lesson land. Not in binder. |
| Energybending | 52.4% | +0.48 | 3 | **Add (V5).** {2} colorless Lesson: rainbows lands this turn and draws. Flashback {1} is a cantrip that fixes Temur. |
| Sokka’s Haiku | 52.2% | +0.48 | 2 | **Skip.** 5-mana counter. It’ll Quench Ya! already covers the Lesson counter slot. |
| Aang’s Journey | 41.8% | +0.39 | 8 | **Skip.** Worse Shared Roots (land to hand). |
| Bender’s Waterskin | 38.7% | +0.35 | 5 | **Skip.** 3-mana rock. |
| Thousand-Year Storm | 37.7% | +0.32 | 0 | **Buy-list / later.** Secondary-plan finisher. Not in binder. |
| Lost Days, Secret of Bloodbending, Elemental Teachings, Whirlwind Technique | 29–53% | high | some | **Skip.** Curve killers for both plans. |

### B. Cards that support the secondary storm close (not Top 10 Iroh)

Owned in **binder**, Temur-legal:

| Card | Binder | Role |
| --- | --- | --- |
| Sleight of Hand | 1 | 1-mana selection. Cheaper than Anticipate. Helps both plans. |
| Mizzix’s Mastery | 1 | Recasts a graveyard instant/sorcery (overload = the yard). **Secondary** close if Iroh is removed. |
| Rejuvenating Springs | 1 | Untapped dual with two opponents. Replaces always-tapped Frontier Bivouac. |
| Light Up the Stage | 3 | Spectacle {R} impulse. Optional later add over a ritual or Cycle of Renewal. |
| Lightning Bolt | 4 | Not a Lesson. Do not take it over Firebending Lesson. |

**Not in binder:** Jeska’s Will, Fierce Guardianship, Cyclonic Rift, Rhystic Study, Redirect Lightning, White Lotus Hideout, Growth Spiral, Increasing Vengeance, Thousand-Year Storm, Mystic Remora.

---

## 4. Cut candidates (V4 → V5)

Ranked most-cuttable first. Cuts are cards that do not feed **Lesson-value turns**.

| # | Cut | CMC | Why | Confidence |
| --- | --- | --- | --- | --- |
| 1 | **Fractal Summoning** | X+2 | X-token Lesson. No value, no ramp, no protect. | Firm |
| 2 | **Introduction to Annihilation** | 5 | 5-mana Lesson that draws the opponent a card. | Firm |
| 3 | **Anticipate** | 2 | Look-3 at 2 mana. Replaced by Sleight of Hand. | Firm |
| 4 | **Environmental Sciences** | 2 | Lesson ramp to **hand**. Shared Roots puts the land into play. | Firm |
| 5 | **Swiftfoot Boots** | 2 | Octopus Form + Lightning Greaves already cover Iroh. | Firm |
| 6 | **Mind Stone** | 2 | Colorless rock. Slot goes to Gran-Gran. | Firm |
| 7 | **Thrill of Possibility** | 2 | Discard-draw. Slot goes to Mizzix’s Mastery. | Firm |
| 8 | **Frontier Bivouac** | — | Always tapped. Rejuvenating Springs does not. | Firm |
| 9 | **Cycle of Renewal** *(not in V4; was a candidate add)* | 3 | Slowest new Lesson. **Not added** so Twinflame can stay. | Firm (V5 choice) |
| 10 | **Dualcaster Mage** / **Twinflame** | 3 / 2 | **Keep in V5.** Compact infinite close. Do not cut Twinflame to fit Cycle of Renewal. | Keep |

**Do not cut:** Octopus Form, Abandon Attachments, Mana Geyser, Talisman of Curiosity, Blasphemous Act (only reset).

---

## 5. Swap set — implemented in V5 (binder only)

Eight swaps. No purchases. **Twinflame stays**; **Cycle of Renewal** is the card that was not added.

| Cut | → | Add | Binder qty | Why |
| --- | --- | --- | --- | --- |
| Fractal Summoning | → | **Shared Roots** | 1 | Lesson ramp onto the battlefield; Iroh recasts {1}. |
| Introduction to Annihilation | → | **Origin of Metalbending** | 4 | Instant Lesson interaction/protection at 2 mana. |
| Environmental Sciences | → | **Boomerang Basics** | 3 | 1-mana Lesson bounce/cantrip. |
| Anticipate | → | **Sleight of Hand** | 1 | Same job, 1 mana cheaper. |
| Swiftfoot Boots | → | **Energybending** | 3 | Colorless Lesson cantrip + rainbow lands. |
| Mind Stone | → | **Gran-Gran** | 4 | 1-mana loot + Lesson-matter reducer. Primary-plan engine. |
| Frontier Bivouac | → | **Rejuvenating Springs** | 1 | Untapped G/U vs always-tapped tri-land. |
| Thrill of Possibility | → | **Mizzix’s Mastery** | 1 | Secondary close if Iroh dies. Overload is the storm turn. |

### After V5

| Metric | V4 | V5 |
| --- | --- | --- |
| Plan | Storm primary (glass cannon) | Lesson-value primary, storm secondary |
| Lessons | 10 | 11 |
| 1-mana selection | Opt, Consider, Gitaxian Probe, Brainstorm, Ponder, Preordain | + Sleight of Hand |
| Cost reducers | Baral, Electromancer, Stormcatch Mentor | + Gran-Gran (3+ Lessons in GY) |
| Recursion if Iroh dies | Past in Flames, Underworld Breach | + Mizzix’s Mastery |
| 2-card Dualcaster combo | Twinflame + Dualcaster | **Kept** |
| Always-tapped tri-land | Frontier Bivouac | Rejuvenating Springs |

### Next sleeve (not in V5)

| Cut | → | Add | When |
| --- | --- | --- | --- |
| A ritual or **Mizzix’s Mastery** | → | **Waterbending Lesson** | If games still stall on cards. Do not cut Dualcaster/Twinflame for this. |
| A ritual | → | **Cycle of Renewal** | If you want the extra Lesson ramp after all. |

---

## 6. Explicit disagreements with earlier docs

| Earlier claim | This audit |
| --- | --- |
| Storm should be the primary use of Iroh | **No.** Lesson-value is what the commander does; storm is the close. |
| Cut Octopus Form for a ramp Lesson ([edhrec-powerup-swaps-budget-storm-v4.md](edhrec-powerup-swaps-budget-storm-v4.md)) | **No.** #1 Top Card and cheapest Iroh protection. |
| Cut Abandon Attachments for Origin of Metalbending | **No.** Add Origin **in addition**. |
| Cut Mana Geyser | **No.** It is secondary-plan fuel. |
| Add Waterbending Lesson / Zuko’s Exile / Bender’s Waterskin / True Ancestry into the first 9 | Zuko’s / Waterskin / True Ancestry still **no**. Waterbending is **next**, not V5. |
| Uncle Iroh is required for free Lesson flashback | **Already true** with any one I/S reducer. |
| Keep Dualcaster + Twinflame no matter what | **V5 keeps both.** Cycle of Renewal was the card not added. |

---

## 7. Buy list (not in binder)

1. **Redirect Lightning** — 64.9% inclusion / +0.57 synergy. Protects the Lesson-value turns.
2. **White Lotus Hideout** — 55.9%. Lesson mana land.
3. **Jeska’s Will** — Game Changer ritual for the secondary close.

Do not buy Thousand-Year Storm until V5 is sleeved. The bottleneck was cheap Lesson quality, not another finisher.
