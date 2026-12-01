#!/usr/bin/env python3
"""Build the canonical-product-tasks page and its Markdown twin from activities.json.

    python3 build.py                 # checks the data, writes index.html and activities.md
    python3 build.py --artifact F    # also writes the page as a head-less fragment to F

Checks (the build stops on any failure): every description and rationale is at most
300 characters, every band is 1-5, every cited source note exists in research/sources/,
and an activity marked as inference without sources says so in its rationale.
"""
import html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SRC = ROOT / "research" / "sources"
REPO = "https://github.com/dudgeon/product-agent-and-harness/blob/main/"
LIMIT = 300
EVIDENCE = {"first-party": "first-party", "independent": "independent",
            "vendor-claim": "vendor claim", "anecdote": "anecdote"}

d = json.loads((HERE / "activities.json").read_text())
bands = {b["n"]: b for b in d["bands"]}
stages = d["stages"]
acts = [a for s in stages for a in s["activities"]]
e = html.escape


def note(slug):
    p = SRC / f"{slug}.md"
    if not p.exists():
        sys.exit(f"missing source note: {slug}")
    t = p.read_text()
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)
    ev = re.search(r"^evidence:\s*(\S+)", t, re.M)
    title = title.group(1).replace('\\"', '"') if title else slug
    if len(title) > 78:
        title = title[:75].rsplit(" ", 1)[0] + "…"
    return title, EVIDENCE.get(ev.group(1) if ev else "", "unlabelled")


# ---- checks -----------------------------------------------------------------
errs = []
for a in acts:
    for k in ("desc", "why"):
        if len(a[k]) > LIMIT:
            errs.append(f"{a['id']} {k} is {len(a[k])} characters")
    if a["band"] not in bands:
        errs.append(f"{a['id']} band {a['band']}")
    if a["basis"] == "inference" and "inference" not in a["why"].lower():
        errs.append(f"{a['id']} is inference but the rationale does not say so")
    if a["basis"] != "inference" and not a["sources"]:
        errs.append(f"{a['id']} claims evidence but cites nothing")
    for bad in (" spec ", " specs ", "PRD"):
        if bad in f" {a['desc']} {a['why']} ":
            errs.append(f"{a['id']} uses '{bad.strip()}'")
if errs:
    sys.exit("\n".join(errs))
notes = {s: note(s) for a in acts for s in a["sources"]}
counts = {n: sum(a["band"] == n for a in acts) for n in bands}
BASIS = {"evidence": "Cited evidence", "mixed": "Evidence plus inference", "inference": "Inference"}

# ---- the staff: five lines, one per band; activities in order as notes ---------
STEP, PAD, GAP = 19, 16, 12
TOP, LINE = 76, 34
x = 150
cols, pos = [], {}
for s in stages:
    x0 = x
    x += PAD
    for a in s["activities"]:
        pos[a["id"]] = x
        x += STEP
    x += PAD - STEP + 8
    cols.append((s, x0, x))
    x += GAP
W = x + 8
yb = lambda n: TOP + (5 - n) * LINE          # band 5 at the top
BOT = yb(1)
svg = [f'<svg class="staff" viewBox="0 0 {W} {BOT + 124}" role="img" aria-labelledby="stt std">'
       '<title id="stt">The 64 activities in sequence, placed by band</title>'
       '<desc id="std">Ten stages run left to right. Each activity is a mark on one of five lines, from Runs itself at the bottom to Human judgment at the top. Arcs under the lines show where the work loops back.</desc>']
for n in bands:
    y = yb(n)
    svg.append(f'<line class="sl" x1="142" x2="{W - 8}" y1="{y}" y2="{y}"/>')
    svg.append(f'<circle class="b{n} dot" cx="10" cy="{y}" r="6"/>')
    svg.append(f'<text class="bl" x="22" y="{y + 5}">{e(bands[n]["name"])}</text>')
for s, x0, x1 in cols:
    svg.append(f'<rect class="col" x="{x0}" y="{TOP - 20}" width="{x1 - x0}" height="{BOT - TOP + 40}" rx="6"/>')
    svg.append(f'<text class="sn" x="{x0 + 2}" y="24">{s["n"]:02d}</text>')
    svg.append(f'<a href="#{s["id"]}"><text class="st" x="{x0 + 2}" y="44">{e(s["name"])}</text></a>')
    pts = " ".join(f'{pos[a["id"]]},{yb(a["band"])}' for a in s["activities"])
    svg.append(f'<polyline class="trace" points="{pts}"/>')
    for a in s["activities"]:
        aid = "a-" + a["id"].replace(".", "-")
        svg.append(f'<a href="#{aid}"><circle class="b{a["band"]} nt" cx="{pos[a["id"]]}" cy="{yb(a["band"])}" r="7.5">'
                   f'<title>{a["id"]} {e(a["name"])}: {e(bands[a["band"]]["name"])}</title></circle></a>')
