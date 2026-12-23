"""Build deck-evaluation-report.html: the evaluation work so far and, per deck, the current list
against the binder-only and with-buying swap packages.

Reads the same reports as build_dashboard.py (each tracked deck's -goldfish.md and -proposal.md,
decks.json) plus the plan file's "Not modeled" note. The page layout and the written story live in
report_template.html; fonts in assets/fonts are inlined so the file opens offline.

    python3 scripts/build_report.py [--output deck-evaluation-report.html]
"""
import argparse
import base64
import csv
import json
import re
from datetime import date
from html import escape
from pathlib import Path

from build_dashboard import parse_goldfish, parse_proposal

FONTS = [
    ("Barlow Condensed", 500, "normal", "barlow-condensed-500-latin.woff2"),
    ("Barlow Condensed", 600, "normal", "barlow-condensed-600-latin.woff2"),
    ("Barlow Condensed", 700, "normal", "barlow-condensed-700-latin.woff2"),
    ("Barlow Condensed", 800, "normal", "barlow-condensed-800-latin.woff2"),
    ("Source Serif 4", "200 900", "normal", "source-serif-4-latin.woff2"),
    ("Source Serif 4", "200 900", "italic", "source-serif-4-italic-latin.woff2"),
]
# Binder cards in packages the proposals don't know about (the Aang Moonmist test in report_template.html)
EXTRA_PULLS = [("aang-master-of-elements", "Redirect Lightning", "Barrels of Blasting Jelly", "Moonmist test")]
PACKAGES = [("now", "Current"), ("binder", "Binder only"), ("buying", "Binder + buy")]


def font_faces(root):
    out = []
    for family, weight, style, name in FONTS:
        data = base64.b64encode((root / "assets/fonts" / name).read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};"
                   f"font-display:swap;src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "\n".join(out)


def money(x):
    return f"${x:,.2f}"


def plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def turn_rate(cell):
    """'11 (67%)' or '>12 (49%)' -> ('11', 67)."""
    m = re.match(r"(>?\d+) \((\d+)%\)", cell)
    return m.group(1), int(m.group(2))


def saved(x):
    """Turn change (negative is faster) as turns saved: positive is faster, a minus sign marks slower."""
    return "0.00" if abs(x) < 0.005 else f"{-x:.2f}".replace("-", "\u2212")


def load_decks(root):
    decks = []
    for binder, info in json.loads((root / "decks.json").read_text()).items():
        if binder.startswith("_") or info["kind"] != "tracked":
            continue
        deck_file = root / info["deck"]
        folder = deck_file.parent
        text = deck_file.read_text()
        title = text.splitlines()[0].lstrip("# ")
        plan = next(folder.glob("*-plan.json"), None)
        comment = json.loads(plan.read_text()).get("_comment", "") if plan else ""
        not_modeled = re.search(r"Not modeled: (.*?)(?:\.\s|\.$)", comment)
        p = parse_proposal(next(folder.glob("*-proposal.md")))
        g = parse_goldfish(next(folder.glob("*-goldfish.md")))
        rows = {r[0]: r[1:] for r in p["before_after"]["rows"]}
        win = [turn_rate(c) for c in rows["Win (median, reached by turn 12)"]]
        avg = [float(c) for c in rows["Average win turn (no win counts as 13)"]]
        removed = [turn_rate(c) for c in rows["Win, commander removed (median, reached)"]]
        wipe = [turn_rate(c) for c in rows["Win, wipe (median, reached)"]]
        rows["Rules bracket"] = [re.sub(r"\b1 (Game Changer|two-card combo)s", r"1 \1", c) for c in rows["Rules bracket"]]
        brackets = [c.split(" (")[0] for c in rows["Rules bracket"]]
        buy = p["buy_vs_binder"]
        decks.append({
            "key": folder.parent.name,
            "name": title.split(" EDH Deck")[0].split(",")[0],
            "version": re.search(r"v(\d+)$", folder.name).group(1),
            "commander": re.search(r"## Commander\s+\*\*(.+?)\*\*", text).group(1),
            "sleeves": binder,
            "deck_file": str(deck_file),
            "proposal_file": str(next(folder.glob("*-proposal.md"))),
            "p": p, "g": g, "rows": p["before_after"]["rows"],
            "win": win, "avg": avg, "removed": removed, "wipe": wipe, "brackets": brackets,
            "bracket_detail": rows["Rules bracket"],
            "buy_better": buy["verdict"] == "faster",
            "not_modeled": not_modeled.group(1) if not_modeled else "",
        })
    decks.sort(key=lambda d: max(d["win"][1][1], d["win"][2][1]) - d["win"][0][1], reverse=True)
    for post, d in enumerate(decks, 1):
        d["post"] = post
    return decks


