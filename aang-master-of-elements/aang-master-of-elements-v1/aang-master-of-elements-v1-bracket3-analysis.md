# Aang, Master of Elements v1 — Bracket 3 Optimization Analysis

This document applies Wizards’ **Commander Brackets** framework to [aang-master-of-elements-v1.md](aang-master-of-elements-v1.md) and defines a **tiered upgrade path** from the deck’s current **Bracket 2–3** position to **Bracket 3 optimized**. Technical scoring and card behavior are in [aang-master-of-elements-v1-analysis.md](aang-master-of-elements-v1-analysis.md).

---

## 1. Executive Summary

| | v1 today | Bracket 3 optimized (target) |
|---|----------|------------------------------|
| **WotC bracket** | Straddles **Core (2)** and **Upgraded (3)** | Firm **Upgraded (3)** with deliberate slot choices |
| **Game Changers** | 0 | 0–3 (optional ceiling) |
| **Power (internal)** | ~6.7/10 | ~7.0–7.5/10 |
| **Goldfish** | First flip ~T7–9; win ~T12–14 | First flip ~T6–8; win ~T9–12 |
| **Deck budget** | ~$70–85 | Tier-dependent (see below) |

**Core thesis:** v1 already passes Bracket 3 **rules** (no Game Changers, no MLD, no early infinites). It falls short on **intent**—WotC’s main signal for Upgraded decks: every slot should be the best card for the job, not a low-impact bending placeholder. The transform engine, Lesson graveyard package, and Katara doubling are Bracket 3–quality; mana consistency, interaction depth, and missing EDHREC Avatar staples hold the list back.

**Three upgrade tiers:**

| Tier | Cost | Expected outcome |
|------|------|------------------|
| **0 — Collection** | $0 | Bracket 3 **floor** (0 GC): tighter synergy, better draw doubling; still mana-weak |
| **1 — Budget** | ~$50 | **Solid Bracket 3** (0 GC): EDHREC Avatar core + fixing + removal |
| **2 — Optimized** | ~$100+ | **Bracket 3 ceiling** (1–3 GC): Rhystic / Rift / protection tier |

```mermaid
flowchart TB
  v1[v1 Bracket 2-3]
  t0[Tier 0 Collection swaps]
  t1[Tier 1 ~50 USD buys]
  t2[Tier 2 Game Changers]
  b3[Bracket 3 Optimized]
  v1 --> t0 --> t1 --> t2 --> b3
```

---

## 2. Commander Brackets Primer (WotC 2025)

Wizards replaced the informal 1–10 power scale with **five brackets** for matchmaking and pre-game alignment. The system is in **beta**; **deckbuilding intent matters more than checklists** ([April 2025 update](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-april-22-2025)).

### Primary sources

