# Aang, Master of Elements v1 — Deck Analysis

---

## Phase 0: Card Set Familiarization

### Step 1: Card Inventory

**Commander:** Avatar Aang // Aang, Master of Elements (TLA, Mythic Rare)

- **Front face** — Avatar Aang: {R}{G}{W}{U}, 4/4, Flying, firebending 2. Whenever you waterbend, earthbend, firebend, or airbend, draw a card. Then if you've done all four this turn, transform Avatar Aang.
- **Back face** — Aang, Master of Elements: 6/6, Flying. Spells you cast cost {W}{U}{B}{R}{G} less (reduces generic costs). At the beginning of each upkeep, you may transform — if you do, gain 4 life, draw 4 cards, put 4 +1/+1 counters on Aang, deal 4 damage to each opponent.

**Deck composition:** 100 cards — 1 commander, 24 creatures, 12 instants, 11 sorceries, 8 enchantments, 7 artifacts, 37 lands.

### Step 2: Card Behavior Understanding

**Bending mechanic rules (critical):**
- **Firebend draw** triggers only when a **firebending N** keyword ability resolves during combat (attacking creature). Direct damage spells do NOT trigger it. Aang's own firebending 2 triggers his draw when he attacks.
- **Waterbend** triggers whenever you pay a waterbend cost (tap artifacts/creatures to help, each paying {1}).
- **Earthbend** triggers immediately after the earthbend action is complete (target land becomes 0/0, gets counters).
- **Airbend** triggers after the airbend process is complete (exile target, may recast for {2}).
- **Transform condition:** All four bending types must be done in the same turn — each triggers independently, so four draws happen before transformation.

**Key card behaviors:**
- **Gran-Gran (1 CMC):** Loot once per turn; critically, makes ALL noncreature spells cost {1} less with 3+ Lessons in graveyard. Once online with a few Lessons used, this passively discounts every spell each turn.
- **Katara, the Fearless:** Makes every triggered ability of Allies fire twice. This doubles Haru's earthbend, North Pole Patrol's waterbend tap, Aang at the Crossroads ETB — explosive with any ETB-heavy board state.
- **Haru, Hidden Talent (2 CMC):** Every Ally that enters triggers earthbend 1 — once Katara, the Fearless is in play, each Ally ETB earthbends twice. Landing three Allies with both in play = 6 earthbend triggers and potentially 6 card draws from Aang.
- **Firebender Ascension:** Creates a 2/2 firebending 1 Soldier immediately. At 4 quest counters, each attacking trigger fires twice — combined with Katara, the Fearless, attack triggers quadruple (2× from Ascension × 2× from Katara). Firebend draws multiply accordingly.
- **The Lion-Turtle / Hermitic Herbalist:** Both unlock any-color mana once Lessons accumulate in the graveyard — typically by turn 4-5 after a few Lessons are cast. Critical for hitting all five colors consistently.
- **Barrels of Blasting Jelly (1 CMC):** Taps for any color once per turn — functionally a better mana rock than Fellwar Stone for this deck. Also has the emergency option to deal 5 damage.
- **Fire Nation Palace:** Grants firebending 4 to any creature for {2}{R}. Used to turn any large creature into a firebender, enabling the firebend draw without needing specific firebend creatures — excellent flexibility.
- **Day of Black Sun ({X}{B}{B}):** Board wipe that destroys all creatures with mana value ≤ X. At X=3, removes all small creatures cleanly. The waterbend cost that can be paid alongside it also triggers Aang's draw.
- **Yue, the Moon Spirit:** Waterbend {5} to cast target noncreature spell from hand for free. Once Katara, Water Tribe's Hope has tapped your team to waterbend, Yue can immediately use that "banked" waterbend to cast a free spell.

### Step 3: Card Relationship Mapping

**Core transform line (most reliable):**
Turn N (Aang in play, firebenders available, Lessons in hand):
1. Attack with Uncle Iroh or another firebender → **firebend** draw
2. Main phase: cast Earthbending Lesson → **earthbend** draw
3. Main phase: tap Katara, Water Tribe's Hope with the team → **waterbend** draw
4. End of opponent's turn: flash in Airbending Lesson → **airbend** draw
→ Four draws, four triggers, Aang transforms at end of step 4

**Cost-reduction engine combo:**
Gran-Gran (3+ Lessons in gy) + Uncle Iroh → Lessons cost {1}{1} less = most Lessons are effectively free. With Aang's back face, Lessons that cost {2}{G} (like Shared Roots) resolve for {0}. The cost reduction stacks multiplicatively in terms of spell count per turn, not per card, enabling chaining multiple Lessons in one turn.

**Katara, the Fearless + Haru + Ally storm:**
Each Ally that enters → Haru earthbends once (twice with Katara). North Pole Patrol entering → waterbends twice. Earth King's Lieutenant entering → earthbends and buffs twice. Five Allies entering in a turn with both Katara and Haru in play = up to 10 earthbend triggers = 10 card draws from Aang. This "Ally storm" line is the deck's highest-ceiling turn.