def verdict(d):
    p = d["p"]
    if d["buy_better"]:
        gap = -p["buy_vs_binder"]["turns"]
        how = "barely faster" if gap < 0.05 else "faster"
        return (f"Buy the {plural(p['buy_count'], 'card')}" if p["buy_count"] > 1 else "Buy the card",
                f"{how.capitalize()} than binder only ({gap:.2f} turns), for {money(p['cost'])}", "buying")
    return "Binder swaps only", "Buying is no faster", "binder"


def package_notes(d, full):
    p = d["p"]
    bought = [s["in"] for s in p["buying"] if s["buy"] is not None]
    last = ", ".join(bought) if full else plural(len(bought), "bought card")
    return ["sleeved now", plural(len(p["binder"]), "free swap"), last if bought else "no bought cards"]


def run_lines(d, full=False):
    pick = verdict(d)[2]
    notes = package_notes(d, full)
    costs = ["$0", "$0", money(d["p"]["cost"])]
    head = ("<tr><th scope='col'>Package</th><th scope='col' class='n'>Avg win turn</th>"
            "<th scope='col' class='n'>Turns saved</th><th scope='col' class='n'>Won by T12</th>")
    if full:
        head += ("<th scope='col' class='n'>Win median</th><th scope='col' class='n'>Cmdr removed</th>"
                 "<th scope='col' class='n'>Wipe</th><th scope='col' class='n'>Bracket</th>")
    head += "<th scope='col' class='n'>Cost</th><th scope='col'>Note</th></tr>"
    body = []
    for i, (key, label) in enumerate(PACKAGES):
        cls = " class='pick'" if key == pick else ""
        gain = "" if i == 0 else saved(d["avg"][i] - d["avg"][0])
        cells = [f"<th scope='row'><span class='mark'></span>{label}</th>",
                 f"<td class='n'>{d['avg'][i]:.2f}</td>", f"<td class='n gain'>{gain}</td>",
                 f"<td class='n'>{d['win'][i][1]}%</td>"]
        if full:
            cells += [f"<td class='n'>{d['win'][i][0]}</td>", f"<td class='n'>{d['removed'][i][1]}%</td>",
                      f"<td class='n'>{d['wipe'][i][1]}%</td>", f"<td class='n'>{d['brackets'][i]}</td>"]
        cells += [f"<td class='n'>{costs[i]}</td>", f"<td class='note'>{escape(notes[i])}</td>"]
        body.append(f"<tr{cls}>{''.join(cells)}</tr>")
    return f"<table class='runs{' wide' if full else ''}'><thead>{head}</thead><tbody>{''.join(body)}</tbody></table>"


def entry_head(d, tag="h3", link=True):
    title, why, _ = verdict(d)
    name = escape(f"{d['name']} v{d['version']}")
    name = f"<a href='#{d['key']}'>{name}</a>" if link else name
    return (f"<header class='entry-head'><span class='cloth post-{d['post']}' aria-hidden='true'>{d['post']}</span>"
            f"<div class='who'><{tag}>{name}</{tag}><span>{escape(d['commander'])}</span></div>"
            f"<div class='call'><b>{escape(title)}</b><span>{escape(why)}</span></div></header>")


def verdicts(decks):
    return "".join(f"<section class='entry' aria-label='{escape(d['name'])}'>{entry_head(d)}{run_lines(d)}</section>"
                   for d in decks)


def lede(decks):
    top = decks[0]
    buy = [d["name"] for d in decks if d["buy_better"] and -d["p"]["buy_vs_binder"]["turns"] >= 0.05]
    pays = (f"Buying clearly pays only for {' and '.join(buy)}." if buy else "Buying is never clearly faster.")
    return escape(f"Five decks, each run three ways: as sleeved now, with free swaps from the binders, and with cheap "
                  f"singles bought as well. {top['name']} gains the most: {top['win'][0][1]}% to "
                  f"{max(top['win'][1][1], top['win'][2][1])}% of games won by turn 12. {pays}")