- [Introducing Commander Brackets Beta](https://magic.wizards.com/en/news/announcements/introducing-commander-brackets-beta) (Feb 2025)
- [Commander Brackets Beta Update – April 22, 2025](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-april-22-2025)
- [EDHREC Guide to Commander Brackets](https://edhrec.com/guides/edhrec-guide-to-commander-brackets) (updated Oct 2025)

### Five brackets (quick reference)

| Bracket | Name | Experience | Deck-building |
|---------|------|------------|---------------|
| **1** | Exhibition | Theme-first; winning secondary | No Game Changers; no combos / MLD / extra-turn chains; tutors sparse |
| **2** | Core | ~modern precon; big turns, ~9+ turns | No Game Changers; no combos / MLD; extra turns not chained; tutors sparse |
| **3** | **Upgraded** | Stronger than precon; ends a turn or two sooner | **Up to 3 Game Changers**; no MLD; no *early* cheap 2-card infinites; extra turns not chained; tutors sparse |
| **4** | Optimized | High power; fast starts, tutors, MLD possible | Banned list only |
| **5** | cEDH | Competitive / meta-driven | Banned list only |

**Mass land denial** (Armageddon, Winter Orb, Blood Moon-style plans, etc.) is excluded from Brackets **1–3**.

### Game Changers

A single watch-list of format-warping cards. Bracket 3 allows **up to three** in the 99; Bracket 4+ has no cap. A deck **does not need** any Game Changers to be Bracket 3—many upgraded lists are stronger than precons without them.

**April 2025 list changes (relevant to this deck):**

- **Added (examples):** Teferi's Protection, Deflecting Swat, Worldly Tutor, Crop Rotation, Necropotence, Consecrated Sphinx, Seedborn Muse, and others (list grew from 40 to **58** cards).
- **Removed:** Trouble in Pairs, Trinisphere.
- **Still not on list (strong Bracket 3 non-GC):** Mystic Remora, Farewell, Mana Drain.

Use [Moxfield / Archidekt bracket tools](https://edhrec.com/guides/edhrec-guide-to-commander-brackets) for live GC tracking; always **bracket up** if your deck plays faster than its card list suggests.

### Why this matters for Aang v1

v1 is a **synergistic midrange** deck with a defined four-bend → transform → upkeep loop. That is **not** Bracket 4 combo—but it is **more focused** than a typical Bracket 2 precon. The gap to **Bracket 3 optimized** is mostly **card quality per slot** and **table speed**, not permission to add ten Game Changers.

---

## 3. v1 Bracket 3 Compliance Audit

### Rules checklist

| Rule | v1 status | Notes |
|------|-----------|-------|
| Game Changers ≤ 3 | **Pass** (0) | Room for 0–3 upgrades in Tier 2 |
| Mass land denial | **Pass** | None |
| Early 2-card infinite combos | **Pass** | No intentional infinites |
| Extra-turn chains | **Pass** | None |
| Tutors sparse | **Pass** | 0 tutors |
| No banned cards | **Pass** | — |

### Intent checklist (WotC “Upgraded” mindset)

| Signal | v1 status | Evidence |
|--------|-----------|----------|
| Best card per slot | **Partial** | Fire Sages, Vindictive Warden, Honest Work, Watery Grasp, Badgermole are bending enablers with low standalone value |
| Faster than precon | **Partial** | 15/37 lands ETB tapped; no turn-1–3 draw engine before commander |
| Cohesive strategy | **Strong** | ~85% of nonlands support bending / Lessons / Allies |
| Premium interaction | **Weak** | 5 counters but thin permanent removal; 1 board wipe |
| Resilience to removal | **Weak** | No recursion; commander tax spiral after 3 kills |

### Score snapshot (from [v1 analysis](aang-master-of-elements-v1-analysis.md))

| Criterion | Score | Bracket 3 gap |
|-----------|-------|----------------|
| Mana base | 7/10 | More untapped duals; fewer gate lands |
| Ramp | 8.5/10 | Add Arcane Signet; keep Lesson ramp |
| Card draw | 8/10 | Early draw before Aang; Ageless Insight doubles |
| Interaction | 6.5/10 | Second wipe; artifact/enchantment removal |
| Resilience | 6/10 | Boots, Teferi's Protection tier; graveyard hate |
| Power level | 6.5/10 | EDHREC staples + optional GC |

**Bracket label today:** **2–3** (rules-clean Upgraded, experience closer to high Core on mana and answers).

---

## 4. Gap Analysis: Bracket 2–3 → Bracket 3 Optimized

### What v1 already does at Bracket 3 level

- **Transform engine:** Reliable four-bend line (firebender attack → Lessons → Katara waterbend → flash airbend) documented in v1 analysis.
- **Card advantage:** Bending draws + 12 Lessons + Gran-Gran / Uncle Iroh cost reduction.
- **Tribal ceiling:** Katara, the Fearless + Haru + Firebender Ascension attack multiplication.
- **Ramp density:** 16 sources, heavy 1–2 CMC (above typical precon).

### What separates “straddling 2–3” from “3 optimized”

| Gap | Impact | Fix direction |
|-----|--------|---------------|
| **Missing EDHREC Avatar staples** | Lower consistency and on-theme power | Aang, Swift Savior; Avatar's Wrath; Waterbender Ascension |
| **Filler creatures** | Dead draws when not assembling firebend | Cut Fire Sages, Vindictive Warden; add Swift Savior, better removal |
| **Mana speed** | Delayed Aang on turn 4 → slower first flip | Arcane Signet, Exotic Orchard, Path of Ancestry; cut Scoured Barrens, Dismal Backwater |
| **Interaction holes** | Lose to Rhystic Study, Propaganda, wide tokens | Generous Gift; Avatar's Wrath; optional Cyclonic Rift |
| **Early draw** | Turns 1–3 are ramp-only | Teferi's Ageless Insight (collection); Rhystic Study / Mystic Remora (Tier 2) |
| **Commander tax** | Third removal often ends game | Teferi's Protection, Fierce Guardianship, Swiftfoot Boots |

### Package integrity (do not break)

Any upgrade should preserve:

1. **Four bending types in one turn** — keep firebending attackers, Waterbending Lesson / Katara, earthbend Lessons, instant-speed airbend.
2. **Lesson graveyard ≥ 3** — Gran-Gran, Lion-Turtle, Hermitic Herbalist; avoid cutting Lesson density for generic goodstuff.
3. **Katara, the Fearless** — doubles Ally triggers; prefer Ally / Avatar creatures over unrelated value bears.
4. **No early two-card infinites** — avoid Food Chain, Underworld Breach loops unless you **bracket up** to 4.

---

## 5. Tiered Upgrade Path

### Tier 0 — Collection-first ($0)

Cards verified in [Collection.csv](../../Collection.csv) (June 2026) not currently in v1:

| Add | Cut | In collection? | Est. value | Reason |
|-----|-----|----------------|------------|--------|
| **Teferi's Ageless Insight** | Honest Work | Yes (Cactuar Binder) | ~$4.86 | Doubles every draw (Aang bends, Gran-Gran loot, Lesson cantrips, Arcane Denial). Not a Game Changer. |
| **Firebending Lesson** | Fire Sages | Yes (TLA Box ×2) | ~$0.22 | Lesson for Gran-Gran / Iroh; note: casting a Lesson does **not** trigger firebend—only **firebending N** on attack does. Still improves gy density. |
| **Elemental Teachings** | Spirit Water Revival | Yes (TLA Box ×1) | ~$0.38 | {4}{G} Lesson: up to 4 lands, opponent bins 2, rest ETB tapped—feeds Lessons, ramp, Ba Sing Se / landfall. Slow but on-plan. |
| **Avatar Destiny** | Shamanic Revelation | Yes (TLA Box ×3) | ~$0.27 | Aura on Aang: +1/+1 per creature in gy; dies → mill + return creature. Soft recursion; pairs with Ally trades. |

**Optional collection consideration:**

| Card | Notes |
|------|-------|
| **Waterbender's Restoration** (TLE foil) | ~$4 in collection; evaluate as protection/recursion before buying generics. |
| Extra **Earthbending Lesson** / **Cycle of Renewal** | Already deep on Lessons; only if you cut non-Lesson filler. |

**Tier 0 expected result:** Bracket **3** by rules and improved draw ceiling; still **below** optimized 3 on mana and removal. Power ~**6.8–7.0/10**.

---

### Tier 1 — Budget acquisitions (~$50)

Prioritize **on-theme EDHREC** and **role-filling staples** before generic bombs.

#### A. TLA / Avatar core (~$15–25) — not in collection

| Card | EDHREC role | Est. buy | Replace |
|------|-------------|----------|---------|
| **Aang, Swift Savior** | Flash flying Ally; ETB airbend creature **or spell**; doubles as interaction | ~$2.50 | Fated Firepower |
| **Avatar's Wrath** | {2}{W}{W} one-sided airbend wipe + opponent spell lock until your next turn | ~$3–8 | Day of Black Sun **or** Watery Grasp |
| **Waterbender Ascension** | Combat damage → quest counters → draw; waterbend {4} unblockable | ~$1 | Badgermole |

**Aang, Swift Savior** text (summary): Flash, flying. When Aang enters, airbend up to one other target creature or spell. Waterbend {8}: Transform (back face is a separate finisher—not required for commander Aang plan).

**Avatar's Wrath** text (summary): Choose up to one target creature, then airbend all other creatures. Until your next turn, opponents can only cast from hand. Exile Avatar's Wrath.

#### B. Mana / consistency (~$15)

| Card | Est. buy | Replace |
|------|----------|---------|
| **Arcane Signet** | ~$2 | Waterbending Scroll |
| **Exotic Orchard** | ~$0.50 | Scoured Barrens |
| **Path of Ancestry** | ~$0.50 | Dismal Backwater |

Keeps Sol Ring, Barrels, Birds, check lands, shocks (Sacred Foundry, Blood Crypt, Overgrown Tomb already in v1).

#### C. Removal / protection (~$10–15)

| Card | Est. buy | Replace |
|------|----------|---------|
| **Swords to Plowshares** | ~$3 | Vindictive Warden |
| **Generous Gift** or **Beast Within** | ~$1–3 | Honest Work (if Ageless Insight added in Tier 0) |
| **Swiftfoot Boots** | ~$3 | Bender's Waterskin |

#### Tier 1 — consolidated swap table

| Add | Cut | GC? | In collection? |
|-----|-----|-----|----------------|
| Teferi's Ageless Insight | Honest Work | No | Yes |
| Firebending Lesson | Fire Sages | No | Yes |
| Aang, Swift Savior | Fated Firepower | No | **Buy** |
| Avatar's Wrath | Day of Black Sun | No | **Buy** |
| Waterbender Ascension | Badgermole | No | **Buy** |
| Arcane Signet | Waterbending Scroll | No | **Buy** |
| Exotic Orchard | Scoured Barrens | No | **Buy** |
| Path of Ancestry | Dismal Backwater | No | **Buy** |
| Swords to Plowshares | Vindictive Warden | No | **Buy** |
| Generous Gift | Spirit Water Revival *or* keep if Wrath replaces Day only | No | **Buy** |
| Swiftfoot Boots | Bender's Waterskin | No | **Buy** |

**Tier 1 expected result:** **Solid Bracket 3**, 0 Game Changers. Power ~**7.0–7.3/10**. Wins more vs go-wide and enchantments; faster four-bend turns.

---

### Tier 2 — Bracket 3 optimized (~$100+ cumulative)

#### Non–Game Changer power (recommended before spending GC slots)

| Card | Est. | Role | Replace |
|------|------|------|---------|
| **Chromatic Lantern** | ~$8 | Fixes all lands for WUBRG | Wayfarer's Bauble or second tapped dual |
| **Mystic Remora** | ~$12 | Turn-1–3 draw (not on GC list as of Apr 2025) | Bitter Work |
| **Blasphemous Act** | ~$3 | Second mass removal vs tokens | Shamanic Revelation |
| **Breeding Pool** / **Hallowed Fountain** / **Steam Vents** (remaining shocks) | ~$8–15 each | Cut ETB-tapped count | Remaining gate lands or TLA sac-duals |
| **Cascading Cataracts** | ~$3 | Converts mana to five colors; pairs with Aang back face | Omashu City or Serpent's Pass |
| **Return to Nature** or **Wear // Tear** | ~$1 | Enchantment/artifact answer | — (add slot; cut lowest synergy sorcery) |
| **Soul-Guide Lantern** or **Relic of Progenitus** | ~$1–5 | Graveyard hate | — |

**Land target:** ≤12 of 37 lands ETB tapped (down from 15).

#### Game Changer budget (max 3)

Spend slots on the deck’s three real weaknesses: **pre-Aang draw**, **mass removal**, **commander protection**.

**Recommended package (3 GC):**

| Slot | Card | Why |
|------|------|-----|
| GC 1 | **Rhystic Study** | Fixes turns 1–3 draw gap; on GC list |
| GC 2 | **Cyclonic Rift** | Instant wipe vs tokens; protects four-bend turn after overcommit |
| GC 3 | **Teferi's Protection** | Insulates commander and board from wraths / tax death spiral |

**Alternate packages:**

| Profile | GC 1 | GC 2 | GC 3 |
|---------|------|------|------|
| **Draw-heavy** | Rhystic Study | Smothering Tithe | Teferi's Protection |
| **Control** | Fierce Guardianship | Cyclonic Rift | Rhystic Study |
| **Tutor (sparse)** | Worldly Tutor | Rhystic Study | Teferi's Protection |

**Worldly Tutor** (added to GC list Apr 2025) finds Katara, Haru, or Gran-Gran but costs a full GC slot—only take if consistency matters more than protection.

**0 Game Changer build:** Tier 0 + Tier 1 + Mystic Remora + Blasphemous Act is a honest **Bracket 3** list for tables that avoid GCs entirely.

**Tier 2 expected result:** **Bracket 3 optimized** (top of Upgraded). Power ~**7.3–7.5/10**. Still not Bracket 4 without tutors, fast mana rocks, and combo finishes.

---

## 6. Game Changer Budget Guide

### How many to run?

| Count | When |
|-------|------|
| **0** | LGS / friends meta avoids GC; Tier 1 + Mystic Remora is enough |
| **1** | Add Rhystic Study **or** Cyclonic Rift only |
| **2** | Study + Rift (most tables’ sweet spot) |
| **3** | Add Teferi's Protection or Smothering Tithe for maximum consistency |

### Cards to avoid at Bracket 3 *intent* (even if legal)

| Card | Why bracket up |
|------|----------------|
| Demonic Tutor, Vampiric Tutor, Imperial Seal | Dense tutoring → Optimized (4) play patterns |
| Underworld Breach + LED-style loops | Early combo → Bracket 4+ |
| Armageddon, Winter Orb, Blood Moon | MLD banned in 1–3 |
| Drannith Magistrate + Avatar's Wrath | Hard lock; feels Bracket 4 at many tables |

### Tracking

After swaps, verify **≤3** Game Changers on [Scryfall](https://scryfall.com) or your deckbuilder’s bracket tag. Re-check after each [WotC GC update](https://magic.wizards.com/en/news/announcements/commander-brackets-beta-update-april-22-2025).

---

## 7. Post-Upgrade Expectations

### Matchups (projected)

| Opponent | v1 today | After Tier 1 | After Tier 2 |
|----------|----------|--------------|--------------|
| Midrange / tribal | Strong | Stronger | Strong |
| Go-wide tokens | Weak (1 wipe) | Better (Avatar's Wrath) | Strong (Wrath + Rift) |
| Fast combo | Weak pre-T4 | Still weak | Better (counter + draw) |
| Control / repeated removal | Weak (tax) | Moderate (boots, Swords) | Strong (Teferi's Protection) |
| Enchantment/stax | Weak | Better (Generous Gift) | Strong |

### Speed

| Milestone | v1 | Tier 1 | Tier 2 |
|-----------|-----|--------|--------|
| Aang cast | Turn 4 (ideal T3) | Turn 3–4 | Turn 3–4 |
| First transform | Turn 7–9 | Turn 6–8 | Turn 6–8 |
| Win via upkeep loop | Turn 12–14 | Turn 10–12 | Turn 9–11 |

### Honest bracket statement (pregame)

- **Tier 0:** “Bracket 3, no Game Changers, upgraded Avatar midrange.”
- **Tier 1:** “Bracket 3, no Game Changers, tuned with EDHREC Avatar pieces.”
- **Tier 2 (3 GC):** “Bracket 3, three Game Changers: Rhystic, Rift, Teferi's Protection” (adjust if you pick alternates).

---

## 8. Appendix

### A. Missing EDHREC Avatar cards (buy priority)

From v1 analysis; **none found in Collection.csv**:

| Card | EDHREC % (approx.) | Tier |
|------|-------------------|------|
| Aang, Swift Savior | ~78% | 1 |
| Avatar's Wrath | ~74% | 1 |
| Waterbender Ascension | ~70% | 1 |
| Sokka, Tenacious Tactician | ~67% | Optional |
| Appa, Steadfast Guardian | ~66% | Optional |
| Toph, the First Metalbender | ~66% | Optional |

### B. Tier 0 + 1 + 2 master swap list (implementation order)

Apply in order; skip rows if a prior tier already made the cut.

1. Teferi's Ageless Insight → Honest Work  
2. Firebending Lesson → Fire Sages  
3. Aang, Swift Savior → Fated Firepower  
4. Avatar's Wrath → Day of Black Sun  
5. Waterbender Ascension → Badgermole  
6. Arcane Signet → Waterbending Scroll  
7. Exotic Orchard → Scoured Barrens  
8. Path of Ancestry → Dismal Backwater  
9. Swords to Plowshares → Vindictive Warden  
10. Generous Gift → Spirit Water Revival  
11. Swiftfoot Boots → Bender's Waterskin  
12. Elemental Teachings → (optional) Shamanic Revelation  
13. Avatar Destiny → (optional) second cut from step 10  
14. Mystic Remora → Bitter Work *(Tier 2 non-GC)*  
15. Rhystic Study → Arcane Denial *(Tier 2 GC)*  
16. Cyclonic Rift → Crashing Wave *(Tier 2 GC)*  
17. Teferi's Protection → An Offer You Can't Refuse *(Tier 2 GC)*  

### C. Game Changers list pointer

Full list lives on Wizards’ bracket articles (initial 40 + **18 additions** April 2025 ≈ **58** cards). Examples: Rhystic Study, Cyclonic Rift, Smothering Tithe, Fierce Guardianship, Teferi's Protection, Worldly Tutor, Deflecting Swat, Jeska's Will, Ancient Tomb, Mana Vault, Mox Diamond, Thassa's Oracle, etc.

Do not treat this appendix as authoritative for tournament registration—use the latest WotC announcement.

### D. Cross-links

- [aang-master-of-elements-v1.md](aang-master-of-elements-v1.md) — current decklist  
- [aang-master-of-elements-v1-analysis.md](aang-master-of-elements-v1-analysis.md) — full criteria scores and Phase 0 familiarization  
- [deck-analysis.md](../../deck-analysis/deck-analysis.md) — general analysis methodology  

---

*Document generated from v1 deck analysis, WotC Commander Brackets beta (Feb–Apr 2025), EDHREC bracket guide, and Collection.csv inventory check.*
