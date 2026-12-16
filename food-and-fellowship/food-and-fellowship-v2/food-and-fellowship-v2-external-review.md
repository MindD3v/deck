# Food and Fellowship — v2 External Review (EDHREC + Upgrade Guides)

> **Note:** links to earlier versions in this file point to files that were removed from the working tree. They exist in the repo history (commit `31b3077`).

Reviewed list: [`food-and-fellowship-v2.md`](food-and-fellowship-v2.md)
Prior analysis: [`food-and-fellowship-v2-analysis.md`](food-and-fellowship-v2-analysis.md)
Swap history: [`food-and-fellowship-v1-swaps.md`](../food-and-fellowship-v1/food-and-fellowship-v1-swaps.md)
Framework: [`deck-analysis-abzan-food-lifegain-midrange.md`](../../deck-analysis/deck-analysis-abzan-food-lifegain-midrange.md)

Review date: 2026-09-07. Purpose: compare the sleeved v2 list against current online consensus and live EDHREC data, then flag **gaps** (things consensus wants that v2 lacks) and **disagreements** (places v2 deliberately or accidentally diverges from consensus).

---

## 1. Executive Summary

**The v2 build holds up well.** Every headline recommendation from every upgrade guide — Academy Manufactor, Trail of Crumbs, Peregrin Took, Samwise Gamgee, Gyome, Blossoming Bogbeast, Cauldron Familiar, Witch's Oven, Scavenging Ooze — is already sleeved. There is no case where the deck added something the community considers a mistake.

Three findings actually change what to do next:

1. **`The Shire` is the single biggest omission, and it is already owned** (Cactuar Binder). It is played by **74% of Food-themed** and **76% of aristocrats-themed** Frodo/Sam decks, the highest-synergy card missing from the list, and it costs $0 to add.
2. **`The Battle of Bywater` fixes the exact weakness the v2 analysis already flagged.** That analysis called out "only two wraths, both of which reset my own Food board." Bywater destroys only power 3+ (your Halflings and Sam survive) *and* creates a Food per surviving creature. 66% inclusion, ~$3.77.
3. **Four card texts in the existing documents are wrong**, and two of them change strategic conclusions — Academy Manufactor is narrower than documented, and Blossoming Bogbeast is much stronger. Details in §5.

The deck's real gap is not power; it is that the **Frodo half of the command zone is doing almost nothing**, and consensus has a cheap fix (`Call of the Ring`) that the prior planning never considered.

---

## 2. Method and a Necessary Caveat

### Sources