def glance(decks, total_tested):
    n = len(decks)
    avg = [round(sum(d["win"][i][1] for d in decks) / n) for i in range(3)]
    free = sum(len(d["p"]["binder"]) for d in decks)
    rec = [d for d in decks if d["buy_better"]]
    rec_cost = sum(d["p"]["cost"] for d in rec)
    all_cost = sum(d["p"]["cost"] for d in decks)
    names = ", ".join(d["name"] for d in rec) or "no deck"
    return (f"<p class='big'>{avg[0]} <span>→</span> {avg[1]}</p>"
            f"<p class='big-label'>games of 100 won by turn 12, averaged over {n} decks: now, then with the free swaps. "
            f"With binder + buy: <b>{avg[2]}</b>.</p>"
            f"<dl class='facts'><div><dt>{free}</dt><dd>free swaps, every card already in a binder</dd></div>"
            f"<div><dt>{money(rec_cost)}</dt><dd>to buy where it pays ({escape(names)}); {money(all_cost)} for everything proposed</dd></div>"
            f"<div><dt>{total_tested:,}</dt><dd>single swaps tested on the same shuffles</dd></div></dl>")


def swaps_table(d):
    p = d["p"]
    merged = {}
    for pkg in ("binder", "buying"):
        for s in p[pkg]:
            merged.setdefault((s["out"], s["in"]), dict(s, pkgs=set()))["pkgs"].add(pkg)
    rows = []
    for s in merged.values():
        edh = re.search(r"In: EDHREC (\d+)%", s["why"])
        move = re.match(r"Moves a slot from (.+?) \(.*?\) to (.+?) \(", s["why"])
        role = f"{move.group(1)} to {move.group(2)}" if move else s["why"].split(".")[0]
        marks = "".join(f"<td class='m'><span class='box{' on' if k in s['pkgs'] else ''}'>"
                        f"<span class='sr'>{'yes' if k in s['pkgs'] else 'no'}</span></span></td>" for k in ("binder", "buying"))
        win = "" if s["win"] is None else saved(s["win"])
        rows.append(f"<tr><td>{escape(s['out'])}</td><td class='in'>{escape(s['in'])}</td>"
                    f"<td class='src{' buy' if s['buy'] is not None else ''}'>{escape(s['source'])}</td>"
                    f"<td>{escape(role)}</td><td class='n'>{win}</td><td class='n'>{edh.group(1) + '%' if edh else ''}</td>{marks}</tr>")
    return ("<table class='swaps'><thead><tr><th scope='col'>Out</th><th scope='col'>In</th><th scope='col'>From</th>"
            "<th scope='col'>Role</th><th scope='col' class='n'>Saved alone</th><th scope='col' class='n'>EDHREC</th>"
            "<th scope='col' class='m'>Binder</th><th scope='col' class='m'>+ Buy</th></tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table>")


def measures(d):
    skip = {"Win (median, reached by turn 12)", "Average win turn (no win counts as 13)", "Cost",
            "Win, commander removed (median, reached)", "Win, wipe (median, reached)", "Rules bracket"}
    rows = "".join(f"<tr><th scope='row'>{escape(r[0])}</th>" + "".join(f"<td class='n'>{escape(c)}</td>" for c in r[1:]) + "</tr>"
                   for r in d["rows"] if r[0] not in skip)
    return ("<table class='measures'><thead><tr><th scope='col'>Measure</th><th scope='col' class='n'>Current</th>"
            f"<th scope='col' class='n'>Binder</th><th scope='col' class='n'>Buying</th></tr></thead><tbody>{rows}</tbody></table>")


def entries(decks):
    out = []
    for d in decks:
        p = d["p"]
        blind = (f"<p class='blind'>{escape(d['not_modeled'])}.</p>" if d["not_modeled"] else "")
        out.append(
            f"<article class='entry full' id='{d['key']}'>{entry_head(d, 'h3', link=False)}"
            f"<p class='meta'>Sleeved as {escape(d['sleeves'])} · rules bracket now {escape(d['bracket_detail'][0])} · "
            f"commander cast turn {d['g']['commander']['median']} at the median · "
            f"<a href='{escape(d['proposal_file'])}'>full proposal</a> · <a href='{escape(d['deck_file'])}'>deck file</a></p>"
            f"{run_lines(d, full=True)}"
            f"<h4>The swaps</h4><p class='hint'>A filled box means the swap is in that package. "
            f"Saved alone: turns saved when the swap is tested by itself (a minus sign means slower).</p>{swaps_table(d)}"
            f"<div class='split'><div><h4>Other measures</h4>{measures(d)}</div>"
            f"<div><h4>Not modeled</h4>{blind or '<p class=\'blind\'>Nothing noted in the plan file.</p>'}</div></div></article>")
    return "".join(out)


