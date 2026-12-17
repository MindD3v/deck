#!/usr/bin/env python3
"""Layer 2 of the deck evaluation plan: a Monte Carlo goldfish.

Plays the deck alone thousands of times with fixed seeds, on the play, against
three opponents who do nothing. Card behavior comes from oracle text and tags
(mana.py), plus the deck's optional plan file (<deck>-vN-plan.json) for goals
and repeated triggers. Writes <deck>-vN-goldfish.md next to the deck and
appends a line to deck-metrics.jsonl.

Usage (from the repo root):
    python3 scripts/goldfish.py path/to/deck.md [--seed N --runs N --stress-runs N --hands N]
"""

import argparse
import json
import random
import re
import statistics
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from deck_io import ROOT, Tagger, load_oracle, parse_deck
from mana import OPPONENTS, basic_type_of, build_card, matches_types, pay, reduction

METRICS_PATH = ROOT / "deck-metrics.jsonl"
RULES_PATH = ROOT / "bracket_rules.json"
MAX_TURN = 12
START_LIFE = 40
COMMANDER_DAMAGE = 21
DEAD_TURN = 6
MODES = ("normal", "commander_removed", "wipe")
WIPE_TURN = 5


@dataclass(eq=False)
class Perm:
    card: object
    ready: int  # first turn it can tap or attack
    token: bool = False
    power: int = 0
    on_commander: bool = False


@dataclass
class Game:
    library: list
    hand: list = field(default_factory=list)
    command: list = field(default_factory=list)  # a partner commander not yet cast
    graveyard: list = field(default_factory=list)
    battlefield: list = field(default_factory=list)
    commander_out: bool = False
    commander_casts: int = 0
    life: list = field(default_factory=lambda: [START_LIFE] * OPPONENTS)
    commander_damage: list = field(default_factory=lambda: [0] * OPPONENTS)
    lost: list = field(default_factory=lambda: [0] * OPPONENTS)
    spells: int = 0
    pool: list = field(default_factory=list)
    turn: int = 0
    result: dict = field(default_factory=dict)


