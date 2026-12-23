"""Build deck-dashboard.html: goldfish stats and swap proposals for every tracked deck.

Reads each tracked deck's -goldfish.md and -proposal.md (decks.json lists the decks),
the latest scorecard in deck-metrics.jsonl, and binder quantities from
ManaBox_Collection.csv. Writes one self-contained HTML file at the repo root.

    python3 scripts/build_dashboard.py [--output deck-dashboard.html]
"""
import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path


def sections(text):
    """Split markdown into {"## heading": body}; text before the first heading is "_head"."""
    out, name, buf = {}, "_head", []
    for line in text.splitlines():
        if line.startswith("## "):
            out[name] = "\n".join(buf)
            name, buf = line[3:].strip(), []
        else:
            buf.append(line)
    out[name] = "\n".join(buf)
    return out


def table(body):
    rows = [l for l in body.splitlines() if l.startswith("|")]
    if len(rows) < 2:
        return [], []
    split = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    return split(rows[0]), [split(r) for r in rows[2:]]


def paragraphs(body):
    return [p.strip() for p in body.split("\n\n") if p.strip() and not p.strip().startswith(("|", "```", "- "))]


def bullets(body):
    return [l[2:].strip() for l in body.splitlines() if l.startswith("- ")]


def code_block(body):
    m = re.search(r"```\n(.*?)```", body, re.S)
    return m.group(1).strip() if m else ""


def pct(s):
    return [int(x) for x in re.findall(r"(\d+)%", s)]


def turn(s):
    """'>12' means the goal was not reached by turn 12; keep it as 13 for charts."""
    s = s.strip()
    return 13 if s.startswith(">") else int(s)


def parse_goldfish(path):
    sec = sections(path.read_text())
    head = sec["_head"]
    summary = dict(table(sec["Summary"])[1])
    goals = []
    for metric, result in summary.items():
        m = re.match(r"(.+?) online \(median", metric)
        if m:
            med, worst = [turn(x) for x in result.split("(")[0].split(",")]
            goals.append({"name": m.group(1), "median": med, "worst10": worst, "rate": pct(result)[-1]})
    win = summary["Win: table dead or winning combo (median, worst 10%)"]
    opp = summary["One opponent dead (median, worst 10%)"]
    cmd = summary["Commander cast turn (median, worst 10%)"]
    stress_head, stress_rows = table(sec["Stress modes"])
    modeled = sec["How cards are modeled"]
    goal_desc = {}
    for b in bullets(modeled.split("**Plan goals:**")[-1]):
        m = re.match(r"(.+?) \((\w+)\)(?:: (.*))?", b)
        if m:
            goal_desc[m.group(1)] = {"kind": m.group(2), "text": m.group(3) or ""}
    for g in goals:
        g.update(goal_desc.get(g["name"], {}))
    mana = [float(x) for x in summary["Mana available, turn 4 / turn 6 (average)"].split("/")]
    return {
        "interaction": re.search(r"Interaction: (.*)", head).group(1),
        "runs": re.search(r"Seed \d+: (.*?)\.", head).group(1),
        "keep": pct(summary["Opening 7 is a keep"])[0],
        "mulligans": pct(summary["Mulligans taken (0 / 1 free / 2 / 3)"]),
        "land_drops": pct(summary["Land drops hit, turns 1 / 2 / 3 / 4"]),
        "missing_color": pct(summary["Missing a color, turn 3 / turn 5"]),
        "mana": mana,
        "commander": {"median": turn(cmd.split(",")[0]), "worst10": turn(cmd.split(",")[1].split("(")[0]), "text": cmd},
        "dead_avg": float(summary["Dead cards in hand at turn 6 (average)"]),
        "goals": goals,
        "one_dead": {"median": turn(opp.split(",")[0]), "rate": pct(opp)[-1], "text": opp},
        "win": {"median": turn(win.split(",")[0]), "worst10": turn(win.split(",")[1].split("(")[0]), "rate": pct(win)[-1], "text": win},
        "stress": {"head": stress_head, "rows": stress_rows},
        "dead_cards": table(sec["Dead cards at turn 6"])[1],
    }


def delta(text, label):
    m = re.search(label + r" ([+-][\d.]+) turns \(standard error ([\d.]+), ([\w ]+)\)", text)
    return {"turns": float(m.group(1)), "se": float(m.group(2)), "verdict": m.group(3)}