def package_list(decks, pkg):
    """Per deck: the swaps one package makes, where each card comes from, and its 100-card import list."""
    i = 1 if pkg == "binder" else 2
    out = []
    for d in decks:
        p = d["p"]
        swaps = p[pkg]
        cost = sum(s["buy"] for s in swaps if s["buy"] is not None)
        rows = "".join(
            f"<tr><td>{escape(s['out'])}</td><td class='in'>{escape(s['in'])}</td>"
            f"<td class='src{' buy' if s['buy'] is not None else ''}'>"
            f"{escape(money(s['buy']) if s['buy'] is not None else s['source'])}</td>"
            f"<td class='n'>{'' if s['win'] is None else saved(s['win'])}</td></tr>" for s in swaps)
        imp = f"imp-{d['key']}-{pkg}"
        out.append(
            f"<section class='deck' aria-label='{escape(d['name'])}'>"
            f"<header class='deck-head'><span class='cloth small post-{d['post']}' aria-hidden='true'>{d['post']}</span>"
            f"<h3><a href='#{d['key']}'>{escape(d['name'])} v{d['version']}</a></h3>"
            f"<span class='sum'>{plural(len(swaps), 'swap')} · {saved(d['avg'][i] - d['avg'][0])} turns saved · "
            f"{d['win'][0][1]}% → {d['win'][i][1]}% by T12 · {money(cost)}</span></header>"
            "<table class='swaps list'><thead><tr><th scope='col'>Out</th><th scope='col'>In</th>"
            "<th scope='col'>From</th><th scope='col' class='n'>Saved alone</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>"
            f"<details class='import'><summary>100-card import list</summary>"
            f"<button type='button' class='copy' data-copy='{imp}'>Copy 100 cards</button>"
            f"<pre id='{imp}'>{escape(p['import_' + pkg])}</pre></details></section>")
    return "".join(out)


def buy_list(decks):
    """Every single the binder + buy packages buy: a paste-ready list, then who wants each card."""
    cards = {}  # card -> [(deck, replaces, price, pays)]
    for d in decks:
        for s in d["p"]["buying"]:
            if s["buy"] is not None:
                cards.setdefault(s["in"], []).append((d, s["out"], s["buy"]))
    def block(pick, label, key):
        names = {c: sum(1 for u in uses if pick(u[0])) for c, uses in cards.items()}
        lines = "\n".join(f"{n} {c}" for c, n in sorted(names.items()) if n)
        total = sum(price for uses in cards.values() for d, _, price in uses if pick(d))
        count = sum(names.values())
        return (f"<div class='buyblock'><h3>{label} <span>{plural(count, 'card')} · {money(total)}</span></h3>"
                f"<button type='button' class='copy' data-copy='buy-{key}'>Copy list</button>"
                f"<pre id='buy-{key}'>{escape(lines)}</pre></div>")
    rows = "".join(
        f"<tr><td class='in'>{escape(c) if j == 0 else ''}</td><td>{escape(d['name'])}</td><td>{escape(out)}</td>"
        f"<td class='n'>{money(price)}</td><td>{'yes' if d['buy_better'] else 'no'}</td></tr>"
        for c, uses in sorted(cards.items()) for j, (d, out, price) in enumerate(uses))
    return (f"<div class='buys'>{block(lambda d: True, 'Everything in binder + buy', 'all')}"
            f"{block(lambda d: d['buy_better'], 'Only where buying is faster', 'pays')}</div>"
            "<table class='swaps buytable'><thead><tr><th scope='col'>Card</th><th scope='col'>For deck</th>"
            "<th scope='col'>Replaces</th><th scope='col' class='n'>Price</th><th scope='col'>Buying faster?</th></tr></thead>"
            f"<tbody>{rows}</tbody></table>")


def binder_rows(path):
    """Card name -> binder name -> printings held there, as (set, collector number, foil, quantity)."""
    rows = {}
    with path.open(newline="") as f:
        for r in csv.DictReader(f):
            if r["Binder Type"] == "binder":
                rows.setdefault(r["Name"], {}).setdefault(r["Binder Name"], []).append(
                    (r["Set code"], r["Collector number"], r["Foil"], int(r["Quantity"])))
    return rows