class Sim:
    def __init__(self, deck, oracle, tagger, plan):
        self.identity = [
            c for c in "WUBRG" if any(c in (oracle[n].get("color_identity") or []) for n in deck.commanders)
        ]
        self.commander = build_card(oracle[deck.commander], tagger.tags(deck.commander), self.identity)
        self.partners = [build_card(oracle[n], tagger.tags(n), self.identity) for n in deck.commanders[1:]]
        self.cards = []
        for qty, name in deck.main:
            info = build_card(oracle[name], tagger.tags(name), self.identity)
            override = plan.get("effects", {}).get(name, {})
            if "draw" in override:
                info.draws = override["draw"]
            if "discard" in override:
                info.discards = override["discard"]
            self.cards.extend(info for _ in range(qty))
        self.plan = plan
        self.goals = plan.get("goals", [])
        self.triggers = plan.get("triggers", [])
        self.keep_cards = set(plan.get("keep_cards", []))
        self.pieces = set()
        for goal in self.goals:
            for group in goal.get("any_of", []):
                self.pieces.update(group)
            self.pieces.update(goal.get("cards", []))
        self.no_max_hand = any("no maximum hand size" in c.text for c in self.cards)
        self.interaction = plan.get("interaction", "hold")

    # ---------- opening hand ----------

    def early_play(self, hand):
        lands = [c for c in hand if c.is_land]
        colors = set().union(*(set(u) for c in lands for u in c.units)) if lands else set()
        for card in hand:
            if card.is_land or card.held:
                continue
            if card.name in self.keep_cards:
                return True
            if card.mv <= 3 and all(pip & colors for pip in card.pips):
                return True
        return False

    def keepable(self, hand):
        lands = sum(1 for c in hand if c.is_land)
        return 2 <= lands <= 5 and self.early_play(hand)

    def mulligan(self, g, rng):
        """London mulligan with the free first mulligan. Returns mulligans taken."""
        for taken in range(4):
            rng.shuffle(g.library)
            hand = [g.library.pop() for _ in range(7)]
            if self.keepable(hand) or taken == 3:
                bottom = max(0, taken - 1)
                for _ in range(bottom):
                    card = self.worst(hand, len([c for c in hand if c.is_land]) > 3)
                    hand.remove(card)
                    g.library.insert(0, card)
                g.hand = hand
                return taken
            g.library.extend(hand)
        return 3

    def worst(self, hand, too_many_lands):
        lands = [c for c in hand if c.is_land]
        if too_many_lands and lands:
            return lands[0]
        spells = [c for c in hand if not c.is_land]
        return max(spells, key=lambda c: c.mv) if spells else hand[0]

    # ---------- helpers ----------

    def on_field(self, g, name):
        if name == self.commander.name and g.commander_out:
            return True
        return any(p.card.name == name and not p.token for p in g.battlefield)

    def lands(self, g):
        return [p for p in g.battlefield if p.card.is_land]

    def draw(self, g, n):
        for _ in range(n):
            if g.library:
                g.hand.append(g.library.pop())

    def discard(self, g, n):
        for _ in range(min(n, len(g.hand))):
            card = self.worst(g.hand, len(self.lands(g)) >= 5)
            g.hand.remove(card)
            g.graveyard.append(card)

    def drain(self, g, n):
        for i in range(OPPONENTS):
            if g.life[i] > 0:
                g.life[i] -= n
                g.lost[i] += n
        self.check_deaths(g)

    def check_deaths(self, g):
        dead = sum(1 for i in range(OPPONENTS) if g.life[i] <= 0 or g.commander_damage[i] >= COMMANDER_DAMAGE)
        if dead and "one_dead" not in g.result:
            g.result["one_dead"] = g.turn
        if dead == OPPONENTS and "table_dead" not in g.result:
            g.result["table_dead"] = g.turn

    def untapped_on_entry(self, g, card):
        kind = card.enters_tapped
        if kind == "no":
            return True
        if kind == "reveal":
            return any(c is not card and any(t in c.type_line for t in card.reveal_types) for c in g.hand)
        if kind == "check":
            return any(any(t in p.card.type_line for t in card.reveal_types) for p in self.lands(g))
        if kind == "two_basics":
            return sum(1 for p in self.lands(g) if "Basic" in p.card.type_line) >= 2
        if kind == "fast":
            return len(self.lands(g)) <= 2
        if kind == "slow":
            return len(self.lands(g)) >= 2
        return False

    def colors_on_field(self, g):
        colors = set()
        for p in g.battlefield:
            for unit in p.card.units:
                colors |= unit
        return colors

    # ---------- costs ----------

    def cost(self, g, card, commander=False):
        generic = card.generic
        for p in g.battlefield:
            for reducer in p.card.reducers:
                generic -= reduction(card, reducer, g.spells)
            if g.spells == 1:
                generic -= p.card.second_spell_reduction
        if card.delve:
            generic -= min(len(g.graveyard), max(generic, 0))
        if commander:
            generic += 2 * g.commander_casts
        return max(generic, 0), card.pips, card.phyrexian

    def castable(self, g, card, pool, commander=False):
        if card.is_aura and not any(p.card.is_creature for p in g.battlefield) and not g.commander_out:
            return None
        generic, pips, phyrexian = self.cost(g, card, commander)
        left = pay(pool, generic, pips, phyrexian)
        if left is None:
            return None
        if card.drain_x:
            alive = [life for life in g.life if life > 0]
            x = len(left)
            if not alive or (x < 6 and x < min(alive)):
                return None
        return left

    # ---------- turn structure ----------

    def play_land(self, g):
        lands = [c for c in g.hand if c.is_land]
        if not lands:
            return
        have = self.colors_on_field(g)
        need_now = any(
            not c.is_land and not c.held and c.mv == len(g.pool) + 1 for c in g.hand
        ) or (not g.commander_out and self.commander.mv + 2 * g.commander_casts == len(g.pool) + 1)

        def score(card):
            new = len(set().union(*card.units) - have) if card.units else (1 if card.fetch else 0)
            untapped = self.untapped_on_entry(g, card) and not card.fetch_tapped
            return (new, untapped if need_now else not untapped, len(card.units))

        land = max(lands, key=score)
        g.hand.remove(land)
        if land.fetch:
            g.graveyard.append(land)
            target = self.fetch_land(g, land.fetch)
            if target:
                untapped = not land.fetch_tapped
                g.battlefield.append(Perm(target, g.turn if untapped else g.turn + 1))
                if untapped:
                    g.pool.extend(target.units)
            return
        untapped = self.untapped_on_entry(g, land)
        g.battlefield.append(Perm(land, g.turn if untapped else g.turn + 1))
        if untapped:
            g.pool.extend(land.units)

    def fetch_land(self, g, types):
        have = self.colors_on_field(g)
        if types == ("basic",):
            options = [c for c in g.library if c.is_land and "Basic" in c.type_line]
        else:
            options = [c for c in g.library if c.is_land and any(t in c.type_line for t in types)]
        if not options:
            return None
        best = max(options, key=lambda c: len(basic_type_of(c) - have))
        g.library.remove(best)
        random.Random(len(g.library)).shuffle(g.library)
        return best

    def priority(self, card, is_commander):
        if is_commander:
            tier = 1
        elif (card.units or card.land_ramp != (0, 0)) and self.turn_now <= 6:
            tier = 0
        elif card.name in self.pieces:
            tier = 2
        elif card.tutor or card.reducers or card.second_spell_reduction:
            tier = 3
        else:
            tier = 4
        return (tier, -card.mv)

    def main_phase(self, g):
        while True:
            options = []
            for card in g.hand:
                if card.is_land or card.held:
                    continue
                left = self.castable(g, card, g.pool)
                if left is None:
                    continue
                if card.ritual and len(left) + len(card.ritual) <= len(g.pool):
                    continue
                options.append((self.priority(card, False), card, left, False))
            if not g.commander_out:
                left = self.castable(g, self.commander, g.pool, commander=True)
                if left is not None:
                    options.append((self.priority(self.commander, True), self.commander, left, True))
            for card in g.command:
                left = self.castable(g, card, g.pool)
                if left is not None:
                    options.append((self.priority(card, True), card, left, "partner"))
            if not options:
                return
            _, card, left, is_commander = min(options, key=lambda o: o[0])
            if is_commander == "partner":
                g.command.remove(card)
                is_commander = False
            elif not is_commander:
                g.hand.remove(card)
            g.pool = left
            self.cast(g, card, is_commander)

    def spend_on_interaction(self, g):
        """Cast one held interaction spell with leftover mana, as if a target showed up."""
        options = []
        for card in g.hand:
            if not card.held or (card.has_x and not card.drain_x):
                continue
            left = self.castable(g, card, g.pool)
            if left is not None:
                options.append((card, left))
        if options:
            card, left = max(options, key=lambda o: o[0].mv)
            g.hand.remove(card)
            g.pool = left
            self.cast(g, card, False)

    def cast(self, g, card, is_commander):
        g.spells += 1
        if card.delve:
            g.graveyard = g.graveyard[min(len(g.graveyard), card.generic):]
        self.cast_triggers(g, card)
        if is_commander:
            g.commander_out = True
            g.commander_casts += 1
            g.result.setdefault("commander_turn", g.turn)
            g.result["commander_resolved"] = g.turn
        elif card.is_permanent:
            ready = g.turn + 1 if card.is_creature or not self.untapped_on_entry(g, card) else g.turn
            g.battlefield.append(Perm(card, ready, power=card.power, on_commander=card.is_aura and g.commander_out))
            if ready == g.turn:
                g.pool.extend(card.units)
        if card.ritual:
            g.pool.extend(card.ritual)
        if card.drain_x:
            x = len(g.pool)
            g.pool = []
            self.drain(g, x)
        self.draw(g, card.draws)
        self.discard(g, card.discards)
        if card.tutor:
            self.tutor(g, *card.tutor)
        if card.partner:
            partner = next((c for c in g.library if c.name == card.partner), None)
            if partner:
                g.library.remove(partner)
                g.hand.append(partner)
        to_field, to_hand = card.land_ramp
        for _ in range(to_field):
            target = self.fetch_land(g, ("basic",))
            if target:
                g.battlefield.append(Perm(target, g.turn + 1))
        for _ in range(to_hand):
            target = self.fetch_land(g, ("basic",))
            if target:
                g.hand.append(target)
        if not card.is_permanent and not is_commander:
            g.graveyard.append(card)
        self.check_goals(g)

    def tutor(self, g, types, destination):
        options = [c for c in g.library if matches_types(c, types)]
        if not options:
            return
        held = {c.name for c in g.hand} | {p.card.name for p in g.battlefield}
        missing = [c for c in options if c.name in self.pieces and c.name not in held]
        if missing:
            pick = missing[0]
        else:
            reach = len(self.lands(g)) + 2
            spells = [c for c in options if not c.is_land and not c.held and c.mv <= reach]
            pick = max(spells, key=lambda c: c.mv) if spells else options[0]
        g.library.remove(pick)
        if destination == "top":
            g.library.append(pick)
        else:
            g.hand.append(pick)

    def fire(self, g, trigger, times=1):
        if "drain" in trigger:
            for _ in range(times):
                self.drain(g, trigger["drain"])
        if "draw" in trigger:
            self.draw(g, trigger["draw"] * times)
        for _ in range(trigger.get("tokens", 0) * times):
            g.battlefield.append(Perm(self.commander, g.turn + 1, token=True, power=trigger.get("power", 1)))

    def sources(self, g, name):
        count = sum(1 for p in g.battlefield if p.card.name == name and not p.token)
        if name == self.commander.name and g.commander_out:
            count += 1
        return count

    def cast_triggers(self, g, card):
        for trigger in self.triggers:
            event = trigger["on"]
            if event == "end_step":
                continue
            if event == "noncreature_spell" and card.is_creature:
                continue
            if event == "instant_sorcery" and not (card.is_instant or card.is_sorcery):
                continue
            if event == "second_spell" and g.spells != 2:
                continue
            if card.mv < trigger.get("min_mv", 0):
                continue
            if "requires" in trigger and not self.on_field(g, trigger["requires"]):
                continue
            times = self.sources(g, trigger["card"])
            if times:
                self.fire(g, trigger, times)

    def end_step(self, g):
        for trigger in self.triggers:
            if trigger["on"] != "end_step" or not self.sources(g, trigger["card"]):
                continue
            hit = sum(1 for lost in g.lost if lost >= trigger.get("min_drain", 0))
            if hit:
                self.fire(g, trigger, hit if trigger.get("per_opponent") else 1)

    def combat(self, g):
        for p in g.battlefield:
            if p.card.is_creature or p.token:
                if p.ready <= g.turn and p.power > 0:
                    self.hit(g, p.power, commander=False)
        if g.commander_out and g.result.get("commander_resolved", g.turn) < g.turn and self.commander.power:
            self.hit(g, self.commander.power, commander=True)
        self.check_deaths(g)

    def hit(self, g, amount, commander):
        for i in range(OPPONENTS):
            if g.life[i] > 0 and g.commander_damage[i] < COMMANDER_DAMAGE:
                g.life[i] -= amount
                g.lost[i] += amount
                if commander:
                    g.commander_damage[i] += amount
                return

    def check_goals(self, g):
        for goal in self.goals:
            name = goal["name"]
            if name in g.result.get("goals", {}):
                continue
            reached = False
            if goal["type"] == "combo":
                reached = any(all(self.on_field(g, n) for n in group) for group in goal["any_of"])
                if reached and goal.get("wins"):
                    g.result.setdefault("combo_win", g.turn)
            elif goal["type"] == "engine":
                count = sum(1 for n in goal.get("cards", []) if self.on_field(g, n))
                reached = (not goal.get("commander") or g.commander_out) and count >= goal.get("count", 0)
            if reached:
                g.result.setdefault("goals", {})[name] = g.turn

    def remove_commander(self, g):
        g.commander_out = False
        auras = [p for p in g.battlefield if p.on_commander]
        for p in auras:
            g.battlefield.remove(p)
            g.graveyard.append(p.card)

    def wipe(self, g):
        if g.commander_out:
            self.remove_commander(g)
        for p in list(g.battlefield):
            if p.card.is_creature or p.token or p.card.is_aura:
                g.battlefield.remove(p)
                if not p.token:
                    g.graveyard.append(p.card)

    # ---------- one game ----------

    def play(self, seed, mode):
        rng = random.Random(seed)
        g = Game(library=list(self.cards), command=list(self.partners))
        g.result = {"mulligans": self.mulligan(g, rng), "lands": {}, "mana": {}, "missing": {}, "dead": []}
        removed = False
        for turn in range(1, MAX_TURN + 1):
            g.turn = self.turn_now = turn
            g.spells = 0
            g.lost = [0] * OPPONENTS
            if turn > 1:
                self.draw(g, 1)
            g.pool = [u for p in g.battlefield if p.ready <= turn for u in p.card.units]
            self.play_land(g)
            g.result["mana"][turn] = len(g.pool)
            g.result["missing"][turn] = bool(set(self.identity) - self.colors_on_field(g))
            snapshot = list(g.pool)
            self.main_phase(g)
            if self.interaction == "one_per_turn":
                self.spend_on_interaction(g)
            self.combat(g)
            self.end_step(g)
            self.check_goals(g)
            if turn == DEAD_TURN:
                g.result["dead"] = [
                    c.name for c in g.hand
                    if not c.is_land and not c.held and not c.drain_x and self.castable(g, c, snapshot) is None
                ]
            if mode == "commander_removed" and g.commander_out and not removed:
                self.remove_commander(g)
                removed = True
            if mode == "wipe" and turn == WIPE_TURN:
                self.wipe(g)
            if not self.no_max_hand and len(g.hand) > 7:
                self.discard(g, len(g.hand) - 7)
            g.result["lands"][turn] = len(self.lands(g))
            if "table_dead" in g.result:
                break
        if "combo_win" in g.result:
            g.result["win"] = min(g.result["combo_win"], g.result.get("table_dead", MAX_TURN + 1))
        elif "table_dead" in g.result:
            g.result["win"] = g.result["table_dead"]
        return g.result