| Source | What it contributes |
| --- | --- |
| [EDHREC commander page](https://edhrec.com/commanders/frodo-adventurous-hobbit-sam-loyal-attendant) (live JSON, 26,513 decks) | Raw inclusion + synergy scores |
| [EDHREC Food theme page](https://edhrec.com/commanders/frodo-adventurous-hobbit-sam-loyal-attendant/food) (1,345 decks) | Food-focused builds only |
| [EDHREC aristocrats theme page](https://edhrec.com/commanders/frodo-adventurous-hobbit-sam-loyal-attendant/aristocrats) (238 decks) | Closest match to v2's actual plan |
| [EDHREC Precon Upgrade Guide](https://edhrec.com/articles/food-and-fellowship-precon-upgrade-guide) (Scrap Trawlers) | Named adds/cuts with reasoning |
| [Draftsim — 19 Easy Changes](https://draftsim.com/food-and-fellowship-upgrade-guide/) | Budget swap list |
| [Draftsim — Frodo/Sam deck guide](https://draftsim.com/frodo-and-sam-edh-food-theme-deck/) | High-power combo lines |
| [Cardgamebase — Top 3 Upgrades](https://cardgamebase.com/food-and-fellowship-upgrade-guide/) | Mithril Coat, Gyome, Manufactor |
| Scryfall API | Oracle text verification + current USD prices |
| `ManaBox_Collection.csv` | Ownership check on every candidate |

### The caveat that changes how to read EDHREC here

**Raw inclusion percentages on this commander are badly distorted by unmodified precon lists.** Food and Fellowship is a preconstructed deck, so roughly 26,000 registered lists include a large number of people who registered the box as-is. The effect is visible and severe:

| Card | Raw inclusion | Reality |
| --- | --- | --- |
| Rapacious Guest | **78%** | Every guide cuts it; v2 cut it in Tier F |
| Prize Pig | 62% | v2 cut it in Tier E |
| Gollum, Obsessed Stalker | 62% | v2 cut it in Tier F |
| Cauldron Familiar | 24% | Universally recommended add |
| Witch's Oven | 8.7% | Universally recommended add |
| Lightning Greaves | 10.5% | The framework's top protection slot |

So a card sitting at 60–80% mostly means "it came in the box," and a strong non-precon card looks artificially unpopular. **The theme pages are the honest comparison**, because a deck only gets tagged `Food` or `aristocrats` if someone actually built toward that plan. All percentages below are given for the theme subsets where it matters.

### Alignment score

| Comparison set | Cards played by ≥30% of those decks | v2 already has |
| --- | --- | --- |
| Food theme (1,345 decks) | 91 | **57 (63%)** |
| Aristocrats theme (238 decks) | 83 | **43 (52%)** |

Most of the shortfall is the mana base (shocks, fetches, Triome) plus a handful of $10–$60 staples, which is expected for a build with a $50 singles cap.

---

## 3. Where v2 Agrees With Consensus

No action needed on any of these; recording them so future passes don't relitigate settled decisions.

**Every named add from the EDHREC upgrade guide is in the list** except three (see §4): Academy Manufactor, Trail of Crumbs, Peregrin Took, Gyome, Blossoming Bogbeast, Scavenging Ooze. **Every named cut is out**: Generous Ent, Sylvan Offering, Woodfall Primus, Call for Unity, Eagles of the North, Great Oak Guardian, Crypt Incursion, Mentor of the Meek, Butterbur, Hithlain Rope.

Draftsim's list matches too: Trail of Crumbs, Witch's Oven, Cauldron Familiar, Peregrin Took, Samwise Gamgee, Gyome, Academy Manufactor are all sleeved.

In the aristocrats subset — the group building the same plan as v2 — the deck's core is close to universal: Samwise Gamgee 94%, Peregrin Took 94%, Academy Manufactor 87%, Mirkwood Bats 86%, Gilded Goose 76%, The Gaffer 70%, Tireless Provisioner 64%, Delighted Halfling 59%, Nadier's Nightblade 56%. The Tier A/B/C/F selections were the right ones.

---

## 4. Gaps — What Consensus Wants That v2 Doesn't Have

Ordered by value per dollar. Ownership verified against `ManaBox_Collection.csv`.

### Tier G1 — free (already owned) or under $5

| Add | Cost | Food theme | Aristocrats theme | Why it matters here |
| --- | --- | --- | --- | --- |
| **The Shire** | **$0 — owned, Cactuar Binder** | **74%** | **76%** | Highest-synergy missing card, period. `{1}{G}, {T}, Tap an untapped creature: Create a Food` is a **repeatable Food source in a land slot**. Enters untapped because the deck runs 14 legendary creatures (12 in the 99 plus both commanders). Every activation triggers Mirkwood Bats, Belladonna Took, and Rosie; with Peregrin + Manufactor a single activation becomes six tokens. |
| **The Battle of Bywater** | ~$3.77 | **66%** | **66%** | Destroys all creatures with power 3+, then makes a Food per creature you *still* control. Your Halflings, Sam (2/4), Frodo (1/3), Familiar, and Goose all live. This is the asymmetric wipe the v2 analysis said was missing. Draftsim recommends it explicitly over Toxic Deluge. |
| **Call of the Ring** | ~$4.96 | **57%** | **54%** | **The fix for the dead Frodo half.** Frodo only tempts the Ring if you gained 3+ life *that turn*; Call of the Ring tempts every upkeep unconditionally, so Frodo's "tempted twice or more → draw" clause comes online by turn 3–4 instead of "medium reliability." Also draws a card per tempt for 2 life, which this deck pays trivially. |
| **Night of the Sweets' Revenge** | ~$1.06 | **40%** | 36% | Foods gain `{T}: Add {G}` — Food becomes ramp **without sacrificing it**, so the same token still feeds Trail, Familiar, and Bats later. Also a hard-cast Overrun as a second finisher. Cheapest meaningful add on this list. |
| **Mortality Spear** | ~$0.34 | — | — | Both the EDHREC guide and Draftsim call this a straight upgrade over Mortify. Destroys *any* nonland permanent and costs {2} less if you gained life this turn — realistically a 2-mana instant-speed Vindicate in this deck. |
| **Idol of Oblivion** | ~$2.27 | 24% | **33%** | `{T}: Draw a card` if you made a token this turn. Sam alone turns it on every combat. Colorless, 2 CMC. |
| **Staff of the Storyteller** | **$0 — owned, SLD ×2** | — | — | Already identified as binder-available in the v1 swaps doc and in the v2 analysis's "next adds," and still not applied. Draw on creature-token creation. |

**Subtotal to buy: ~$12.40** for five cards, plus two free from binders. That fits inside the ~$14 the swaps doc says remains under the $50 cap.

### Tier G2 — meaningful but $7+

| Add | Cost | Food theme | Note |
| --- | --- | --- | --- |
| **Temple Garden / Overgrown Tomb / Godless Shrine** | owned | 36% / 36% / 35% (**64% / 65% / 61%** in aristocrats) | **Applied** (D6–D8) — Graypelt Refuge / Ash Barrens / Scoured Barrens cut. |
| **Elanor Gardner** | ~$7.09 | **56%** | Food on ETB, then a free basic land onto the battlefield at end step whenever you sacrificed a Food. Ramp stapled to the engine. Notably absent from all prior planning tiers. |
| **Nuka-Cola Vending Machine** | ~$24.30 | 44% | **62% in aristocrats.** Repeatable Food *and* a Treasure every time you sacrifice one. Powerful but priced like a Tier D splurge. |
| **Bilbo, Fellow Conspirator** | ~$14.13 | 47% | **54% in aristocrats.** "If you would create a Food, instead create a Food and a Treasure" — a third token multiplier alongside Manufactor and Peregrin. |
| **Mithril Coat** | ~$31.92 | 15% | Cardgamebase's #1 pick. Flash + indestructible + free attach to a legend = protects Sam at instant speed through a wrath. Expensive for the third protection slot; Swiftfoot Boots is the budget stand-in. |

### Tier G3 — flagged, but recommend **against** at Bracket 3

| Card | Why it shows up | Why to skip |
| --- | --- | --- |
| **Experimental Confectioner** (~$8.40) | 43% in aristocrats; Draftsim builds around it | **Two-card infinite with Peregrin Took**, which is already in the deck: sacrifice three Foods to Peregrin → Confectioner makes three Rats → Peregrin makes a Food with each → draw your entire library. This is a compact, cheap, tutorable infinite and reads as **Bracket 4 intent**, not 3. Same category as the Exquisite Blood plan already flagged. |
| **The One Ring** (~$50+) | 32% inclusion; a Game Changer | Would make 2 Game Changers (still legal at B3), but it is expensive and does not advance the Food plan. |
| **Chatterfang, Squirrel General**, **Jaheira**, **Lotho, Corrupt Shirriff**, **Agent of the Iron Throne**, **Marionette Apprentice**, **Kambal** | 39–63% in aristocrats | All real cards, but they pull toward a **token/aristocrats build** rather than Food+lifegain midrange. The framework explicitly warns against cutting Food producers for more Blood Artist effects. Note only if the deck's identity intentionally shifts. |

---

## 5. Corrections to the Existing Documents

Oracle text verified via Scryfall on 2026-09-07. Two of these change conclusions.

### 5.1 Academy Manufactor — documented text is wrong and too broad

`food-and-fellowship-v2.md` records: *"If you would create one or more tokens, create that many tokens plus an additional Clue, Food, and Treasure tokens."*

Actual text: **"If you would create a Clue, Food, or Treasure token, instead create one of each."**

Two differences that matter. Manufactor only applies to **Clue, Food, and Treasure** tokens — it does **nothing** for the deck's Halfling tokens (Farmer Cotton, Merry, Field-Tested Frying Pan, Dawn of Hope Soldiers, Assemble the Entmoot Treefolk). And it *replaces* the token rather than adding to it, so one Food becomes exactly three tokens, not four. The prose elsewhere in the analysis ("turns each Food into Food+Clue+Treasure") is correct; only the card table is wrong.

### 5.2 Blossoming Bogbeast — documented text understates it substantially

Recorded: *"Whenever you gain life, put a +1/+1 counter on this creature. Whenever this creature attacks, it gains trample and gets +X/+X."*

Actual text: **"Whenever this creature attacks, you gain 2 life. Then creatures you control gain trample and get +X/+X until end of turn, where X is the amount of life you gained this turn."**

There is no +1/+1 counter clause, and critically the pump is **team-wide, not self-only**, and it gains 2 life on its own trigger so it always pumps for at least +2/+2 with trample unaided. This is an Overrun, not a big body. The v2 analysis rates the combat vector "Medium"; with the real text, on a board of Halflings after a lifegain turn, **combat is a legitimate primary kill**, not a backup. Worth re-rating in the next analysis pass.

### 5.3 Cauldron Familiar — missing the drain, and a phantom death trigger

Recorded: *"Whenever this creature enters or dies, you gain 1 life."*

Actual text: **"When this creature enters, each opponent loses 1 life and you gain 1 life."**

It is **enters-only** (no death trigger), and it **drains each opponent**, which the documentation omits entirely. Net effect: the Cat/Oven loop is somewhat better than documented in a 4-player pod (3 damage per loop from the Familiar alone), but it does not trigger twice per cycle.

### 5.4 The "signature loop" attributes a discount Sam doesn't provide

The v2 analysis writes the loop as `→ (Sam discounts Food) sac Food → Familiar returns`. Sam reduces **activated abilities of Foods you control**. Returning Cauldron Familiar is an activated ability of *Cauldron Familiar* that happens to cost a Food sacrifice — Sam does not touch it, and it costs no mana anyway. Sam's discount applies to the Food's own `{2}, {T}, Sacrifice: gain 3 life`, taking it to `{1}`. The loop still works exactly as intended; the annotation is just misattributed.

### 5.5 Minor

`Sanguine Bond` is recorded correctly. `Mirkwood Bats`, `Nadier's Nightblade`, `Al Bhed Salvagers`, `Witch of the Moors`, `Trail of Crumbs`, `Peregrin Took`, `Samwise Gamgee`, `Belladonna Took`, and both commanders all verified accurate.

---

## 6. Disagreements — Where v2 Diverges, and Who Is Right

### v2 is right; the data is misleading

| v2 decision | Apparent conflict | Verdict |
| --- | --- | --- |
| Runs **Lightning Greaves** | Only 10.5% inclusion, **negative** synergy (−0.05) | **Keep.** Precon skew — Greaves isn't in the box, so it can't show up in the ~19,000 unmodified lists. The framework ranks Sam protection as a top-4 priority and the guides agree Sam is the engine. |
| Runs **Witch's Oven** | 8.7% overall, 6.6% in Food theme | **Keep.** Draftsim recommends it by name; it's the deck's only free sac outlet and the other half of the Familiar loop. |
| Cut **Rapacious Guest** (78% inclusion, highest raw synergy on the page) | Looks like cutting the deck's best card | **Correct cut.** Draftsim cuts it explicitly ("a bit slow"). Its 78% is pure precon inclusion. |
| Cut **Rogue's Passage** (58% in Food theme) | Lost the evasion slot | **Defensible.** Gyome's `{T}, tap two Foods: target creature can't be blocked` covers the same role on an engine piece. |
| Cut **Prize Pig, Gollum, Lobelia, Gwaihir, Motivated Pony, Shire Shirriff** (38–62% each) | Six popular cards gone | **Correct.** All six are precon flavor slots; the EDHREC guide cuts most of them by name. |
| Runs **Path to Exile** | Draftsim recommends against it ("ramps the opponent") | **Keep, minor.** One basic land is a fine rate for 1-mana unconditional exile at this power level. |

### v2 may be wrong

| v2 decision | The problem | Suggested fix |
| --- | --- | --- |
| **Cut Dusk // Dawn for Tireless Tracker (Tier F5)**, leaving Fumigate + Toxic Deluge | Both remaining wipes are symmetric and destroy your own Food producers — the analysis flags this itself. Dusk // Dawn was the *asymmetric* one (destroys power 3+, and Dawn rebuys your small creatures later). | Don't undo F5 — Tracker is good. Add **The Battle of Bywater**, which does the same asymmetric job better and adds Food. |
| **Keeps Toxic Deluge as the sole Game Changer** | Deluge is a symmetric wipe in a board-centric deck, and it's the only thing holding the list at Bracket 3 rather than 2. | Optional: swap **Toxic Deluge → The Battle of Bywater**. Draftsim recommends this exact swap. Side effect: **0 Game Changers, making the deck Bracket 2 eligible** — a lever worth knowing about, not necessarily pulling. |
| **Rampant Growth (Tier A4)** | 12.6% in Food theme, −0.12 synergy. `Many Partings` (48%) is the on-theme option. | Honest read: **Many Partings is not a strict upgrade** — it puts the land in *hand*, so it fixes without ramping, while Rampant Growth actually ramps. Keep Rampant Growth if you want the acceleration; take Many Partings only if you value the extra Food trigger more (Bats/Belladonna/Peregrin/Manufactor). Low priority either way. |
| **Fabled Passage over Evolving Wilds (Tier F2)** | 7.7% inclusion vs. 38% for Evolving Wilds | Fabled Passage is genuinely the better card and both trigger the same landfall. Ignore the data here; the gap is precon skew again. |
| **Frodo treated as a payoff with no support** | The analysis rates "Ring grind" as *Medium — needs 3 life/turn*, and then nothing in Tiers A–F addresses it. No prior document evaluates `Call of the Ring`. | **Real planning gap.** Add Call of the Ring (§4). |
| **`Merry, Warden of Isengard` still in the 99** | Flagged as a cut candidate in the prior analysis twice and still sleeved | Merry is the natural cut slot for any G1 add. Note that Merry's tokens are Halflings, which — per §5.1 — Academy Manufactor does *not* multiply. |

---

## 7. Proposed Tier G

Cuts drawn from the prior analysis's own "remaining cuts" list plus the lowest-synergy remaining slots. Land count stays at **38**.

| # | Remove | Add | Cost | Rationale |
| --- | --- | --- | --- | --- |
| G1 | 1× **Forest** (10 → 9) | **The Shire** | **$0 (owned)** | Highest-synergy missing card; still a green source, plus repeatable Food |
| G2 | **Merry, Warden of Isengard** | **Call of the Ring** | $4.96 | Turns Frodo from a flavor payoff into a draw engine; Merry is the standing cut candidate |
| G3 | **Fumigate** | **The Battle of Bywater** | $3.77 | Asymmetric wipe that spares your board and makes Food; keeps wipe count at 2 |
| G4 | **Mortify** | **Mortality Spear** | $0.34 | Wider targets, usually cheaper — consensus straight upgrade |
| G5 | ~~**Assemble the Entmoot**~~ | — | — | **Cut for Exquisite Blood** (applied) |
| G6 | **Chromatic Lantern** | **Staff of the Storyteller** | **$0 (owned)** | 10 ramp sources → 9 (still in the 9–12 band); adds a draw source |

**Purchase subtotal: ~$10.13.** Fits under the ~$14 remaining from the $50 cap.

**Effect on framework counts:** Food producers 17 → 19 (+The Shire, +Night of the Sweets' Revenge). Card draw 10 → 12 (+Call of the Ring, +Staff). Wipes stay at 2 but one is now asymmetric. Ramp 10 → 9. Game Changers unchanged at 1. **Bracket stays 3.**

Then, in priority order for later spending: **Elanor Gardner** (~$7.09), **Idol of Oblivion** (~$2.27). (Abzan shocks already applied.)

---

## 8. Open Questions

1. **Bracket intent.** Two cheap infinites are one card away: Peregrin Took + Experimental Confectioner ($8.40) and Sanguine Bond + Exquisite Blood ($36.25). Both push toward Bracket 4. Confirm the pod's target before buying either. The Confectioner line is the cheaper and faster of the two and would be the more disruptive addition.
2. **Toxic Deluge.** Keeping it holds the deck at exactly 1 Game Changer and Bracket 3; cutting it for Bywater makes the deck Bracket 2 legal. Which is the better fit for the table?
3. **Identity drift.** The aristocrats theme page suggests Lotho, Kambal, Marionette Apprentice, and Agent of the Iron Throne. Adopting them would move the deck from "Food midrange with aristocrats spice" to "aristocrats with a Food engine." The framework advises against; worth a deliberate decision rather than drift.
4. **Documentation fix.** §5 corrections should be applied to `food-and-fellowship-v2.md`'s card table and the `Signature loop` block in `food-and-fellowship-v2-analysis.md`, and the combat win vector re-rated from Medium given Bogbeast's real text.

---

*Data pulled 2026-09-07 from EDHREC (26,513 Frodo//Sam decks; 1,345 Food-tagged; 238 aristocrats-tagged) and Scryfall USD market prices.*