mid = {s["id"]: (x0 + x1) / 2 for s, x0, x1 in cols}
svg.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           '<path class="ahp" d="M0 0 L10 5 L0 10 z"/></marker></defs>')
for s, x0, x1 in cols:
    r = s.get("returns")
    if not r:
        continue
    xa, xb = mid[s["id"]], mid[r["to"]]
    long = s["id"] == "learn"
    y0 = BOT + 28
    depth = 72 if long else 30
    xa2 = xa + (10 if long else -6)
    svg.append(f'<path class="ret{" big" if long else ""}" d="M{xa2} {y0} C{xa2} {y0 + depth}, {xb} {y0 + depth}, {xb} {y0 + 3}" marker-end="url(#ah)"/>')
svg.append(f'<text class="rl" x="{(mid["learn"] + mid["sense"]) / 2}" y="{BOT + 104}" text-anchor="middle">what is learned in market opens the next round</text>')
svg.append("</svg>")
STAFF = "\n".join(svg)


# ---- page ---------------------------------------------------------------------
def dist(items, cls="dist"):
    tot = len(items)
    segs = "".join(
        f'<span class="b{n}" style="flex:{c}" title="{e(bands[n]["name"])}: {c}"></span>'
        for n in bands if (c := sum(a["band"] == n for a in items)))
    label = ", ".join(f'{sum(a["band"] == n for a in items)} {bands[n]["name"].lower()}' for n in bands
                      if sum(a["band"] == n for a in items))
    return f'<div class="{cls}" role="img" aria-label="{tot} activities: {e(label)}">{segs}</div>'


def act_html(a):
    aid = "a-" + a["id"].replace(".", "-")
    b = bands[a["band"]]
    meter = "".join(f'<i class="{"on b" + str(n) if n == a["band"] else ""}"></i>' for n in bands)
    if a["sources"]:
        srcs = "".join(
            f'<li><a href="{REPO}research/sources/{s}.md">{e(notes[s][0])}</a> <span class="ev">{notes[s][1]}</span></li>'
            for s in a["sources"])
    else:
        srcs = '<li class="none">No source note; this placement is inference from the thesis and the system description.</li>'
    return f'''<article class="act" id="{aid}" data-band="{a["band"]}">
<header><span class="aid">{a["id"]}</span><h4>{e(a["name"])}</h4>
<span class="place"><span class="meter" aria-hidden="true">{meter}</span><span class="chip b{a["band"]}t">{e(b["name"])}</span></span></header>
<div class="two"><p class="desc"><span class="lbl">What happens</span>{e(a["desc"])}</p>
<p class="why"><span class="lbl">Why it sits here</span>{e(a["why"])}</p></div>
<details><summary>Artifacts, dependencies, stakeholders, evidence</summary>
<dl><div><dt>Produces</dt><dd>{e("; ".join(a["artifacts"]))}</dd></div>
<div><dt>Needs from earlier steps</dt><dd>{e(a["needs_earlier"])}</dd></div>
<div><dt>Needs from other teams</dt><dd>{e(a["needs_others"])}</dd></div>
<div><dt>Stakeholders</dt><dd>{e(", ".join(a["stakeholders"]))}</dd></div>
<div class="wide"><dt>Basis: {BASIS[a["basis"]]}</dt><dd><ul>{srcs}</ul></dd></div></dl>
</details></article>'''


def stage_html(s):
    name = {t["id"]: t["name"] for t in stages}
    r = s.get("returns")
    ret = (f'<p class="return"><span aria-hidden="true">↩</span> {e(r["label"])} '
           f'<a href="#{r["to"]}">Go to {e(name[r["to"]])}</a></p>') if r else ""
    return f'''<section class="stage" id="{s["id"]}">
<div class="shead"><span class="snum">{s["n"]:02d}</span><h3>{e(s["name"])}</h3>
<p class="goal">{e(s["goal"])}</p>{dist(s["activities"])}
<p class="move">Move in the product system: {e(s["move"])}</p></div>
<div class="acts">{"".join(act_html(a) for a in s["activities"])}{ret}</div></section>'''


legend = "".join(
    f'<li><button type="button" class="fb" id="f-band-{n}" data-band="{n}" aria-pressed="false">'
    f'<span class="sw b{n}"></span><span class="ln"><strong>{e(b["name"])}</strong> <span class="ct">{counts[n]}</span></span>'
    f'<span class="ld">{e(b["def"])}</span></button></li>' for n, b in bands.items())
cards = lambda items: "".join(f'<div class="note"><h4>{e(i["head"])}</h4><p>{e(i["body"])}</p></div>' for i in items)