def pull_list(decks, root):
    """Every binder card a package uses, grouped by the binder it sits in."""
    stock = binder_rows(root / "ManaBox_Collection.csv")
    names = {d["key"]: d["name"] for d in decks}
    wants = {}  # (binder, card) -> [(deck, replaces, package)]
    for d in decks:
        for pkg, label in (("binder", "Binder only"), ("buying", "Binder + buy")):
            for sw in d["p"][pkg]:
                if sw["buy"] is None:
                    wants.setdefault((sw["source"], sw["in"]), {}).setdefault((d["name"], sw["out"]), []).append(label)
    for key, card, out, label in EXTRA_PULLS:
        for binder in stock.get(card, {}):
            wants.setdefault((binder, card), {}).setdefault((names[key], out), []).append(label)
            break
    by_binder = {}
    for (binder, card), uses in wants.items():
        by_binder.setdefault(binder, []).append((card, uses))
    out = []
    for binder in sorted(by_binder):
        rows = []
        for card, uses in sorted(by_binder[binder]):
            held = stock.get(card, {}).get(binder) or stock.get(card.split(" // ")[0], {}).get(binder, [])
            owned = sum(q for *_, q in held)
            prints = ", ".join(f"{s.upper()} #{n}{' foil' if f != 'normal' else ''}" for s, n, f, _ in held)
            needed = len({deck for deck, _ in uses})  # packages are alternatives: one copy per deck
            short = needed > owned
            elsewhere = [f"{b} ({sum(q for *_, q in h)})" for b, h in stock.get(card, {}).items() if b != binder]
            for i, ((deck, replaces), labels) in enumerate(uses.items()):
                first = i == 0
                rows.append(
                    f"<tr data-find='{escape((card + ' ' + deck + ' ' + replaces + ' ' + binder).lower())}'>"
                    f"<td class='in'>{escape(card) if first else ''}</td><td class='src'>{escape(prints) if first else ''}</td>"
                    f"<td>{escape(deck)}</td><td>{escape(replaces)}</td><td>{escape(' · '.join(labels))}</td>"
                    f"<td class='n{' short' if short and first else ''}'>{(str(owned) + (f' of {needed} needed' if short else '')) if first else ''}"
                    f"{('<br><span>also in ' + escape(', '.join(elsewhere)) + '</span>') if short and first and elsewhere else ''}</td></tr>")
        out.append(f"<div class='pull'><h3>{escape(binder)} <span>{plural(len(by_binder[binder]), 'card')}</span></h3>"
                   "<table class='swaps'><thead><tr><th scope='col'>Card</th><th scope='col'>Printing</th>"
                   "<th scope='col'>For deck</th><th scope='col'>Replaces</th><th scope='col'>Package</th>"
                   f"<th scope='col' class='n'>Owned here</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>")
    total = len({card for _, card in wants})
    return total, len(by_binder), "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="deck-evaluation-report.html")
    args = ap.parse_args()
    root = Path(".")
    decks = load_decks(root)
    tested = sum(len(d["p"]["tested"]["rows"]) for d in decks)
    pull_cards, pull_binders, pulls = pull_list(decks, root)
    seed = re.search(r"seed (\d+)", Path(decks[0]["proposal_file"]).read_text()).group(1)
    fill = {
        "FONTS": font_faces(root),
        "DATE": date.today().isoformat(),
        "SEED": seed,
        "RUNS": escape(decks[0]["g"]["runs"]),
        "LEDE": lede(decks),
        "VERDICTS": verdicts(decks),
        "GLANCE": glance(decks, tested),
        "ENTRIES": entries(decks),
        "BINDER_LIST": package_list(decks, "binder"),
        "BUYING_LIST": package_list(decks, "buying"),
        "BUY_LIST": buy_list(decks),
        "TESTED": f"{tested:,}",
        "PULLS": pulls,
        "PULL_COUNT": f"{plural(pull_cards, 'card')} from {plural(pull_binders, 'binder')}",
    }
    html = (Path(__file__).parent / "report_template.html").read_text()
    for k, v in fill.items():
        html = html.replace("{{" + k + "}}", v)
    Path(args.output).write_text(html)
    print(f"Wrote {args.output} ({len(decks)} decks)")


if __name__ == "__main__":
    main()