def swap_rows(body):
    out = []
    for o, i, src, why in table(body)[1]:
        m = re.search(r"Win turn ([+-][\d.]+) \(([\w ]+)\)", why)
        price = re.match(r"buy \$([\d.]+)", src)
        out.append({"out": o, "in": i, "source": src, "buy": float(price.group(1)) if price else None,
                    "win": float(m.group(1)) if m else None, "verdict": m.group(2) if m else "", "why": why})
    return out


def parse_proposal(path):
    sec = sections(path.read_text())
    worth = paragraphs(sec["Is buying worth it?"])
    first = worth[0]
    cost = re.search(r"for \$([\d.]+) \((\d+) cards?\)", first)
    vs_binder = re.search(r"win turn ([+-][\d.]+) \(standard error ([\d.]+), ([\w ]+)\)", first)
    ba_body, roles_body = sec["Before and after"].split("**Roles**")
    ba_head, ba_rows = table(ba_body)
    cuts = sec["Cut candidates"]
    short = re.search(r"Short roles.*", cuts)
    tested_head, tested_rows = table(sec["Every swap tested"])
    return {
        "worth": worth,
        "cost": float(cost.group(1)) if cost else 0.0,
        "buy_count": int(cost.group(2)) if cost else 0,
        "buy_vs_binder": {"turns": float(vs_binder.group(1)), "se": float(vs_binder.group(2)), "verdict": vs_binder.group(3)},
        "binder_delta": delta(first, "binder only"),
        "buying_delta": delta(first, "with buying"),
        "binder": swap_rows(sec["Binder-only swaps"]),
        "buying": swap_rows(sec["Swaps with buying"]),
        "before_after": {"head": ba_head, "rows": ba_rows},
        "roles": {"head": table(roles_body)[0], "rows": table(roles_body)[1]},
        "tested": {"head": tested_head, "rows": tested_rows},
        "cuts": bullets(cuts),
        "short_roles": short.group(0) if short else "",
        "import_binder": code_block(sec["Import list: binder only"]),
        "import_buying": code_block(sec["Import list: with buying"]),
        "edhrec": re.search(r"EDHREC: (.*?)\.\n", sec["_head"] + "\n").group(1),
    }


def latest_scorecards(path):
    out = {}
    for line in path.read_text().splitlines():
        d = json.loads(line)
        if d["layer"] == "scorecard":
            out[d["deck"]] = d
    return out


def binder_quantities(path):
    qty = defaultdict(lambda: defaultdict(int))
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            if row["Binder Type"] == "binder":
                qty[row["Name"]][row["Binder Name"]] += int(row["Quantity"])
    return qty


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="deck-dashboard.html")
    args = ap.parse_args()

    root = Path(".")
    scorecards = latest_scorecards(root / "deck-metrics.jsonl")
    qty = binder_quantities(root / "ManaBox_Collection.csv")
    decks = []
    for binder, info in json.loads((root / "decks.json").read_text()).items():
        if binder.startswith("_") or info["kind"] != "tracked":
            continue
        deck_file = root / info["deck"]
        folder = deck_file.parent
        goldfish = next(folder.glob("*-goldfish.md"))
        proposal = next(folder.glob("*-proposal.md"))
        title = deck_file.read_text().splitlines()[0].lstrip("# ").strip()
        commander = re.search(r"## Commander\s+\*\*(.+?)\*\*", deck_file.read_text()).group(1)
        key = folder.parent.name
        decks.append({
            "key": key,
            "title": re.sub(r"\s+EDH Deck\s*[—-]\s*", " · ", title),
            "commander": commander,
            "sleeves": binder,
            "folder": str(folder),
            "goldfish": parse_goldfish(goldfish),
            "proposal": parse_proposal(proposal),
            "scorecard": scorecards.get(key),
        })

    wanted = {s["in"] for d in decks for pkg in ("binder", "buying") for s in d["proposal"][pkg] if s["buy"] is None}
    data = {
        "generated": date.today().isoformat(),
        "decks": decks,
        "binder_qty": {name: dict(qty[name]) for name in sorted(wanted)},
    }
    template = (Path(__file__).parent / "dashboard_template.html").read_text()
    html = template.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    Path(args.output).write_text(html)
    print(f"Wrote {args.output} ({len(decks)} decks)")


if __name__ == "__main__":
    main()
