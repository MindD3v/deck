# Choco, Seeker of Paradise (Budget V2) — Upgrade Plan

**Source list:** [chocobo-budget-v2.md](chocobo-budget-v2.md)
**Analyses:** [chocobo-budget-v2-analysis.md](chocobo-budget-v2-analysis.md) · [chocobo-budget-v2-bant-tribal-analysis.md](chocobo-budget-v2-bant-tribal-analysis.md)
**References:** [EDHREC — Choco, Seeker of Paradise](https://edhrec.com/commanders/choco-seeker-of-paradise) · [EDHREC — Choco combos](https://edhrec.com/combos/choco-seeker-of-paradise) · [EDHREC — Bant combos](https://edhrec.com/combos/gwu) · [Springheart Nantuko + Lotus Cobra](https://edhrec.com/combos/mono-green/3470-5702--143)

---

## Goals & targets

| Setting | Decision |
|---------|----------|
| **Budget posture** | **Mixed / phased** — keep a budget core, allow a few **$5–20** staples, tier all buys by price |
| **Power level** | **Bracket 3** (upgraded casual) — combat-first, table-friendly |
| **Combo** | **One** clean, on-theme infinite as a **backup** wincon (not the primary plan) |
| **Land count** | Stay at **36** — every swap is **1-for-1** |
| **Deck size** | Stay at **99 + commander** — every add has a paired cut |

**What this plan does, in order of impact:**

1. Add **one infinite combo** that uses cards the deck already runs as payoffs (Springheart Nantuko + Lotus Cobra).
2. Replace **weak-synergy / low-impact** cards with **higher-synergy** engines and threats (EDHREC-backed, including new-set cards).
3. Patch the **two analysis red flags**: light interaction and thin board-wipe protection.
4. **Upgrade the manabase** for more untapped turns and tribal/landfall utility.

---

## 1. EDHREC synergy comparison

EDHREC synergy % = (decks playing the card for Choco) − (decks playing it across Bant). High synergy = "this card defines the deck," not just "good stapler." Inclusion numbers below are from the Choco commander page (~17.5K decks).

### High-synergy cards you already run (keep — these are the core)

| Card | Inclusion | Role |
|------|-----------|------|
| Sazh's Chocobo | 89% | Landfall counters |
| Kastral, the Windcrested | 85% | Bird payoff / recursion |
| Chocobo Racetrack | 85% | Landfall Bird tokens |
| Bartz and Boko | 84% | Bird damage / recursion |
| Sidequest // Black Chocobo | 84% | Tokens + landfall pump |
| Traveling Chocobo | 83% | **Doubles** landfall/Bird triggers |
| Ambrosia Whiteheart | 74% | Landfall pump + bounce |
| Emeria Angel | 73% | **Flying** Bird tokens on landfall |
| Murmuration | 71% | Bird anthem + tokens |
| Summon: Fat Chocobo | 66% | Bird token + trample |
| Soulcatchers' Aerie | 50% | Conditional anthem (see cuts) |
| Felidar Retreat | 45% | Landfall tokens / counters |

### High-synergy & top cards you are NOT running (add candidates)

| Card | Inclusion | Why it's here | ~Price |
|------|-----------|---------------|--------|
| **Kindred Discovery** | 33% | Name **Bird**: draw on every Bird ETB **and** attack — biggest tribal engine in colors | $4 |
| **The Goose Mother** | 41% | Flying body, ETB draw scaling with mana, makes Food | $1 |
| **Roaming Throne** | 28% | Name **Bird**: **doubles** Choco/Kastral/Sazh/Emeria triggers + anthem | $10–13 |
| **Salvation Swan** | 28% | Flying; blink/protect your Birds from removal & wipes | $1 |
| **Tireless Provisioner** | 25% | Land ramp (Treasure/Map) **and** alt combo engine | $4–6 |
| **Curiosity Crafter** | 25% | Bird; draw whenever a token ETBs/attacks | $1 |
| **Bident of Thassa** | 25% | Combat draw engine for evasive Birds | $2 |
| **Derevi, Empyrial Tactician** | 45% | Bant value: untap a land each combat, evasion enabler | $3 |
| **Scute Swarm** | 13% | Landfall token engine + combo redundancy | $3 |
| **Lotus Cobra** | 9% | Landfall mana ramp **+ combo piece** | $6–9 |
| **Springheart Nantuko** | new | Token-copy landfall engine **+ combo piece** | $2–3 |
| **Swan Song** | 33% | Premium 1-mana counter | $2 |
| **Avenger of Zendikar** | new | Landfall finisher (and wins with the combo) | $4 |
| **Field of the Dead** | 7% (GC) | Landfall land payoff (and wins with the combo) | $18–22 |

---

## 2. The infinite combo — Springheart Nantuko + Lotus Cobra

A clean, **on-theme** (landfall + tokens + Birds) 2-card engine that this list can already **close and win with using cards it owns**. It is a **backup** plan: you still win most games with combat. Net new cards needed: **Springheart Nantuko (~$3)** and **Lotus Cobra (~$7)**.

### The pieces

- **Lotus Cobra** — *Landfall — Whenever a land you control enters, add one mana of any color.*
- **Springheart Nantuko** — *Bestow {1}{G}. Landfall — Whenever a land you control enters, you may pay {1}{G} if this is attached to a creature you control. If you do, create a token that's a copy of that creature.*
- **An animated land** to bestow onto — the deck already runs **Restless Anchorage** (`{1}{W}{U}: becomes a 2/3 Bird`). (Backup engine: any **bounceland** — Azorius Chancery is already in the list; adding Simic Growth Chamber / Selesnya Sanctuary adds redundancy.)

### Why it's infinite (mana-neutral)

Bestow Springheart onto the animated Restless Anchorage. Each land/token that enters triggers **both** Lotus Cobra (**+1 mana**) and Springheart. Pay `{1}{G}` to make a **token copy of the land**, which **enters** (→ landfall again) **and taps for ~1 mana**. Mana in (Cobra +1, token tap +1 = 2) ≥ mana out (`{1}{G}` = 2). Because it nets to **zero or positive**, the loop never runs dry → **infinite landfall triggers**.

```mermaid
flowchart LR
  Start["Springheart on animated land + Lotus Cobra"] --> Drop["A land / land-token enters"]
  Drop --> Cobra["Lotus Cobra: add 1 mana"]
  Drop --> Spring["Springheart: pay 1G -> copy the land"]
  Spring --> Token["Land token enters (taps for ~1)"]
  Token --> Drop
  Drop --> Pay["Pay-offs fire every loop"]
```

### Win outlets (all already in the deck)

| Payoff in deck | Infinite landfall produces | Result |
|----------------|----------------------------|--------|
| **Felidar Retreat** (counter mode) | Infinite +1/+1 counters + vigilance on your board | **Swing for lethal that turn** with any non-summoning-sick flyer |
| **Emeria Angel** / **Chocobo Racetrack** | Infinite flying / 2/2 Bird tokens | Overwhelming board → lethal (next combat) |
| **Tatyova, Benthic Druid** | Draw + life per land | **Draw your deck** (stop before decking) |
| **Black Chocobo** / **Choco** | Infinite +1/+0 to Birds / commander | Extra reach |

> **Cleanest same-turn kill:** combo in main phase 1 with **Felidar Retreat** on the battlefield → put infinite counters on a flyer that's already untapped (Choco, an existing Bird) → attack for lethal.

### Redundancy added by this plan

- **Tireless Provisioner** + a **bounceland** (Azorius Chancery / Simic Growth Chamber) + Springheart = same infinite via Treasures.
- **Scute Swarm** turns infinite landfall into infinite bodies on its own.

### Interaction / disclosure notes

- Watch **summoning sickness**: animate Restless Anchorage and bestow a turn before, or hold up the mana to do it precombat with already-untapped attackers.
- The loop is **mana-positive once 2+ Cobras/tokens exist** — you can pump extra mana into Lasting Fayth, Gavony Township, or X-spells if a payoff is removed.
- Hold **Heroic Intervention / Swan Song / Flawless Maneuver** when going off into open mana.
- Bracket 3 etiquette: it's **one** combo, telegraphed by landfall payoffs; disclose alongside other spicy cards (Cyclonic Rift, Seedborn Muse, Perch Protection).

---

## 3. Cards to cut (ranked weak-synergy / low-impact pool)

Cut from the top as you add. These are the lowest-synergy or lowest-impact slots; you do **not** need to cut all of them — pick to match what you're adding.

| # | Cut | Why |
|---|-----|-----|
| 1 | **Ride the Shoopuf** | Non-flying payoff; single-target counter; flagged in both analyses |
| 2 | **Healer's Hawk** | Vanilla 1/1 flyer; no engine value |
| 3 | **Summon: Choco/Mog** | Weak +1/+0 saga; little board impact |
| 4 | **Kangee, Sky Warden** | Combat-only pump; fragile, swingy |
| 5 | **Chocobo Kick** | Narrow, conditional removal |
| 6 | **Dazzling Denial** | Soft counter; upgrade to Swan Song |
| 7 | **Esior, Wardwing Familiar** | No partner; marginal tax body |
| 8 | **Soulcatchers' Aerie** | Anthem only after Birds **die**; slow |
| 9 | **Judge's Familiar** | Low-impact soft counter |
| 10 | **Perch Protection** | Gift-an-extra-turn; social cost, swingy |
| 11 | **Winged Portent** | Situational burst draw; weaker than repeatable engines |
| 12 | **Patchwork Banner** | Fine, but cuttable for a stronger anthem/engine |

**Do not cut:** the landfall payoffs (Emeria Angel, Felidar Retreat, Tatyova, Choco, Racetrack), Traveling Chocobo (trigger doubler), or land-ramp enablers — they are both the engine **and** the combo win outlets.

---

## 4. Cards to add (by role, with target cut)

Each add is a **1-for-1**. Suggested replacements pair a weak card with its upgrade; adjust to taste.

### A. Win-rate & consistency engines

| Add | ~Price | Replace (suggested) | Why |
|-----|--------|---------------------|-----|
| **Kindred Discovery** (name Bird) | $4 | Soulcatchers' Aerie | Best tribal draw engine — refuels every Bird ETB/attack |
| **Roaming Throne** (name Bird) | $10–13 | Patchwork Banner | Doubles Choco/Kastral/Sazh/Emeria triggers + anthem body |
| **The Goose Mother** | $1 | Healer's Hawk | Flying body + scalable ETB draw + Food |
| **Curiosity Crafter** | $1 | Judge's Familiar | Bird; draws off your token flood |
| **Tireless Provisioner** | $4–6 | Summon: Choco/Mog | Land ramp + combo redundancy |
| **Bident of Thassa** | $2 | Winged Portent | Repeatable combat draw for evasive Birds |

### B. Interaction & protection (fix the analysis red flags)

| Add | ~Price | Replace (suggested) | Why |
|-----|--------|---------------------|-----|
| **Swan Song** | $2 | Dazzling Denial | Strictly better 1-mana counter |
| **Salvation Swan** | $1 | Esior, Wardwing Familiar | Flying; blink-protects Birds from removal/wraths |
| **Generous Gift** | $4 | Chocobo Kick | Answers **any** permanent at instant speed |
| **Flawless Maneuver** *or* **Akroma's Will** | $2 / $1 | Perch Protection | Anti-wrath / alpha-strike finisher |
| **Farewell** *(optional game changer)* | $8 | Kangee, Sky Warden | Modular wipe; disclose at Bracket 3 |

### C. Landfall finishers (deepen the subtheme + combo payoffs)

| Add | ~Price | Replace (suggested) | Why |
|-----|--------|---------------------|-----|
| **Avenger of Zendikar** | $4 | Ride the Shoopuf | Token finisher; **wins with the combo** (infinite Plants) |
| **Scute Swarm** | $3 | Winged Portent *(if not used above)* | Landfall bodies + combo redundancy |
| **Rampaging Baloths** *(optional)* | $2 | flex slot | Beast tokens each landfall |

### D. Combo pieces

| Add | ~Price | Replace (suggested) | Why |
|-----|--------|---------------------|-----|
| **Lotus Cobra** | $6–9 | (ramp slot / a basic if going to 35 nonland) | Landfall mana + combo |
| **Springheart Nantuko** | $2–3 | (token slot) | Token-copy engine + combo |
| **Derevi, Empyrial Tactician** *(optional)* | $3 | flex creature slot | Bant value, evasion, land untap |

---

## 5. Land upgrades

The manabase is functional but **tapped-land heavy**. Goal: more untapped turns 1–4, plus lands that **do something** for the Bird/landfall plan. Keep **36 lands** — swap 1-for-1.

### Add — untapped fixing

| Land | ~Price | Replace | Why |
|------|--------|---------|-----|
| **Breeding Pool** (G/U shock) | $10–14 | Thornwood Falls | Untapped dual; Forest/Island types help checks |
| **Hallowed Fountain** (W/U shock) | $8–12 | Skycloud Expanse | Untapped dual; Plains/Island types |
| **Misty Rainforest** / **Windswept Heath** / **Flooded Strand** (fetch) | $15–40 | Crossroads Village | Fixes **and** triggers **landfall** the turn you crack it |

### Add — synergy / utility lands

| Land | ~Price | Replace | Why |
|------|--------|---------|-----|
| **Chocobo Camp** | $2 | Adarkar Wastes | FF land, 44% in Choco decks; on-theme fixing |
| **Three Tree City** | $6 | Restless Anchorage *(only if not used in combo)* | Tribal fixing + token pump |
| **Seaside Haven** | $1 | (utility flex) | Sac a Bird → draw; grindy mana sink |
| **Rogue's Passage** | $1 | (utility flex) | Force lethal Bird/commander damage through |
| **Boseiju, Who Endures** | $12 | (utility flex) | Channel removal for problem permanents/lands |
| **Field of the Dead** *(splurge)* | $18–22 | a tapped dual | Landfall payoff; **wins with the combo** (infinite Zombies) |
| **Simic Growth Chamber** / **Selesnya Sanctuary** *(combo redundancy)* | $1 | a tapped dual | Bounceland backup engine for the infinite |

### Cut first (tapped / lowest value)

1. **Crossroads Village** — conditional, needs basics; weakest fixer
2. **Thornwood Falls** / **Skycloud Expanse** — always tapped two-color
3. **Adarkar Wastes** — pain land covered better by shocks/Chocobo Camp
4. **Azorius Chancery** — *keep* if leaning on bounceland combo; otherwise a cut candidate

> Keep landfall enablers (Evolving Wilds, Terramorphic Expanse, Myriad Landscape) — they feed the engine **and** the combo.

---

## 6. Phased buy order (1-for-1 swaps)

### Phase 1 — Cheap, biggest jump + the combo (~$25–35)

- [ ] **Springheart Nantuko** → token/flex slot
- [ ] **Lotus Cobra** → ramp slot
- [ ] **Kindred Discovery** → Soulcatchers' Aerie
- [ ] **The Goose Mother** → Healer's Hawk
- [ ] **Swan Song** → Dazzling Denial
- [ ] **Salvation Swan** → Esior, Wardwing Familiar
- [ ] **Tireless Provisioner** → Summon: Choco/Mog
- [ ] **Avenger of Zendikar** → Ride the Shoopuf
- [ ] **Chocobo Camp** → Adarkar Wastes

**Result:** combo online, tribal draw engine added, +2 interaction, one untapped synergy land.

### Phase 2 — Mid: engines + fixing (~$30–45)

- [ ] **Roaming Throne** → Patchwork Banner
- [ ] **Curiosity Crafter** → Judge's Familiar
- [ ] **Bident of Thassa** → Winged Portent
- [ ] **Generous Gift** → Chocobo Kick
- [ ] **Scute Swarm** → Kangee, Sky Warden
- [ ] **Breeding Pool** → Thornwood Falls
- [ ] **Hallowed Fountain** → Skycloud Expanse
- [ ] **Three Tree City** / **Seaside Haven** / **Rogue's Passage** → tapped duals / utility flex

**Result:** trigger-doubling, combat draw, better removal, much better untapped fixing.

### Phase 3 — Splurge: premium lands + finishers (~$40–70)

- [ ] **1 fetchland** (Misty Rainforest / Windswept Heath / Flooded Strand) → Crossroads Village
- [ ] **Field of the Dead** → a tapped dual
- [ ] **Boseiju, Who Endures** → utility flex
- [ ] **Flawless Maneuver** / **Akroma's Will** → Perch Protection
- [ ] **Farewell** *(optional)* → Kangee, Sky Warden *(if not already cut)*
- [ ] **Derevi, Empyrial Tactician** *(optional)* → flex creature

**Result:** top-tier fixing, a second land-based combo finisher, anti-wrath insurance.

---

## Summary

| Area | Before | After this plan |
|------|--------|-----------------|
| Backup wincon | None (combat only) | **One on-theme infinite** (Springheart + Lotus Cobra) using existing payoffs |
| Card-advantage engines | Good burst, few engines | **Kindred Discovery, Roaming Throne, Bident, Curiosity Crafter** |
| Interaction | 6 pieces (red flag) | **+Swan Song, Generous Gift, Salvation Swan, (Farewell)** |
| Wipe protection | Heroic Intervention only | **+Salvation Swan, Flawless Maneuver / Akroma's Will** |
| Manabase | Tapped-heavy | **Shocks + fetch + on-theme utility**, more untapped turns |
| Power level | ~6.5–7.5 / Bracket 2–3 | **Solid Bracket 3** |

*Keep the deck at 99 + commander and 36 lands. When you acquire a card, apply its paired 1-for-1 swap and update [chocobo-budget-v2.md](chocobo-budget-v2.md).*