CSS = (HERE / "page.css").read_text()
JS = (HERE / "page.js").read_text()
BODY = f'''<main class="wrap">
<header class="top">
<p class="eyebrow">Product agent and harness research · a five-year view</p>
<h1>{e(d["title"])}</h1>
<p class="lede">{e(d["lede"])}</p>
</header>

<section class="spectrum" aria-labelledby="h-spec">
<h2 id="h-spec">The spectrum</h2>
<p class="sub">Five bands. Select one to pick out its activities along the line.</p>
<ul class="legend">{legend}</ul>
{dist(acts, "dist all")}
<p class="fine">{e(d["horizon_note"])}</p>
</section>

<section class="score" aria-labelledby="h-score">
<h2 id="h-score">The whole line</h2>
<p class="sub">Each mark is one activity, in order. Height shows the band. Select a mark to jump to it.</p>
<div class="scroll">{STAFF}</div>
<p class="fine">{e(d["loop_note"])}</p>
</section>

<section aria-labelledby="h-pat">
<h2 id="h-pat">What the line shows</h2>
<div class="notes">{cards(d["patterns"])}</div>
</section>

<section class="line" aria-labelledby="h-line">
<div class="linehead"><h2 id="h-line">Stage by stage</h2>
<button type="button" id="toggle-all" class="ghost" aria-pressed="false">Open all details</button></div>
{"".join(stage_html(s) for s in stages)}
</section>

<section aria-labelledby="h-ten">
<h2 id="h-ten">Tensions with the future-of-product thesis</h2>
<p class="sub">Where this page strains against <a href="{REPO}tasks/research-future-of-product/04-truths.md">the thesis</a> and <a href="{REPO}tasks/research-future-of-product/07-product-system.md">the product system</a> it draws on. Left visible on purpose.</p>
<div class="notes">{cards(d["tensions"])}</div>
</section>

<footer class="foot">
<p><strong>How to read the evidence.</strong> Each activity lists the source notes behind its placement, labelled first-party, independent, vendor claim or anecdote, and says where the placement is inference. Numbers come from those notes; first-party and vendor figures are the companies' own. The notes live in the project's <a href="{REPO}research/INDEX.md">research library</a>. The same content as a table is in <a href="{REPO}tasks/canonical-product-tasks/activities.md">activities.md</a>.</p>
</footer>
</main>'''
HEAD = (f'<title>Canonical Product Tasks</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">\n'
        f'<style>\n{CSS}\n</style>')
SCRIPT = f"<script>\n{JS}\n</script>"
(HERE / "index.html").write_text(
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    f'{HEAD}\n</head>\n<body>\n{BODY}\n{SCRIPT}\n</body>\n</html>\n')
if "--artifact" in sys.argv:
    pathlib.Path(sys.argv[sys.argv.index("--artifact") + 1]).write_text(f"{HEAD}\n{BODY}\n{SCRIPT}\n")

# ---- Markdown twin ------------------------------------------------------------
md = [f"# {d['title']}", "",
      "Generated by `build.py` from `activities.json`; edit the JSON, then rebuild. The illustrated page is [index.html](index.html).",
      "", d["lede"], "", d["loop_note"], "", d["horizon_note"], "", "## The spectrum", "",
      "| Band | Meaning | Activities |", "|---|---|---|"]
md += [f"| {n}. {b['name']} | {b['def']} | {counts[n]} |" for n, b in bands.items()]
for s in stages:
    md += ["", f"## {s['n']}. {s['name']}: {s['goal']}", "", f"Move in the product system: {s['move']}."]
    if s.get("returns"):
        md += ["", f"Loop: {s['returns']['label']}."]
    for a in s["activities"]:
        src = "; ".join(f"[{notes[x][0]}](../../research/sources/{x}.md) ({notes[x][1]})" for x in a["sources"]) or "none"
        md += ["", f"### {a['id']} {a['name']}", "",
               f"- **Band:** {a['band']}, {bands[a['band']]['name']}",
               f"- **What happens:** {a['desc']}",
               f"- **Why it sits here:** {a['why']}",
               f"- **Produces:** {'; '.join(a['artifacts'])}",
               f"- **Needs from earlier steps:** {a['needs_earlier']}",
               f"- **Needs from other teams:** {a['needs_others']}",
               f"- **Stakeholders:** {', '.join(a['stakeholders'])}",
               f"- **Basis:** {BASIS[a['basis']]}. Sources: {src}"]
for h, items in (("What the line shows", d["patterns"]), ("Tensions with the future-of-product thesis", d["tensions"])):
    md += ["", f"## {h}", ""] + [f"- **{i['head']}.** {i['body']}" for i in items]
(HERE / "activities.md").write_text("\n".join(md) + "\n")
print(f"ok: {len(acts)} activities, bands {counts}, {len(notes)} source notes, longest text "
      f"{max(len(a[k]) for a in acts for k in ('desc', 'why'))} characters")