**Package overview:**
| Package | Key Cards | Purpose |
|---------|-----------|---------|
| Transform engine | Aang, four Ascensions, Lessons | Generate all 4 bends in one turn |
| Cost-reduction | Gran-Gran, Uncle Iroh, Momo, Aang back | Make spells near-free after flip |
| Ally tribal | Katara Fearless, Haru, Earth King's Lt., North Pole Patrol | Double triggers, mass draw |
| Firebend coverage | Iroh, Zuko Prince, Fire Lord Zuko, Vindictive, Fire Sages, Sun Warriors, Fire Nation Palace | At least one firebender every combat |
| Mana | Sol Ring, Barrels, Birds, Herbalist, Lion-Turtle, Great Divide, check lands, TLA duals | WUBRG access all stages |
| Protection | Lightning Greaves, Heroic Intervention, Enter the Avatar State, Octopus Form | Keep Aang alive |

### Step 4: Archetype Recognition

**Primary:** Tribal-Midrange (Avatar Ally tribal with a transform combo-value payoff)
**Secondary elements:**
- Light spellslinger (Lessons as engines)
- Cost-reduction storm (mid-to-late game)
- Upkeep damage win condition (Aang back face loop)

The deck is NOT a pure combo deck (no infinite loops) and NOT aggro (curve peaks at 5-6). It plays as a **midrange value deck** that assembles a specific engine (all four bends) to unlock exponential card advantage and a winning upkeep loop.

### Step 5: Strategic Context

**Critical turns:**
- **Turns 1-3:** Deploy mana (Sol Ring, Birds, Barrels, checkland untapped, ramp spells). Priority: hit 4-5 lands by turn 4.
- **Turn 4:** Cast Avatar Aang. Begin deploying Allies. Start accumulating Lessons in graveyard.
- **Turns 5-6:** With Aang in play, aim for the first full four-bend turn. Katara, the Fearless changes the math significantly if already in play.
- **Turn 7+:** Aang's back face should be accessible. Loop between faces each upkeep for escalating damage. Gran-Gran online with 3+ Lessons means chains of spells each turn.

**Resilience mechanisms:**
- Lightning Greaves protects Aang from targeted removal (shroud) while giving haste
- Heroic Intervention saves the board from wraths
- Enter the Avatar State saves Aang from targeted spells at instant speed
- Octopus Form is a {1} Lesson protection piece — very efficient
- TLA dual lands sacrifice to draw when needed, converting mana into cards
- If Aang is removed repeatedly, the Ally army can win through combat alone with Firebender Ascension + Katara doubling triggers

---

## Analysis Criteria

### 1. Mana Base Analysis

**Land count:** 37 ✓ (within 36-38 optimal range)

**Color distribution of the deck's mana pips:**
- White ({W}): Commander cost, Enter the Avatar State, Airbending Lesson, Airbender Ascension, Earthbender Ascension, Heroic Intervention, Appa, Aang the Last Airbender, Shamanic Revelation (via green but also white), Honest Work — moderate demand
- Blue ({U}): Counterspell, Arcane Denial, An Offer You Can't Refuse, It'll Quench Ya!, Octopus Form, Arcane Denial, Commander cost — high demand (blue has most interaction)
- Black ({B}): Day of Black Sun, Vindictive Warden, Fire Lord Zuko — low demand
- Red ({R}): Commander cost, Firebender Ascension, The Legend of Roku, Fated Firepower, Crashing Wave... wait Crashing Wave is {1}{U} — low-to-moderate demand
- Green ({G}): Most ramp spells, Great Divide Guide, Birds, Farseek, Nature's Lore, Rampant Growth, Cycle of Renewal — highest demand

**Land color production:**
| Color | Producing Lands | Count |
|-------|----------------|-------|
| Green | Rootbound Crag, Sunpetal Grove, Dreamroot Cascade, Overgrown Tomb, Meditation Pools, Kyoshi Village, Omashu City, Ba Sing Se, Forest ×4, Jasmine Dragon Tea Shop, Command Tower | 13+ |
| Blue | Spirebluff Canal, Dreamroot Cascade, Dismal Backwater, Airship Engine Room, North Pole Gates, Serpent's Pass, Meditation Pools, Island ×4, Command Tower | 12+ |
| White | Sunpetal Grove, Scoured Barrens, Sacred Foundry, Misty Palms Oasis, North Pole Gates, Kyoshi Village, Sun-Blessed Peak, Plains ×2, Command Tower | 10+ |
| Red | Rootbound Crag, Spirebluff Canal, Sacred Foundry, Blood Crypt, Airship Engine Room, Omashu City, Boiling Rock Prison, Sun-Blessed Peak, Mountain ×2, Fire Nation Palace, Command Tower | 12+ |
| Black | Scoured Barrens, Dismal Backwater, Overgrown Tomb, Blood Crypt, Misty Palms Oasis, Serpent's Pass, Boiling Rock Prison, Swamp ×2, Command Tower | 11+ |

Color distribution is solid. All five colors have 10+ sources.

