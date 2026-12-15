# Commander Deck Solitaire Test

## Core Philosophy

The Solitaire Test is not designed to determine whether a Commander deck wins. It is designed to identify where a deck breaks. Every Commander deck is a machine, and these tests isolate different parts of that machine to reveal weaknesses.

The method comes from [The Solitaire Test: Five Turns Every Commander Deck Must Survive](https://www.youtube.com/watch?v=AEj7ltPvHEw) (Arcane Broadcast). Give the deck five turns by itself. Use one perfect opening as a story, and use a game where every engine survives as a story. Run five short tests, and add one problem on purpose each time. By the end, you should know whether the deck can start, keep moving, survive losing its commander, rebuild after a wipe, and turn a good board into an actual win.

That is what goldfishing is good for. It shows when the deck is waiting on itself. It cannot tell you how three real opponents will vote, bluff, or sequence their interaction, and it is not a win-rate forecast.

---

## What This Battery Is For

Each test asks one question and adds one problem. Read a single run as a story. Read the same miss across runs as a construction problem.

- Run the velocity test (Test 2) five times. One slow hand is a story. Four slow hands are a reason to inspect the list.
- Shuffle, draw seven, and make the mulligan decision you would make in a real game. Judge the seven cards you actually draw. Keeping because you know the top card flatters the deck.
- Write down one reason for the keep. If the only reason is "maybe I draw out of it," call that a failed keep.
- After a failure that repeats, change at most three cards, rerun the same tests, and compare. The comparison is the result. Buying ten cards because one opening felt bad is a different activity.

## Tooling

The shuffle and the deal are [scripts/solitaire_test.py](../scripts/solitaire_test.py). The commander stays in the command zone. The script shuffles the other 99, deals the hands these tests ask for, and plays a greedy on-the-play goldfish. A Sol Ring is cast only when the shuffle dealt it. Mana costs come from `scryfall_cache.json`.

```bash
python3 scripts/solitaire_test.py path/to/deck.md
python3 scripts/solitaire_test.py path/to/deck.md --seed 20261001 --runs 5
```

The deck markdown needs a `## Commander` line and an `## Import list` block. The script writes a markdown report next to that deck list, named `<deck-file>-solitaire-test.md`. The report records each test's hands and turns, the red flags that repeated, and the findings. It is a record of the cards the deck actually drew. It is not a win-rate forecast.

The report states its assumptions: turn 1 does not draw, battlebond lands enter untapped, and cards that need opposing players (Mana Geyser, Windfall, Exotic Orchard) are not treated as goldfish failures. Rerun the same seed after a three-card change and compare the two reports.

---

# Test 1: The Opening Hand

## Goal

Determine whether the deck can start before the commander has to rescue it.

A keepable hand has usable colors, a path to land drops on turns 1–3, and one action that moves the plan forward. The commander may be in the plan. The hand still needs a first play that does not wait for the command zone.

## How to run it

Shuffle. Draw seven. Decide the keep the way you would at a table, and write one sentence that says why.

Judge the seven you drew.

- Do not keep the hand because you know the next card.
- Do not deal yourself a [Sol Ring](https://scryfall.com/card/cmm/410/sol-ring) that was not in those seven. Its oracle text is `{T}: Add {C}{C}.` A free Sol Ring hides a color problem and makes turn 2 look faster than the list is.
- Five lands can still be a mulligan when the other two cards cost seven and eight. The hand has mana and no early action.
- Two lands can be a keep when the deck has cheap selection and a real path to the third land. Count the plan, not the land total.

## Purpose

Determine whether the deck can reliably start functioning.

Evaluate:
- Usable colors
- Early land drops
- An action that advances the plan before the commander appears

## What to look for

Write down, for the hand you kept:

- Which colors the lands and rocks actually produce, and which spells those colors can cast.
- Whether turns 1, 2, and 3 each have a land drop, or a cheap spell that finds one.
- The first meaningful play, and which part of the strategy it advances.
- The one-sentence keep reason. A plan names a play. A hope names a card you do not have yet.

## Questions to Ask

### Mana
- Do I have the colors I need?
- Can I cast my earliest plays?
- Can I make land drops on turns 1, 2, and 3?

### Development
- What is my first meaningful play?
- Does my hand advance the deck's strategy?
- Am I relying entirely on topdecks?

### Risk
- Why am I keeping this hand?
- Is there an actual plan?
- Or am I saying, "hopefully I draw into something"?

## Red Flags

### Color Problems
A hand may technically contain lands but still fail to function if it cannot cast relevant spells.

### Commander Dependency
If the hand only works once the commander arrives, the deck may be overly dependent on the commander.

## Success Criteria
By Turn 3, you should have:
- Mana development
- At least one engine piece
- Card flow, ramp, interaction, or board presence

## Performance

**When the hand passes.** More opening sevens are real keeps, so the deck mulligans less often and starts the game with a full hand. Turns 1–3 spend mana on the plan: a ramp spell, a cantrip, a body, or a piece of interaction. The commander arrives into a board that is already doing something, which means the first removal spell aimed at it does not also erase the early game.

**When the hand fails.** Spells stranded on the wrong colors are cards that do not exist for the first several turns, so the effective hand is smaller than seven. A keep whose only line is "cast the commander" spends those turns playing lands while the rest of the table develops. A keep whose reason is "hopefully I draw into something" is a mulligan that was not taken: the game starts behind, with no named play. Five lands and two expensive spells look stable and then do nothing until the midgame. Repeating any of these across hands means the mana base, the early curve, or the density of commander-independent plays is what the next three-card change should touch.

---

# Test 2: The First Five Turns

## Goal

Find the turn the deck stops setting the table and starts doing the job it is named for.

This test measures velocity. It does not ask the deck to win on turn 5.

## How to run it

Play the kept hand through turn 5 with no opponent. Run this test five times on fresh shuffles.

Track four things on every run:

- Missed land drops
- Unused mana
- Cards remaining in hand
- The first turn the deck performs its advertised role

Read unused mana together with Test 6. Mana held for an instant you actually have is interaction. Mana held because nothing in hand costs that much is a curve problem.

## Purpose

Measure deck velocity.

Track:
- Missed land drops
- Unused mana
- Cards remaining in hand
- The first turn the deck actually performs its advertised role

## What to look for

The identity turn is the first turn the archetype's loop is available, not the first turn a setup card resolves.

- **Aristocrats.** The turn you can create a creature, sacrifice it, and gain something from the death, in the same sequence.
- **Tokens.** The turn you create enough tokens for a payoff to matter, not the turn you make a single body.
- **Voltron.** The turn the commander can attack with protection available.
- **Spellslinger.** The turn you cast multiple spells.
- **Reanimator.** The turn you reanimate something. A large creature still in hand is not the identity turn.

Also note whether the hand is emptying with no refill, or staying full because mana never gets spent.

## Questions to Ask

### Efficiency
Every turn ask:
- How much mana did I spend?
- How much mana was wasted?

### Identity
When does the deck become itself?

Examples:

#### Aristocrats
When can I:
- Create a creature
- Sacrifice it
- Gain value

all in the same sequence?

#### Tokens
When do I create enough tokens for payoff cards to matter?

#### Voltron
When can my commander safely attack?

#### Spellslinger
When am I casting multiple spells per turn?

#### Reanimator
When am I actually reanimating something?

## Red Flags

### Dead Turns
Turns consisting only of "Land, pass" often indicate construction problems.

### Endless Setup
If the deck only ramps and draws cards for five turns without creating pressure, it may be overbuilt for setup and underbuilt for execution.

## Success Criteria
By Turn 5:
- The engine is online
- The deck is doing its primary thing
- Mana is being used efficiently

## Performance

**When the five turns pass.** Mana spent is mana that became a permanent, a card, or a stored answer. The deck reaches its advertised job while it still has cards in hand, so the engine refills as it spends. Arriving at that identity turn on time means the deck is presenting a board, a drain, or a spell chain before the table has had five full turns to set up an answer. Across five runs, a stable identity turn is evidence the curve and the density of role cards are doing their job.

**When the five turns fail.** Each missed land drop pushes every spell in hand back a turn, and the spells drawn on top of that miss arrive into the same shortage. Unused mana, turn after turn, means the curve is too high, the early plays are too few, or lands are entering tapped on the turns the spells needed them. An empty hand with no engine is a deck that will topdeck from here. Five turns of ramp and card draw with no pressure give the table time to find interaction before the deck does the thing it was built to do, and the growing mana total is a target. One slow run is a draw. Four slow runs out of five are a list.

---

# Test 3: Commander Removal

## Goal

Decide whether the commander is an engine or a crutch.

The commander is allowed to be the best card in the deck. The test asks whether one removal spell turns the rest of the hand off with it.

## How to run it

Reset and play another hand. The first time the commander enters the battlefield, put it back into the command zone before your next turn. Then add the tax, and keep playing.

[Comprehensive Rules 903.8](https://magic.wizards.com/en/rules) (rules dated 2026-09-25): a player may cast a commander they own from the command zone, and that spell costs an additional `{2}` for each previous time that player has cast it from the command zone this game. That extra cost is the commander tax. The tax counts casts from the command zone. It does not count the number of times the commander has died or been returned there.

This run already cast the commander once from the command zone, so the recast costs `{2}` more than the printed mana cost. Cards with a second job are what keep that turn alive: a token maker can still make bodies, a draw engine can still find the next land, and a removal spell can still buy a turn.

## Purpose

Determine whether the commander is an engine or a crutch.

Remove the commander immediately after it enters play and continue the test.

## What to look for

On the turn after the commander leaves, write down which of these still function without it:

- Card draw
- Ramp
- Pressure
- Interaction

Then note whether the cards left in hand do anything before the taxed recast resolves. A hand of payoffs that all say "when your commander..." spends the turn casting the commander again and doing nothing else.

## Questions to Ask

### Independence
If the commander disappeared:
- Can I still draw cards?
- Can I still ramp?
- Can I still pressure opponents?
- Can I still interact?

### Flexibility
Do my cards function independently of the commander?

## Archetype-Specific Considerations

### Voltron
Can I survive long enough to recast my commander?

Voltron often loses power when the commander leaves, and that is expected. The performance question is whether the suit, the protection, and the mana to pay the tax are in the deck, or whether the first removal spell is the end of the game. A commander that must attack to matter, with no way to live through the crack-back or the follow-up removal, fails this test even if the equipment is excellent.

### Tribal
Are my creatures useful without commander support?

A lord, an anthem, or a triggered ability on the commander can be the payoff. The creatures still need a board presence, a block, or a mana ability when that payoff is in the command zone waiting on `{2}` more. Creatures that are vanilla until the commander arrives are a board that looks full and does not function.

### Combo
Is the commander one piece of the combo or the entire combo?

One piece can be tutored around, protected, or replaced for a turn while the other pieces sit in play. The entire combo means there is no line until the tax is paid, and every removal spell aimed at the command zone is a time walk.

## Red Flags

If removing the commander effectively ends your turn or strategy, the deck is over-concentrated.

## Success Criteria
The deck should lose power.

The deck should not lose functionality.

A deck that is just as strong with the commander in the command zone may be ignoring the card the list is built around. This test wants a power drop with the engine still running.

## Performance

**When the deck passes.** Opponents who spend a removal spell on the commander do not also take your turn. You keep drawing, ramping, pressuring, or interacting while the recast waits for a turn you can afford. Paying the tax later is a choice about mana, not the only line left in the hand. The 99 is doing a job the table can see even when the most obvious card is gone, which makes the commander a force multiplier instead of a single point of failure.

**When the deck fails.** The `{2}` tax consumes the turn, and the cards in hand were chosen to be good only after the commander arrives, so the following turn is often lost as well. The table can see that card in the command zone from the start of the game and can aim the first answer at it on purpose. Over-concentration means the rest of the list is a pile of enablers for one permanent. The next change is another route into the same engine: a second card that draws, a second card that makes the resource, or a payoff that functions while the commander is taxed.

---

# Test 4: Board Wipe Recovery

## Goal

Measure whether the deck can become relevant again from the battlefield a wipe actually leaves.

Resilience here is one recovery turn, played from an empty creature board, with the mana you really have.

## How to run it

Play another five turns. At the end of turn 5, destroy every creature you control. Untap and play one recovery turn. Use the state the wipe left.

[Comprehensive Rules 701.8a](https://magic.wizards.com/en/rules): to destroy a permanent, move it from the battlefield to its owner's graveyard. Destroyed cards stay in the graveyard unless a card you actually control, or a spell you can cast with the mana you have, puts them somewhere else. Quietly returning them invents a card the list does not have this turn.

A creature wipe leaves artifacts, enchantments, planeswalkers, and lands. [Commander rule 7](https://mtgcommander.net/index.php/rules/) and CR 903.9a: if a commander is in a graveyard or in exile and was put there since the last state-based action check, its owner may put it into the command zone. Choosing the command zone makes the next cast from that zone cost the commander tax from CR 903.8. Leaving the commander in the graveyard is legal, and it is only a recovery if you have a reanimation effect you can cast now.

Death triggers that fire on the creatures the wipe just destroyed are real value, and they resolve during the wipe. An enchantment that pays off a later death did not rebuild the empty battlefield. It is waiting for a creature you no longer have.

An eight-mana recovery spell is a real card later in the game. If you untap the recovery turn with six mana, it did not recover this turn.

This procedure uses destroy. It does not stand in for an exile wipe. A graveyard plan that looks resilient here can still fold when the creatures never reach the graveyard.

## Purpose

Measure resilience.

Simulate a board wipe and determine how effectively the deck rebuilds.

## What to look for

On the recovery turn, answer three questions from the video, in order:

- Can I cast something useful right now, with the mana I untap with?
- Does that spell or permanent work from an empty creature board?
- Do I end the turn with a board presence, more cards, or an engine that can function next turn?

Also note what survived because it was not a creature, and whether the commander's move to the command zone stacked a tax onto the same turn.

## Questions to Ask

### Immediate Impact
Can I cast something useful right now?

### Resource Recovery
Do I have:
- Card draw?
- Recursion?
- Token production?
- Another engine?

### Threat Recovery
Can I become relevant again within one or two turns?

## Red Flags

### Fake Recovery
A nine-mana recovery spell is not meaningful recovery if you cannot realistically cast it after a wipe.

### One-Dimensional Construction
If losing creatures causes the entire deck to stop functioning, recovery tools may be insufficient.

## Success Criteria
After a wipe, your turn should end with:
- A board presence
- Additional cards
- A functioning engine

One of the three is a start. Ending the recovery turn with none of them means the wipe ended the game.

## Performance

**When recovery passes.** You re-enter the game within one or two turns, on a turn the rest of the table is also rebuilding. Noncreature engines keep producing through a creature wipe, so the deck's mana and cards are still converting. Recursion that you can cast uses the graveyard the wipe just filled. Death triggers that fired on the wipe itself turned an opponent's reset into a resource. The deck spends the turn after a Wrath doing something, which is the difference between a setback and a loss.

**When recovery fails.** The turn after the wipe is another "land, pass," and the player who kept a hand rebuilds first. A one-dimensional creature deck has its engine in the graveyard and nothing on the battlefield that replaces it. A recovery spell you cannot cast is a dead card in the turn that mattered. Choosing the command zone on top of a creature wipe stacks the tax onto a turn that was already short on mana, so commander dependence and wipe fragility compound. If every run ends this way, trade one redundant payoff for a recovery piece that functions from an empty board at a cost you can pay on turn 6.

---

# Test 5: Closing the Game

## Goal

Determine whether the deck can name how a good board becomes a win.

The test is about conversion. It does not demand a fast combo.

## How to run it

On a fresh run, let the deck build its best reasonable board through turn 7. Play the cards you would actually draw and cast. Then stop adding permanents and ask how that board wins.

A reasonable board is the one this list produced, not a hand assembled by searching for the perfect seven.

## Purpose

Determine whether the deck can convert advantage into victory.

## What to look for

Name the finish out loud, in one sentence: "This board wins by doing X."

Check which of these the board actually has:

- Enough combat damage, with a way to connect
- A drain or other life-loss effect that is on the battlefield or in hand and castable
- A verified combo whose payoff is present, not a combo that still needs a card you have not drawn
- A single specific card the plan is waiting on

Then ask what Plan B is if that finisher is removed. Three cards that all win in the same crowded combat step are one win condition. Unlimited mana, a large hand, or a pile of treasures counts as a win only after you name the spell or attack that spends them.

## Questions to Ask

### Win Condition
If no one interacted with me, how would I end the game?

### Speed
How many turns does victory require?

### Reliability
Do I need:
- One card?
- Two cards?
- An extended sequence?

### Redundancy
If my primary finisher disappears, what is Plan B?

## Red Flags

### Infinite Value, No Victory
Drawing cards, generating treasures, or producing huge mana totals accomplishes little if none of those resources lead to a win.

### Fake Diversity
Multiple finishers that all rely on exactly the same method of winning may not provide meaningful redundancy.

## Success Criteria
You can clearly answer:

> This board wins by doing X.

within a reasonable timeframe.

## Performance

**When the close passes.** Cards, mana, and bodies turn into a life total on a clock you can state. The table knows what has to be answered, and so do you, which makes mulligan and sequencing decisions easier in real games. A Plan B that wins a different way means removing one finisher changes the clock and does not delete the win. The deck's setup from Tests 1–4 has somewhere to go.

**When the close fails.** A huge board that never reduces life is a pile of value the table can wipe, race, or ignore until someone else closes. Treasures, extra cards, and unused mana feel like a lead and then sit there. Waiting on one specific card means the "best board" is a stalled engine, and every turn spent waiting is a turn an opponent uses to find an answer or their own win. Three combat finishers that all need the same attack step die to the same fog, the same blocker, or the same removal spell. The fix is a conversion card, not another setup card.

---

# Pattern Recognition Framework

Do not react to a single bad game.

Look for repeated failures across multiple tests. One slow hand is a story. The same miss on four of five velocity runs, or the same stall every time the commander leaves, is the component to change.

| Repeated Failure | Likely Problem | Performance cost | Change |
|-----------------|---------------|------------------|--------|
| Missed colors | Mana base | Spells sit in hand and the early turns do nothing | Fix sources before adding payoffs |
| Missed land drops | Ramp or card selection | Every spell in hand is a turn late, and the miss compounds | Add a cheap land or a cheap finder |
| Commander dies and deck stalls | Excessive commander dependence | The tax eats the turn, and the hand has no second job | Add another route into the same engine |
| Board wipe ends the game | Insufficient recovery | The turn after the wipe is a loss while others rebuild | Trade one redundant payoff for recovery you can cast |
| Huge board but no win | Lack of finishers or conversion | Value never becomes a life total | Add conversion, not more setup |

Recommended approach:
1. Identify the recurring failure.
2. Change no more than three cards.
3. Repeat all tests.
4. Measure improvement.

The second pass is a comparison against the notes from the first pass: the same keep reasons, the same identity turn, the same recovery turn, the same named win. The comparison shows whether the three cards moved the weak component. It does not forecast a win rate, and it is a better decision than buying ten cards because one opening hand felt bad.

---

# Advanced Sixth Test: Interaction Test

This test is the boundary the video draws around goldfishing. It is not a sixth solo game. Tests 1–5 play against an empty table. They cannot show how three opponents will vote, bluff, or order their answers. Test 6 asks whether the list contains the tools those games will demand, and whether using them still leaves a plan.

## Goal

Evaluate whether the deck can advance its own plan and still interact with an opposing plan.

## How to run it

Use the board and hand you had at the end of a Test 2 run, around turn 5. Do not play the opponents. Ask whether a card you hold, or a mana ability you can activate, answers each prompt below. A card still in the library does not count.

Hold this next to Test 2's unused-mana note. Mana left open for an instant that is in your hand is a pass on both tests. Mana left open because the curve had nothing to cast is a fail on Test 2, and cutting interaction to "spend" that mana makes Test 6 worse.

## Purpose

Evaluate how the deck functions in a real Commander pod, not just in goldfishing.

## What to look for

By turn 5, with the cards you actually have:

- A way to stop a board wipe, or a way to come out of one ahead (this is the same recovery Test 4 measured, seen from the other side of the table).
- A way to stop a combo, which usually means stack interaction or a permanent answer at instant speed.
- A way to remove a major threat that is not your problem to race.
- A way to protect the engine you just assembled.

The plan still has to be on the battlefield or in hand after you spend that answer. Interaction that requires you to tap out of your own engine is a trade you should be able to see before the game.

## Questions to Ask by Turn 5

- Could I stop a board wipe?
- Could I stop a combo?
- Could I remove a major threat?
- Could I protect my engine?

## Red Flags

- No removal
- No stack interaction
- No protection
- No ability to respond to opponents

## Success Criteria

The deck can advance its own plan while still interacting with opposing plans.

## Performance

**When the list passes.** A turn spent on defense is still a turn with a line. You can answer the permanent that would end the game and keep a draw spell, a token maker, or a mana source for the turn after. The results from Tests 1–5 describe a deck that can spend some of its mana on someone else's plan without collapsing. Unused mana from Test 2, when an instant is in hand, is a resource rather than a curve error.

**When the list fails.** The solitaire runs overstate the deck. The first real answer — a wipe, a combo, a removed engine — ends the game that Tests 1–5 just called a success, because nothing in the ninety-nine responds and nothing protects the piece the tests relied on. A list with no removal, no stack interaction, and no protection wins the empty table and loses the pod. Adding that interaction is a performance gain even when it makes a goldfish look a turn slower.

---

# Final Evaluation

A well-built Commander deck should:

- Start consistently
- Develop efficiently
- Function without its commander
- Recover from disruption
- Convert advantage into victory
- Interact with opponents

The goal is not perfection.

The goal is identifying the weakest component of the deck and improving it through repeated, focused testing. Change at most three cards, run the same five tests again, and keep the component that moved. Leave the ones that already passed alone until the notes say otherwise.

---

## Sources

- [The Solitaire Test: Five Turns Every Commander Deck Must Survive](https://www.youtube.com/watch?v=AEj7ltPvHEw), Arcane Broadcast.
- [Sol Ring](https://scryfall.com/card/cmm/410/sol-ring), Scryfall. Oracle text: `{T}: Add {C}{C}.`
- [Comprehensive Rules 903.8](https://magic.wizards.com/en/rules), commander tax. Rules dated 2026-09-25. A commander cast from the command zone costs an additional `{2}` for each previous time its owner has cast it from the command zone that game. See also CR 903.9a for moving a commander from graveyard or exile into the command zone.
- [Comprehensive Rules 701.8a](https://magic.wizards.com/en/rules), destroy: move the permanent from the battlefield to its owner's graveyard.
- [Commander Rules](https://mtgcommander.net/index.php/rules/), especially rule 7 on the command zone.