# ---------- statistics and report ----------

def turn_stats(values, total):
    """values: turns reached (None = not by MAX_TURN). Returns (rate, median, worst 10%)."""
    turns = sorted(v if v is not None else MAX_TURN + 1 for v in values)
    if not turns:
        return 0, None, None
    reached = sum(1 for v in values if v is not None) / total
    median = turns[len(turns) // 2]
    worst = turns[min(len(turns) - 1, int(len(turns) * 0.9))]
    return reached, median, worst


def fmt_turn(value):
    if value is None:
        return "n/a"
    return f">{MAX_TURN}" if value > MAX_TURN else str(value)


def pct(value):
    return f"{value * 100:.0f}%"


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path)
    parser.add_argument("--seed", type=int, default=20261216)
    parser.add_argument("--runs", type=int, default=2000)
    parser.add_argument("--stress-runs", type=int, default=500)
    parser.add_argument("--hands", type=int, default=5000)
    parser.add_argument("--interaction", choices=("hold", "one_per_turn"), help="override the plan's setting")
    args = parser.parse_args(argv)

    oracle = load_oracle()
    deck = parse_deck(args.deck, oracle)
    tagger = Tagger(oracle)
    folder = args.deck.parent
    plan_path = folder / f"{folder.name}-plan.json"
    plan = json.loads(plan_path.read_text(encoding="utf-8")) if plan_path.exists() else {}
    rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    sim = Sim(deck, oracle, tagger, plan)
    if args.interaction:
        sim.interaction = args.interaction

    hand_rng = random.Random(args.seed - 1)
    keeps = 0
    for _ in range(args.hands):
        hand = hand_rng.sample(sim.cards, 7)
        keeps += sim.keepable(hand)

    results = {}
    for mode in MODES:
        runs = args.runs if mode == "normal" else args.stress_runs
        print(f"{mode}: {runs} games")
        results[mode] = [sim.play(args.seed + i, mode) for i in range(runs)]

    normal = results["normal"]
    n = len(normal)
    goal_names = [goal["name"] for goal in sim.goals if goal["type"] != "damage"]

    def goal_values(games, name):
        return [g.get("goals", {}).get(name) for g in games]

    land_rate = {t: sum(1 for g in normal if g["lands"].get(t, 0) >= t) / n for t in range(1, 5)}
    missing = {t: sum(1 for g in normal if g["missing"].get(t)) / n for t in (3, 5)}
    mana = {t: statistics.mean(g["mana"].get(t, 0) for g in normal) for t in (4, 6)}
    commander = turn_stats([g.get("commander_turn") for g in normal], n)
    win = turn_stats([g.get("win") for g in normal], n)
    mulligans = {k: sum(1 for g in normal if g["mulligans"] == k) / n for k in range(4)}
    dead_counts = {}
    for g in normal:
        for name in g["dead"]:
            dead_counts[name] = dead_counts.get(name, 0) + 1
    dead_avg = statistics.mean(len(g["dead"]) for g in normal)

    today = date.today().isoformat()
    version = re.search(r"-v(\d+)$", folder.name)
    setup = {b["bracket"]: b for b in rules["brackets"]}
    lines = [
        f"# Goldfish: {deck.title}",
        "",
        f"Generated {today} by `scripts/goldfish.py` from [{args.deck.name}]({args.deck.name})"
        + (f" with plan [{plan_path.name}]({plan_path.name})." if plan else " (no plan file)."),
        f"Seed {args.seed}: {args.runs:,} normal games, {args.stress_runs:,} per stress mode, "
        f"{args.hands:,} opening hands. On the play, three opponents who do nothing, up to turn {MAX_TURN}.",
        "",
        "Interaction: " + (
            "held, never cast (no targets in a goldfish)." if sim.interaction == "hold"
            else "one held interaction spell per turn cycle, cast with leftover mana as if a target showed up "
            "(its triggers fire; its effect on opponents is ignored)."
        ),
        "",
        "## Summary",
        "",
        "| Metric | Result |",
        "| --- | --- |",
        f"| Opening 7 is a keep | {pct(keeps / args.hands)} |",
        f"| Mulligans taken (0 / 1 free / 2 / 3) | {' / '.join(pct(mulligans[k]) for k in range(4))} |",
        "| Land drops hit, turns 1 / 2 / 3 / 4 | " + " / ".join(pct(land_rate[t]) for t in range(1, 5)) + " |",
        f"| Missing a color, turn 3 / turn 5 | {pct(missing[3])} / {pct(missing[5])} |",
        f"| Mana available, turn 4 / turn 6 (average) | {mana[4]:.1f} / {mana[6]:.1f} |",
        f"| Commander cast turn (median, worst 10%) | {fmt_turn(commander[1])}, {fmt_turn(commander[2])} "
        f"(cast by turn {MAX_TURN} in {pct(commander[0])}) |",
        f"| Dead cards in hand at turn {DEAD_TURN} (average) | {dead_avg:.2f} |",
    ]
    for name in goal_names:
        rate, median, worst = turn_stats(goal_values(normal, name), n)
        lines.append(f"| {name} online (median, worst 10%) | {fmt_turn(median)}, {fmt_turn(worst)} (reached in {pct(rate)}) |")
    one = turn_stats([g.get("one_dead") for g in normal], n)
    table = turn_stats([g.get("table_dead") for g in normal], n)
    lines += [
        f"| One opponent dead (median, worst 10%) | {fmt_turn(one[1])}, {fmt_turn(one[2])} (reached in {pct(one[0])}) |",
        f"| Win: table dead or winning combo (median, worst 10%) | {fmt_turn(win[1])}, {fmt_turn(win[2])} "
        f"(reached in {pct(win[0])}) |",
        "",
        "## Speed against the brackets",
        "",
        f"Wizards expects about {setup[3]['setup_turns']} turns of setup before losing in Bracket 3 "
        f"and about {setup[4]['setup_turns']} in Bracket 4. A goldfish has no opponents interacting, "
        "so real games run longer; treat this as a rough guide.",
        "",
        f"- Median goldfish win: turn {fmt_turn(win[1])}.",
    ]
    if win[1] and win[1] <= MAX_TURN:
        if win[1] <= setup[4]["setup_turns"]:
            verdict = "as fast as Bracket 4 or faster"
        elif win[1] <= setup[3]["setup_turns"]:
            verdict = "between Bracket 3 and Bracket 4 speed"
        else:
            verdict = "slower than Bracket 3 speed"
        lines.append(f"- That is {verdict}.")
    lines += [
        "",
        "## Stress modes",
        "",
        f"- **Commander removed:** the commander is removed at the end of the turn it first resolves.",
        f"- **Board wipe:** all creatures, tokens and auras on creatures die after turn {WIPE_TURN}.",
        "",
        "| Mode | Commander cast (median) | " + " | ".join(f"{g} (median)" for g in goal_names) + " | Win (median, reached) |",
        "| --- | --- | " + " | ".join("---" for _ in goal_names) + " | --- |",
    ]
    for mode in MODES:
        games = results[mode]
        cells = [fmt_turn(turn_stats(goal_values(games, name), len(games))[1]) for name in goal_names]
        mode_win = turn_stats([g.get("win") for g in games], len(games))
        mode_cmd = turn_stats([g.get("commander_turn") for g in games], len(games))
        lines.append(
            f"| {mode.replace('_', ' ')} | {fmt_turn(mode_cmd[1])} | " + " | ".join(cells)
            + f" | {fmt_turn(mode_win[1])}, {pct(mode_win[0])} |"
        )
    lines += [
        "",
        f"## Dead cards at turn {DEAD_TURN}",
        "",
        f"Cards still in hand at the end of turn {DEAD_TURN} that the available mana could not cast. "
        "Interaction held for targets does not count.",
        "",
        "| Card | Games |",
        "| --- | --- |",
    ]
    for name, count in sorted(dead_counts.items(), key=lambda kv: -kv[1])[:12]:
        lines.append(f"| {name} | {pct(count / n)} |")
    held = sorted({c.name for c in sim.cards if c.held})
    lines += [
        "",
        "## How cards are modeled",
        "",
        f"- **Held** (interaction, cast only in one-per-turn mode; other X spells never): {', '.join(held)}.",
        "- **Generic effects from oracle text:** lands and what they tap for, enters-tapped conditions, mana rocks "
        "and creatures, fetch lands, land ramp, one-shot draw, discard, tutors, Partner with, delve, rituals, "
        "cost reducers, X drain spells.",
        "- **From the plan file:** goals, repeated triggers (drain, draw, tokens) and effect overrides.",
        "- **Not modeled:** life totals for you, scry and surveil (they draw nothing), untap effects, "
        "graveyard casting, opponents' turns.",
    ]
    if sim.partners:
        lines.append(
            f"- **Partner:** {', '.join(p.name for p in sim.partners)} starts in the command zone and is cast like "
            "any other card; commander tax, commander damage and the stress modes apply only to "
            f"{sim.commander.name}."
        )
    if plan:
        lines += ["", "**Plan goals:**", ""]
        for goal in plan.get("goals", []):
            detail = goal.get("note", "")
            lines.append(f"- {goal['name']} ({goal['type']}){': ' + detail if detail else ''}")
    out_path = folder / f"{folder.name}-goldfish.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    metrics = {
        "deck": folder.parent.name,
        "version": int(version.group(1)) if version else None,
        "date": today,
        "layer": "goldfish",
        "seed": args.seed,
        "runs": args.runs,
        "interaction": sim.interaction,
        "keep_rate": round(keeps / args.hands, 3),
        "land_drops": {t: round(v, 3) for t, v in land_rate.items()},
        "missing_color": {t: round(v, 3) for t, v in missing.items()},
        "mana": {t: round(v, 2) for t, v in mana.items()},
        "commander_turn": {"median": commander[1], "worst10": commander[2]},
        "goals": {
            name: dict(zip(("rate", "median", "worst10"), turn_stats(goal_values(normal, name), n)))
            for name in goal_names
        },
        "win": {"rate": round(win[0], 3), "median": win[1], "worst10": win[2]},
        "dead_avg": round(dead_avg, 2),
    }
    with METRICS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(metrics) + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