**Mana fixing quality:**
- **Tier 1 (untapped):** Spirebluff Canal, Rootbound Crag, Sunpetal Grove, Dreamroot Cascade (conditional), Sacred Foundry, Blood Crypt, Overgrown Tomb (shock; pay 2 life to enter untapped)
- **Tier 2 (tapped but value):** 10 TLA duals covering all 10 color pairs (sacrifice = draw card)
- **Tier 3 (tapped baseline):** Gate lands with 1 life gain, Fabled Passage (untap condition)
- **Emergency fixing:** Energybending (all lands become all basic types), Barrels of Blasting Jelly (any color once/turn), Bender's Waterskin (any color, untaps on opponents' turns)
- **Late-game fixing:** The Lion-Turtle and Hermitic Herbalist unlock any-color tap once Lessons accumulate

**Assessment:** Color fixing has improved with the addition of three shock lands (Sacred Foundry, Blood Crypt, Overgrown Tomb), which replaced the three gate lands that always entered tapped. The TLA duals covering all 10 color pairs remain a genuine strength. The enters-tapped count has dropped from 18 to 15 of 37 lands, which meaningfully reduces early-game clunks. Check lands partially offset remaining tapped lands but require the correct basic land types in play.

**Utility lands:**
- Ba Sing Se: Triggers earthbend draw from Aang every time you tap it for mana — significant recursive value
- Fire Nation Palace: Grants firebending 4 to any creature for {2}{R}, enabling on-demand firebend triggers
- Jasmine Dragon Tea Shop: Flexible mana + Ally token production
- Fabled Passage: Thinning + fixing

**Basic land ratio:** 14 basics (Forest ×4, Island ×4, Mountain ×2, Plains ×2, Swamp ×2). Sufficient for Farseek, Nature's Lore, and Rampant Growth; each of the three basic-land ramp spells can reliably find a target. Green and Blue have four basics each, supporting check land activation.

**Score: 7/10** — Full color coverage; shock lands raise fixing quality. Remaining enters-tapped ratio is manageable.

---

### 2. Mana Ramp Assessment

**Total ramp sources: 16** (above the 8-12 target)

| Card | CMC | Type | Notes |
|------|-----|------|-------|
| Sol Ring | 1 | Artifact | {C}{C} immediately |
| Barrels of Blasting Jelly | 1 | Artifact | Any color once/turn |
| Wayfarer's Bauble | 1 | Artifact | Delayed fetch basic |
| Birds of Paradise | 1 | Creature dork | Flying, any color |
| Great Divide Guide | 2 | Creature dork | Any color in identity |
| Hermitic Herbalist | 2 | Creature dork | Any color, cheaper w/ Lessons |
| Farseek | 2 | Land ramp | Non-Forest basic tapped |
| Nature's Lore | 2 | Land ramp | Forest untapped |
| Rampant Growth | 2 | Land ramp | Basic tapped |
| Aang's Journey | 2 | Land ramp (Lesson) | Basic tapped |
| Shared Roots | 2 | Land ramp (Lesson) | Earthbend + 2 basics |
| Bender's Waterskin | 3 | Artifact | Any color, untaps on opponents' turns |
| Cycle of Renewal | 3 | Land ramp (Lesson) | Airbend + sac land for 2 basics |
| The Lion-Turtle | 3 | Creature dork | Any color w/ 3+ Lessons in gy |
| Earthbender Ascension | 3 | Enchantment | ETB earthbend + fetch basic |
| Jasmine Dragon Tea Shop | 0 | Land | Ally mana + token |

**CMC distribution of ramp:**
- 1 CMC: 4 sources (Sol Ring, Barrels, Bauble, Birds)
- 2 CMC: 7 sources (Herbalist, Guide, Farseek, Nature's Lore, Rampant Growth, Journey, Shared Roots)
- 3 CMC: 5 sources (Waterskin, Cycle of Renewal, Lion-Turtle, Earthbender Ascension)

The 1-2 CMC concentration is excellent. Getting Sol Ring + Birds on turns 1-2 accelerates into Aang on turn 3, one full turn ahead of schedule. The Lesson ramp pieces (Aang's Journey, Shared Roots, Cycle of Renewal) serve double duty: ramp AND Lesson graveyard accumulation for Gran-Gran/Lion-Turtle activation.

**Commander-specific ramp:** At 4 CMC for Aang, any two 1-2 CMC ramp sources guarantee casting on turn 3. With 11 pieces at ≤2 CMC, the probability of having ramp available by turn 3 is very high.

**Score: 8.5/10** — Excellent ramp density and CMC distribution. Dual-purpose Lesson ramp pieces are a significant deck advantage.

---

### 3. Card Draw & Card Advantage

**Repeatable draw engines:**
1. **Avatar Aang (commander)** — up to 4 cards per full four-bend turn; Ba Sing Se triggers draw each time it's tapped for mana
2. **Gran-Gran** — loot once per turn; filters hand quality every turn for free
3. **Waterbending Scroll** — activated draw; costs {2} down to {0} with 3 Islands (realistically {1} with 2 Islands)
4. **Bitter Work** — draw on each attack trigger; curves with creature count
5. **Yue, the Moon Spirit** — incidental draw via waterbend cost reduction on spells

**Burst draw:**
6. **Waterbending Lesson** — draw 3 (Lesson; costs reduced by Gran-Gran + Iroh)
7. **Shamanic Revelation** — draw = creature count (potentially 8-12 cards with full board)
8. **Spirit Water Revival** — look at 6, keep 1
9. **Airbending Lesson** — draw 1 (airbend + draw)
10. **Airbender's Reversal** — draw 1 (removal + draw)
11. **Enter the Avatar State** — draw 1 (protection + draw)
12. **Energybending** — draw 1 (fixing + draw)
13. **Arcane Denial** — draw 1 (counter + draw)
14. **Aang's Journey** — cantrip draw (ramp + draw)

**Total draw sources: 14** (well above the 8-12 target)

**Bending draw math with Aang in play:**
- Each waterbend = draw 1
- Each earthbend = draw 1
- Each firebend = draw 1 (requires firebending keyword, not damage)
- Each airbend = draw 1

With Haru + Katara in play and three Allies entering, that's 3 earthbends doubled = 6 draws in a single turn. This bursty draw is the deck's main strength — the engine self-fuels once established.

**Draw curve (when each source comes online):**
- Turns 1-3: Sol Ring, Birds, ramp (no draw but ramp accelerates into Aang)
- Turn 4: Aang in play, first draws from bending begin
- Turn 5+: Gran-Gran online, Waterbending Scroll active, bending draws accumulating

The deck has a slight early-draw gap (turns 1-3), compensated by ramp density. No pure draw available before Aang arrives.

**Score: 8/10** — Excellent draw density with compounding bending triggers. Slight weakness in early-game draw before Aang.

---

### 4. Interaction & Removal

**Counterspells (5):**
- Counterspell ({U}{U}) — hard counter, best in class
- Arcane Denial ({1}{U}) — soft counter + cantrip
- An Offer You Can't Refuse ({U}) — 1-mana counter for noncreature spells (gives opponent 2 Treasures)
- It'll Quench Ya! ({1}{U}) — Lesson counterspell; costs {0} with Gran-Gran + Uncle Iroh
- Airbender's Reversal ({1}{W}) — Lesson; destroy attacker OR airbend your own creature

**Targeted removal (5):**
- Airbending Lesson ({2}{W}) — airbend (temporary exile) any nonland permanent + draw; instant speed
- Aang, the Last Airbender (ETB) — airbend target opponent's permanent; soft removal
- Watery Grasp ({U}) — tap lock, prevents attacker/blocker from untapping
- Origin of Metalbending ({1}{G}) — earthbend up to 2 lands (destroys earthbended lands) OR indestructible counter on creature
- Day of Black Sun ({X}{B}{B}) — board wipe for MV ≤ X; waterbend if applicable

**Protection spells (4):**
- Heroic Intervention ({1}{G}) — board-wide hexproof + indestructible
- Enter the Avatar State ({W}) — single creature hexproof + flying; 1-CMC Lesson
- Octopus Form ({U}) — single creature hexproof; 1-CMC Lesson; 7 copies in collection but only 1 in deck
- Lightning Greaves ({2}) — haste + shroud on commander

**Total interaction: 14 pieces** (within 8-12 target; slightly above, which is appropriate for a 5-color value deck)

**Instant-speed interaction:** 10/14 pieces are at instant speed or ETB triggers. Good reactive capability.

**Weaknesses:**
- **No artifact/enchantment targeted removal** in the main 99 (Airbending Lesson handles any nonland permanent temporarily, but permanent removal of enchantments is not present)
- **No exile for graveyards** — opponent recursion/reanimation strategies are difficult to interact with
- Day of Black Sun is the only true board wipe; the deck is light on mass removal, which can be a problem against go-wide aggro

**Score: 6.5/10** — Good counterspell package, solid protection, but thin on permanent targeted removal and graveyard interaction.

---

### 5. Win Conditions & Game Plan Coherence

**Primary win condition: Aang's upkeep flip loop**
Once Aang's back face is active, each upkeep you may flip back to his front face, immediately triggering "gain 4 life, draw 4 cards, put 4 +1/+1 counters, deal 4 damage to each opponent." In a 3-player game, this deals 4 damage per upkeep to each opponent — 5 activations kills both opponents. With 3+ players, it scales linearly. Each flip also draws 4 cards and adds 4 +1/+1 counters to Aang, making him progressively larger (potential 6/6 + 20 counters = 26/26 flying).

**Backup win conditions:**
1. **Wide Ally combat** — Katara, the Fearless + Firebender Ascension makes attacks triggering 4× per creature. Fire Lord Zuko scales as a lethal attacker (firebending X where X = his power; with counters, this can be 15-20 power).
2. **Yue combo line** — With Katara (Water Tribe's Hope) tapping the team to waterbend, Yue can free-cast any noncreature spell. Free Shamanic Revelation mid-combat draws 8+ cards.
3. **Cost-reduction storm** — With Aang back face + Gran-Gran + Uncle Iroh, all Lessons cost {0}-{1}. Playing 6-8 Lessons in one turn while drawing cards from the Lesson synergies can establish an unbeatable board state.

**Game plan coherence:** Very high. Nearly every card in the deck either directly bends, enables bending, or protects the pieces that do. The Lesson synergy package (Gran-Gran, Uncle Iroh, The Lion-Turtle, Hermitic Herbalist) creates a self-reinforcing loop: more Lessons → cheaper Lessons → more Lessons.

**Estimated goldfish speed:** Turn 7-9 for first flip; win by turn 12-14 via upkeep loop, or turn 8-10 via wide combat.

**Score: 7.5/10** — Primary win condition is clear and powerful; multiple backup routes. Somewhat slow to assemble.

---

### 6. Synergy & Card Quality

**Commander synergy:** ~85% of non-land cards directly synergize with Avatar Aang's bending draw or the transform/back-face cost reduction. Only Birds of Paradise and Arcane Denial have no direct bending synergy (though both are high-quality generic cards).

**High-synergy standouts:**
- **Katara, the Fearless** — doubles all Ally triggers, including bending draws (Aang draws twice for each doubled earthbend/waterbend trigger)
- **Gran-Gran** — enables free Lesson chains; fuels Lion-Turtle and Herbalist simultaneously
- **Earthbender Ascension** — ETB earthbend AND ramp AND landfall counters; triple value for 3 CMC
- **Firebender Ascension** — creates firebender immediately AND doubles attack triggers at threshold
- **The Legend of Roku** — ramp, draw, and Avatar Roku (firebending 4) in one saga; every chapter triggers something from Aang

**"Dead cards" analysis:**
- **Watery Grasp** — can feel weak in games without a threatening creature to lock; however, the sacrifice-to-waterbend {5} ability rescues it as a late-game bending trigger
- **Vindictive Warden** — 3 CMC for 1 damage to each opponent per activation is slow; primarily included for firebending 1 as a cheap firebend trigger
- **Honest Work** — effect is situational (requires paying bending cost in same turn); strong in active bending turns but dead in others
- **Fated Firepower** — only activates with firebend triggers; if firebenders are removed, this enchantment becomes a dead card

**Internal synergy beyond commander:**
- Lesson cards in graveyard → Gran-Gran cost reduction → cheaper Lessons → more Lessons in graveyard → loop
- Ally ETB → Haru earthbends → Katara doubles → Aang draws → more cards to play → more Allies
- TLA dual lands sacrifice to draw → thins deck → improves draw quality

**Score: 7.5/10** — Very high commander synergy; strong internal loops. A few situational cards bring the score down slightly.

---

### 7. Mana Curve Distribution

**Non-land CMC breakdown (62 non-commander cards):**

| CMC | Count | Cards |
|-----|-------|-------|
| 1 | 10 | Gran-Gran, Momo, Birds of Paradise, Sol Ring, Barrels of Blasting Jelly, Wayfarer's Bauble, Enter the Avatar State, Octopus Form, An Offer You Can't Refuse, Watery Grasp |
| 2 | 23 | Haru, Great Divide Guide, Earth King's Lt., Hermitic Herbalist, Fire Sages, Airbender's Reversal, Origin of Metalbending, Energybending, It'll Quench Ya!, Counterspell, Arcane Denial, Heroic Intervention, Shared Roots, Crashing Wave, Farseek, Nature's Lore, Rampant Growth, Aang's Journey, Firebender Ascension, Airbender Ascension, Honest Work, Lightning Greaves, Waterbending Scroll |
| 3 | 16 | Katara Fearless, Toph, Uncle Iroh, Lion-Turtle, North Pole Patrol, Vindictive Warden, Katara Prodigy, Airbending Lesson, Cycle of Renewal, Spirit Water Revival, Earthbender Ascension, Bitter Work, Fated Firepower, Bender's Waterskin, Glider Staff, Fire Lord Zuko |
| 4 | 7 | Zuko Exiled Prince, Yue, Aang Last Airbender, Sun Warriors, Waterbending Lesson, Earthbending Lesson, Legend of Roku |
| 5 | 4 | Katara Water Tribe's Hope, Badgermole, Shamanic Revelation, Aang at the Crossroads |
| 6 | 1 | Appa, Loyal Sky Bison |
| X | 1 | Day of Black Sun |

**Commander:** 4 CMC

**Average CMC (non-land, non-commander):** 2.68

The curve peaks at 2 CMC (37% of non-land cards) and rapidly drops off. This is excellent for a 5-color deck — cheap interaction, cheap ramp, and cheap bending enablers. The 4-5 CMC cards are all high-impact payoffs (Waterbending Lesson for 3 draws, Earthbending Lesson for earthbend 4, Katara Water Tribe's Hope as a mass waterbend trigger). Appa at 6 CMC is the curve top, appropriate for a 6/6 flying air-bender.

The deck can function at 3-4 mana — casting Haru, Gran-Gran, and a 2-CMC Lesson — without needing Aang in play to generate value.

**Score: 8.5/10** — Near-ideal curve for a 5-color midrange deck. Low average CMC with impactful top-end threats.

---

### 8. Card Type Balance

| Type | Count | Notes |
|------|-------|-------|
| Creatures | 24 | Healthy for an Ally tribal value deck |
| Instants | 12 | Strong — 7 are Lessons, most draw or protect |
| Sorceries | 11 | Ramp-heavy, includes 5 Lesson sorceries |
| Enchantments | 8 | Four Ascensions are the transform engine |
| Artifacts | 7 | Mana-focused; Lightning Greaves for protection |
| Lands | 37 | Multi-layer fixing |

**Lesson sub-type count (Instant + Sorcery Lessons):** 12 Lesson cards
- Instant Lessons: Airbending Lesson, Airbender's Reversal, Cycle of Renewal, Enter the Avatar State, Octopus Form, Origin of Metalbending, Energybending, It'll Quench Ya!
- Sorcery Lessons: Waterbending Lesson, Shared Roots, Earthbending Lesson, Aang's Journey

**Creature type distribution:**
- Ally subtype: 20 of 24 creatures → dense tribal synergy with Katara, the Fearless
- Avatar subtype: 4 (Avatar Aang, Aang the Last Airbender, Aang at the Crossroads, Appa)
- Non-tribal: Birds of Paradise (Bird)

**Type balance vulnerability:** The 24 creatures leave the deck somewhat exposed to board wipes. Only Heroic Intervention prevents this. If Day of Black Sun hits the field, the deck can rebuild but loses tempo significantly. The artifact count (7) is low enough that artifact sweepers (Vandalblast, Shatterstorm) are not a major concern.

**Score: 7.5/10** — Well-balanced with appropriate Lesson density. Minor board wipe vulnerability.

---

### 9. Resilience & Protection

**Commander protection (5 pieces):**
- Lightning Greaves — haste + shroud; equip {0} to move between threats; the most important protection piece
- Enter the Avatar State — 1-mana Lesson that gives Aang hexproof + flying; protects at instant speed
- Octopus Form — 1-mana Lesson hexproof; copies available if needed
- Heroic Intervention — protects entire board from wraths and targeted removal
- Counterspell/Arcane Denial/An Offer You Can't Refuse — counter threats before they resolve

**Aang's tax cost:** If Aang is removed once and recast, the commander tax ({2} more) brings him to 6 CMC. With ramp available, this is castable by turn 5-6. The deck's ramp density ensures Aang can be recast. Gran-Gran does NOT reduce creature spells — Aang's recast tax is real.

**Graveyard interaction:** The deck makes minimal use of the graveyard (TLA dual lands sacrifice to draw, not recur). The deck has no dedicated recursion. Against reanimator strategies, the deck has no graveyard hate — a notable gap.

**Recursion:** None in the main 99. If Aang is removed three times, the effective cost becomes 10 CMC, likely uncastable. This is the deck's primary resilience risk.

**Combo resilience:** No combo reliance — the deck's game plan continues without the commander (Ally tokens, Lesson value, cost reduction from Gran-Gran still function).

**Score: 6/10** — Good commander protection but zero recursion and no graveyard hate. Commander tax is a real weakness in control-heavy metas.

---

### 10. Power Level Assessment

**Budget considerations:**
Estimated total deck value: **~$70-85**
- Premium cards: Heroic Intervention (~$8), Lightning Greaves (~$5), Birds of Paradise (~$5), Fabled Passage (~$5), Spirebluff Canal (~$3)
- TLA mythic/rares: Avatar Aang (~$3), Fire Lord Zuko (~$4), Toph (~$4), Firebender Ascension (~$3), Katara the Fearless (~$2)
- Majority of TLA cards: $0.25-$1.00 each

**Competitive viability:**
- Has efficient interaction (5 counterspells, Heroic Intervention)
- Has a coherent game plan with multiple win vectors
- Missing premium staples: Rhystic Study, Cyclonic Rift, Demonic Tutor, Teferi's Protection, Arcane Signet, Smothering Tithe
- No tutors to find Aang's combo pieces; relies on card draw
- Mana base lacks shock/fetch lands — color consistency is functional but not tight

**EDH Bracket Estimate: Bracket 2–3 (Low Focused)**

The deck qualifies as bracket 2-3 because:
- Contains 5 counterspells (above casual threshold of 0-2)
- Has a specific transform combo as primary win condition
- Has multiple ways to generate value through Lessons and bending
- Does NOT contain any "Game Changers" (Fierce Guardianship, Cyclonic Rift, Rhystic Study, Smothering Tithe, etc.)
- Mana base improving — Sacred Foundry, Blood Crypt, Overgrown Tomb added; 15 of 37 lands still enter tapped
- No tutors to find key pieces

At a table of bracket 2-3 decks, this deck is competitive and can win. Against bracket 4 optimized decks, the slower mana base and lack of premium interaction will struggle.

**Meta considerations:**
- Strong vs. midrange and other creature-based decks (Heroic Intervention, board wipe, efficient trading)
- Weak vs. fast combo (no fast interaction before turn 3-4 when mana comes online)
- Weak vs. control (no recursion if Aang is countered/removed repeatedly)
- Moderate vs. stax (enough basics to weather resource denial)

**Score: 6.5/10 overall power level** (Bracket 2-3 on the 4-bracket scale)

---

## Executive Summary

**Overall Rating: 6.7/10 — Bracket 2–3 Focused Midrange (improved mana base)**

**Key Strengths:**
- Extraordinary draw engine when Aang is in play (up to 4 draws/turn from bending alone)
- Gran-Gran + Uncle Iroh cost-reduction stack is genuinely powerful; Lessons become near-free
- Katara, the Fearless is a force multiplier that can double every trigger in a single turn
- 16 ramp sources with heavy 1-2 CMC concentration ensures Aang lands on curve
- All 10 color pairs covered in the land base; TLA duals sac to draw when fixing is no longer needed
- Low average CMC (2.68) means the deck is never stranded with dead cards in hand

**Key Weaknesses:**
- Enters-tapped land count reduced to 15 of 37 (down from 18); shock land additions help early turns
- Limited recursion — Iroh, Grand Lotus adds Lesson/spell flashback, but repeated commander removal is still costly
- No graveyard interaction (hate or use)
- Only one board wipe (Day of Black Sun); vulnerable to wide token strategies
- Missing top EDHRec includes: Aang, Swift Savior (78%), Avatar's Wrath (74%), Waterbender Ascension (70%), Sokka, Tenacious Tactician (67%)
- No tutors to find Aang or key pieces; relies on high card draw for consistency

---

## Detailed Breakdown

| Criterion | Score | Notes |
|-----------|-------|-------|
| Mana Base | 7/10 | Full color coverage; shock lands improve fixing quality |
| Ramp | 8.5/10 | 16 sources, excellent CMC distribution |
| Card Draw | 8/10 | Powerful bending engine; early-game gap |
| Interaction | 6.5/10 | Good counterspells; thin removal, no enchantment/artifact removal |
| Win Conditions | 7.5/10 | Clear primary; multiple backups |
| Synergy | 7.5/10 | 85%+ commander synergy; strong loops |
| Curve | 8.5/10 | Low average CMC; impactful top-end |
| Type Balance | 7.5/10 | Good balance; board wipe vulnerability |
| Resilience | 6/10 | Zero recursion; good protection otherwise |
| Power Level | 6.5/10 | Bracket 2-3; functional but below bracket 3 optimized |
| **Total** | **7.5/10** | |

---

## Recommendations

### High Priority (adds or swaps to reach Bracket 3)

**Completed:**
| Add | Replace | Reason |
|-----|---------|--------|
| Iroh, Grand Lotus | Fire Sages | Lesson graveyard flashback engine + firebending 2; see [aang-master-of-elements-v1-iroh-grand-lotus-evaluation.md](aang-master-of-elements-v1-iroh-grand-lotus-evaluation.md) |

**Swap in:**
| Add | Replace | Reason |
|-----|---------|--------|
| Arcane Signet | Waterbending Scroll | Better and cheaper mana rock; Scroll's draw requires too many Islands |
| Chromatic Lantern | Bender's Waterskin | Lantern fixes all lands permanently; Waterskin only fixes one per turn |
| Swiftfoot Boots | Honest Work | Redundant commander protection; Honest Work's effect is situational |
| Mystic Remora | Bitter Work | Fixes turns 1–3 draw gap; Bitter Work's attack-draw is redundant once Remora and Aang are online; earthbend {4} is covered by Earthbending Lesson, Ba Sing Se, and earthbend Lessons |
| Swords to Plowshares or Path to Exile | Vindictive Warden | Best single-target removal; Warden's 1 damage is too slow |
| Aang, Swift Savior | Fated Firepower | 78% EDHRec inclusion; critical missing Avatar piece |
| Avatar's Wrath | Watery Grasp | 74% EDHRec; the deck's signature board wipe — **also serves as second mass removal** since Cyclonic Rift is unavailable |
| Waterbender Ascension | Badgermole | 70% EDHRec; ongoing draw engine via waterbend quest |

**Keeping (no swap):**
| Card | Notes |
|------|-------|
| Day of Black Sun | Cyclonic Rift unavailable; retain as primary X-based creature wipe. Pair with **Avatar's Wrath** above for two-board-wipe coverage vs tokens |

### Land Improvements (Critical for WUBRG Bracket 3+)

**Completed:**
| Add | Replace | Reason |
|-----|---------|--------|
| Exotic Orchard | Jasmine Dragon Tea Shop | Reliable 5-color fixing in multiplayer; Tea Shop's Ally token is nice but redundant with Haru/Katara lines and less consistent than Orchard |
| Path of Ancestry | Omashu City | Scry 1 on every Ally/Avatar cast (~20 creatures); Omashu was R/G tapped dual with sac-draw — fixing now covered by Orchard, shocks, and check lands |
| Cascading Cataracts | Serpent's Pass | See below |

**Cascading Cataracts — why Serpent's Pass?**

Omashu City is already gone (Path of Ancestry). The bracket3 doc listed **Omashu City or Serpent's Pass** for Cataracts; with Omashu used, **Serpent's Pass** is the matching cut:

| | Serpent's Pass | Cascading Cataracts |
|---|----------------|---------------------|
| Enters | Tapped | Untapped |
| Fixing | {U} or {B} only | With 5+ basics (you run 14), `{5}, {T}` adds {W}{U}{B}{R}{G} |
| Extra | Sac to draw | Pairs with Aang back face — any five mana becomes cast-anything fuel |
| Redundancy | U/B covered by Dismal Backwater, Meditation Pools, Spirebluff, etc. | Fills the “need all five colors same turn” gap better than any single dual |

You still keep **7 other TLA sac-to-draw lands** (Misty Palms, North Pole Gates, Meditation Pools, Kyoshi Village, Airship Engine Room, Boiling Rock Prison, Sun-Blessed Peak) for late-game card flow — cutting two sac duals (Omashu + Serpent's Pass) does not gut that package.

**Alternative cut for Cascading Cataracts** (if you want to keep more sac-draw duals):

| Replace instead | When to prefer it |
|-----------------|-------------------|
| **Scoured Barrens** | Cut the weakest land first — always tapped W/B gate with only 1 life; zero synergy with Aang |
| **Dismal Backwater** | Same logic — weakest U/B gate; you still have 10+ blue and 11+ black sources without it |

Prefer **Serpent's Pass** over the gates if you are already cutting Omashu — both gates are lower priority than redundant tapped duals once Orchard and Path are in.

**Still recommended (not yet acquired):**
1. **Breeding Pool, Stomping Ground, Temple Garden, Hallowed Fountain, Steam Vents, Watery Grave, Godless Shrine** — replace remaining gate lands (**Scoured Barrens**, **Dismal Backwater**) first; Sacred Foundry, Blood Crypt, and Overgrown Tomb are already in the deck
2. **Three Tree City, Secret Tunnel, Abandoned Air Temple** — TLA lands with better fixing if available in collection

### Missing Avatar Cards to Acquire

| Card | EDHRec % | Priority | Role |
|------|----------|----------|------|
| Aang, Swift Savior | 78% | Highest | Best draw trigger multiplier |
| Avatar's Wrath | 74% | High | Signature deck board wipe |
| Waterbender Ascension | 70% | High | Ongoing draw engine |
| Sokka, Tenacious Tactician | 67% | Medium | Combat threat and value |
| Appa, Steadfast Guardian | 66% | Medium | Protection + airbend |
| Toph, the First Metalbender | 66% | Medium | Artifact removal + earthbend |
| Toph, Hardheaded Teacher | 64% | Medium | Counter-based draw |
| Hakoda, Selfless Commander | 56% | Medium | Ally wide protection |
| Aang's Iceberg | 52% | Low | Ongoing bending draw enchantment |
| Redirect Lightning | 49% | Low | Defensive instant for firebend decks |

---

## Red Flags

1. **Commander tax vulnerability** — If Avatar Aang is removed three times, the recast cost reaches 10 CMC. With zero recursion and no way to reduce commander tax, this is a potential game-losing spiral. Adding **Swiftfoot Boots** and increasing counterspell quality (Fierce Guardianship) mitigates this.

2. **Mana enters-tapped problem** — With 15 lands entering tapped (down from 18 after adding Sacred Foundry, Blood Crypt, and Overgrown Tomb), the early-game speed has improved. The remaining TLA duals still create some clunkiness but are now balanced by three shock lands that reliably enter untapped.

3. **No artifact or enchantment targeted removal** — If an opponent resolves Rhystic Study, Propaganda, Smothering Tithe, or similar problem permanents, the deck has no immediate answer. Airbending Lesson provides temporary exile but not permanent removal. Adding Generous Gift or Return to Nature addresses this.

4. **No graveyard interaction** — Against reanimator, dredge, or self-mill strategies, the deck has no tools. A single Tormod's Crypt or Rest in Peace would remove this vulnerability.

5. **Firebend dependency on attackers** — The firebend draw requires a creature with the **firebending N** keyword to attack. If the board is stalled (opponent has flying blockers, fog effects, or Ghostly Prison effects), the firebend draw fails. Fire Nation Palace mitigates this by granting firebending to any creature, but only one land can do this. Firebender Ascension's tokens provide backup.

6. **Single board wipe** — One Day of Black Sun is insufficient against token-based strategies (Rhys the Redeemed, Myrel, Krenko, etc.). The deck needs Avatar's Wrath (the thematic board wipe) or a second general wipe (Blasphemous Act) to handle wide boards.

---

## Power Level: Bracket 2–3

**Estimated bracket: 2–3 (Low Focused)**

The deck sits comfortably at the intersection of bracket 2 and bracket 3. It has a coherent synergistic theme with multiple win vectors, a legitimate card draw engine (Aang's bending draws), and a small counterspell package. It lacks some premium staples (Rhystic Study, Cyclonic Rift, tutors) that would push it firmly to bracket 3.

With the recommended acquisitions (Iroh Grand Lotus ✓, Arcane Signet, Chromatic Lantern, Mystic Remora, Swords to Plowshares, Avatar's Wrath, Waterbender Ascension, Aang's Swift Savior — **keeping Day of Black Sun** in place of Cyclonic Rift), this deck reaches **solid Bracket 3** — capable of winning against experienced pilots at a focused table.
