#!/usr/bin/env python3
"""Build the readable text layer of creativeengagers.com from ideas.json.

Writes, next to index.html:
  n/<id>/index.html   one static page per place on the map (readable without JavaScript)
  index/index.html    a text index of everything, by kind and by branch
  about/index.html    about the initiative, founder and credits
  pages.css           shared style for these pages
  sitemap.xml, robots.txt

The interactive map (index.html) is not touched. Run after every change to ideas.json:
  python3 tools/build_pages.py
"""
import json, os, re, html, datetime, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://creativeengagers.com"
TODAY = datetime.date.today().isoformat()
FOUNDER = {"@type": "Person", "name": "Saron Paz", "url": "https://saronpaz.com", "@id": SITE + "/about/#saron-paz"}
TERMSET_ID = SITE + "/index/#terms"

TYPES = {"root": "Start", "circle": "Research circle", "idea": "Concept", "quote": "Quote", "source": "Source",
         "note": "Note", "work": "Work", "person": "Person", "question": "Open question"}
GROUPS = [("idea", "Concepts"), ("circle", "Research circles"), ("question", "Open questions"), ("person", "People"),
          ("source", "Sources"), ("work", "Works"), ("quote", "Quotes"), ("note", "Notes and posts")]
REL = {"leads": ("leads to", "comes from"), "opposite": ("in tension with", "in tension with"),
       "example": ("an example of", "shown in"), "draws-on": ("draws on", "feeds"),
       "part-of": ("part of", "includes"), "asks": ("asks about", "asked by"), "echo": ("echoes", "echoes")}
KINDS = {"concept": "Concept", "question": "Open question", "hypothesis": "Hypothesis", "tension": "Tension",
         "direction": "Research direction", "source": "Source"}
INV = {"from": "leads", "shown-in": "example", "feeds": "draws-on", "includes": "part-of", "asked-by": "asks"}

e = lambda s: html.escape(str(s or ""), quote=True)


def load():
    with open(os.path.join(ROOT, "ideas.json"), encoding="utf-8") as f:
        N = json.load(f)["nodes"]
    by = {n["id"]: n for n in N}
    kids, cross = {}, {n["id"]: set() for n in N}
    for n in N:
        if n.get("parent") in by:
            kids.setdefault(n["parent"], []).append(n["id"])
        for l in n.get("links") or []:
            if l in by and l != n["id"]:
                cross[n["id"]].add(l); cross[l].add(n["id"])
    return N, by, kids, cross


def rel_of(by, a, b):
    if by[a].get("parent") == b: return "part-of", 0
    if by[b].get("parent") == a: return "part-of", 1
    r = (by[a].get("rel") or {}).get(b)
    if r: return (INV[r], 1) if r in INV else (r, 0)
    r = (by[b].get("rel") or {}).get(a)
    if r: return (INV[r], 0) if r in INV else (r, 1)
    return "echo", 0


def safe_url(u):
    return u if isinstance(u, str) and u.startswith("https://") else ""


def desc(n, limit=158):
    t = re.sub(r"\s+", " ", n.get("text") or "").strip()
    if not t:
        t = f"{TYPES.get(n['type'], n['type'])} on CreativeEngagers, Saron Paz's research map."
    return t if len(t) <= limit else t[:limit - 1].rsplit(" ", 1)[0] + "…"


def para(text):
    parts = [p.strip() for p in re.split(r"\n\s*\n", text or "") if p.strip()]
    return "".join(f"<p>{e(p).replace(chr(10), '<br>')}</p>" for p in parts)


def page(title, description, path, body, jsonld=None, og_type="article"):
    url = SITE + path
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False).replace("<", "\\u003c") + "</script>\n"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(url)}">
<link rel="icon" href="/icons/favicon.ico" sizes="any"><link rel="icon" href="/icons/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#071007">
<meta property="og:site_name" content="CreativeEngagers">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=VT323&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/pages.css">
{ld}</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header><a class="home" href="/">CreativeEngagers</a>
<nav aria-label="Site"><a href="/">The map</a><a href="/index/">Index</a><a href="/index/#axes">Axes</a><a href="/notebook/">Notebook</a><a href="/about/">About</a></nav></header>
<main id="content">
{body}
</main>
<footer><span>CreativeEngagers · a research space by <a href="/about/">Saron Paz</a></span><a href="https://saronpaz.com">saronpaz.com</a></footer>
</body>
</html>
"""


def node_ld(n, by):
    url = f"{SITE}/n/{n['id']}/"
    t = n["type"]
    base = {"@context": "https://schema.org", "url": url, "name": n["title"], "description": desc(n, 300)}
    if t in ("idea", "circle", "question", "root"):
        d = {**base, "@type": "DefinedTerm", "@id": url, "inDefinedTermSet": TERMSET_ID, "termCode": n["id"]}
    elif t == "person":
        d = {**base, "@type": "Person"}
        if safe_url(n.get("url")): d["sameAs"] = n["url"]
    elif t == "work":
        d = {**base, "@type": "CreativeWork"}
        if n.get("by"): d["creator"] = {"@type": "Person", "name": n["by"]}
        if n.get("year"): d["dateCreated"] = str(n["year"])
    elif t == "source":
        d = {**base, "@type": "CreativeWork"}
        if n.get("by"): d["author"] = {"@type": "Person", "name": n["by"]}
        if n.get("year"): d["datePublished"] = str(n["year"])
        if safe_url(n.get("url")): d["sameAs"] = n["url"]
    elif t == "quote":
        d = {**base, "@type": "Quotation", "text": n.get("text", "")}
    else:
        d = {**base, "@type": "Article", "headline": n["title"][:110], "author": FOUNDER,
             "publisher": {"@type": "Organization", "name": "CreativeEngagers", "url": SITE}, "mainEntityOfPage": url}
        if n.get("date") or n.get("year"): d["datePublished"] = str(n.get("date") or n["year"])
        if safe_url(n.get("url")): d["isBasedOn"] = n["url"]
    d["isPartOf"] = {"@type": "WebSite", "name": "CreativeEngagers", "url": SITE}
    return d


def node_page(n, by, kids, cross):
    i = n["id"]
    crumbs, p = [], by.get(n.get("parent"))
    while p and len(crumbs) < 8:
        crumbs.append(p); p = by.get(p.get("parent"))
    crumbs.reverse()
    trail = " / ".join(f'<a href="/n/{e(c["id"])}/">{e(c["title"])}</a>' for c in crumbs)
    meta = []
    if n.get("by"): meta.append(f"By {e(n['by'])}")
    if n.get("date"): meta.append(e(n["date"]))
    elif n.get("year"): meta.append(e(n["year"]))
    if n.get("place"): meta.append(e(n["place"]))
    src = safe_url(n.get("url"))
    body = [f'<p class="trail">{trail}</p>' if trail else "",
            f'<p class="kind">[{e(TYPES.get(n["type"], n["type"]).upper())}{" · " + e(KINDS.get(n["kind"], n["kind"]).upper()) if n.get("kind") and KINDS.get(n["kind"], n["kind"]).lower() != TYPES.get(n["type"], "").lower() else ""}]</p>',
            f'<h1>{e(n["title"])}</h1>']
    if meta: body.append(f'<p class="meta">{" · ".join(meta)}</p>')
    if n["type"] not in ("root", "note"):
        k = status_of(n); body.append(f'<p class="meta"><a class="st st-{k}" href="/notebook/">{e(STATUS[k][0])}</a></p>')
    if n.get("img"):
        body.append(f'<img class="pic" src="/{e(n["img"].lstrip("/"))}" alt="{e(n["title"])}" loading="lazy">')
    body.append(f'<div class="text">{para(n.get("text"))}</div>' if n.get("text") else "")
    if n.get("diagram"): body.append(f'<pre class="diagram" aria-label="Diagram">{e(n["diagram"])}</pre>')
    if n.get("draft"):
        body.append('<p class="draft">Draft text, written with Claude from Saron\'s material, still under Saron\'s review.</p>')
    if src: body.append(f'<p class="src">Original: <a href="{e(src)}" rel="noopener">{e(src.split("//",1)[1].split("/",1)[0])}</a></p>')
    rows = []
    for k in kids.get(i, []):
        rows.append(("includes", by[k]))
    for k in sorted(cross[i], key=lambda x: by[x]["title"].lower()):
        if k == n.get("parent") or k in kids.get(i, []): continue
        r, d = rel_of(by, i, k)
        rows.append((REL.get(r, REL["echo"])[d], by[k]))
    if rows:
        body.append('<h2>Connected places</h2><ul class="near">' + "".join(
            f'<li><span class="rel">{e(r)}</span> <a href="/n/{e(m["id"])}/">{e(m["title"])}</a> <span class="k">[{e(TYPES.get(m["type"], "").upper())}]</span></li>'
            for r, m in rows) + "</ul>")
    body.append(f'<p class="open"><a class="btn" href="/#n-{e(i)}">Open this place in the map</a></p>')
    title = f'{n["title"]} · CreativeEngagers' if n["type"] != "root" else "CreativeEngagers · Saron Paz's research map"
    return page(title, desc(n), f"/n/{i}/", "\n".join(b for b in body if b), node_ld(n, by))


def index_page(N, by, kids):
    blocks, total = [], 0
    nav = " ".join(f'<a href="#{t}">{label}</a>' for t, label in GROUPS)
    for t, label in GROUPS:
        items = sorted([n for n in N if n["type"] == t], key=lambda n: n["title"].lower())
        if not items: continue
        total += len(items)
        lis = "".join(f'<li><a href="/n/{e(n["id"])}/">{e(n["title"])}</a>' +
                      (f' <span class="k">{e(n.get("by"))}</span>' if n.get("by") and t in ("source", "work") else "") + "</li>"
                      for n in items)
        blocks.append(f'<section id="{t}"><h2>{label} <span class="k">({len(items)})</span></h2><ul class="cols">{lis}</ul></section>')
    kinds = []
    for k, label in [("hypothesis", "Hypotheses"), ("tension", "Tensions and disputes"), ("direction", "Research directions")]:
        items = sorted([n for n in N if n.get("kind") == k], key=lambda n: n["title"].lower())
        if items:
            kinds.append(f'<h3>{label} <span class="k">({len(items)})</span></h3><ul>' + "".join(f'<li><a href="/n/{e(n["id"])}/">{e(n["title"])}</a></li>' for n in items) + "</ul>")
    if kinds:
        blocks.append('<section id="kinds"><h2>Kinds of knowledge</h2><p>What Saron\'s posts and notes hold, pulled out as hypotheses, tensions and directions. Each links back to the post it came from.</p>' + "".join(kinds) + "</section>")
    AX = load_axes(by)
    if AX:
        blocks.insert(0, '<section id="axes"><h2>Research axes</h2><ul>' + "".join(
            f'<li><a href="/axis/{e(a["slug"])}/">{e(a["name"])}</a> <span class="k">({len(a["core"])} at the core)</span></li>' for a in AX) + "</ul></section>")
    branches = [by[k] for k in kids.get("creativeengagers", [])]
    def tree(i, dep=0):
        ch = [by[k] for k in kids.get(i, []) if by[k]["type"] in ("idea", "circle", "question")]
        if not ch or dep > 2: return ""
        return "<ul>" + "".join(f'<li><a href="/n/{e(c["id"])}/">{e(c["title"])}</a>{tree(c["id"], dep+1)}</li>' for c in ch) + "</ul>"
    br = "<ul class=\"tree\">" + "".join(f'<li><a href="/n/{e(b["id"])}/">{e(b["title"])}</a>{tree(b["id"])}</li>' for b in branches) + "</ul>"
    body = (f'<p class="kind">[INDEX]</p><h1>Everything on the map</h1>'
            f'<p class="lead">All {total} places of the CreativeEngagers map as plain text: concepts, open questions, people, sources, works, quotes and notes. '
            f'Each one has its own page, and each page opens the same place in the interactive <a href="/">map</a>.</p>'
            f'<p class="jump">{nav} <a href="#axes">Research axes</a> <a href="#kinds">Kinds of knowledge</a> <a href="#branches">Branches</a></p>' + "".join(blocks) +
            f'<section id="branches"><h2>Branches</h2>{br}</section>')
    terms = [n for n in N if n["type"] in ("idea", "circle", "question")]
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": TERMSET_ID,
          "name": "CreativeEngagers: concepts of Saron Paz's research", "url": SITE + "/index/", "creator": FOUNDER,
          "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": f"{SITE}/n/{n['id']}/", "name": n["title"], "url": f"{SITE}/n/{n['id']}/"} for n in terms]}
    return page("Index · CreativeEngagers", f"All {total} concepts, questions, people, sources and works on CreativeEngagers, Saron Paz's research map, as plain text.",
                "/index/", body, ld, "website")


ABOUT = """<p class="kind">[ABOUT]</p>
<h1>About CreativeEngagers</h1>
<p class="lead">CreativeEngagers is the research space of <strong>Saron Paz</strong>, artist, designer and researcher, and its founder. It began as a community of people from different fields who look for similar patterns in different places, and try to make new links, contexts and interfaces between them.</p>
<h2>The research</h2>
<p>Saron's PhD, <a href="/n/alter/">Alter</a>, studies the space between a person and an artificial entity: where experience and consciousness meet, and where a relationship is formed. It happens through workshops and interactive installations in which people build entities, create with them and play with them. See <a href="/n/entities-relations-making/">Entities, relations, making</a>.</p>
<h2>The claim</h2>
<p>The qualities this community holds, such as curiosity, making, play and relating across fields, carry the basis of what economy, society and culture are about to become in the AI era. See <a href="/n/qualities-for-the-ai-era/">Qualities for the AI era</a>.</p>
<h2>How to use this space</h2>
<p>Wander. Every place on the <a href="/">map</a> is an idea, a quote, a source, a person or a work. Move with the arrows, zoom out to see the landscape, or read everything as text in the <a href="/index/">index</a>.</p>
<h2>Take part</h2>
<p>Bring a project you made or one you imagine, or suggest an idea: <a href="/#join">Join the community</a>.</p>
<h2>Credits</h2>
<p>Ideas, research and works: Saron Paz, with the people, artists and thinkers named on the map, each credited on their own page with a link to the original source. Texts marked as drafts were written with Claude from Saron's material and are under Saron's review.</p>
<p>Founder: Saron Paz · <a href="https://saronpaz.com">saronpaz.com</a> · <a href="https://retreatech.com">RetreaTech</a> · creativeengagers@gmail.com</p>
"""


def load_axes(by):
    f = os.path.join(ROOT, "axes.json")
    if not os.path.exists(f):
        return []
    with open(f, encoding="utf-8") as fh:
        A = json.load(fh)
    for a in A:
        a["core"] = [i for i in a["core"] if i in by]
    return A


def axis_related(a, N, by, kids, cross):
    core = set(a["core"])
    out = []
    for n in N:
        if n["id"] in core or n["type"] in ("root", "circle"):
            continue
        nb = set(cross[n["id"]]) | set(kids.get(n["id"], [])) | ({n.get("parent")} if n.get("parent") else set())
        k = len(nb & core)
        if k >= 2 or (k >= 1 and n["type"] in ("work", "source", "quote", "question")):
            out.append(n)
    return out


def axis_page(a, N, by, kids, cross):
    rel = axis_related(a, N, by, kids, cross)
    li = lambda n: f'<li><a href="/n/{e(n["id"])}/">{e(n["title"])}</a> <span class="k">[{e(TYPES.get(n["type"], "").upper())}]</span></li>'
    groups = []
    for t, label in GROUPS:
        items = sorted([n for n in rel if n["type"] == t], key=lambda n: n["title"].lower())
        if items:
            groups.append(f'<h3>{label} <span class="k">({len(items)})</span></h3><ul class="cols">' + "".join(li(n) for n in items) + "</ul>")
    have = {t for t in ("source", "work") if any(n["type"] == t for n in rel)}
    gaps = [w for t, w in (("source", "theoretical sources"), ("work", "works")) if t not in have]
    gap = f'<p class="draft">Still thin here: no {" and no ".join(gaps)} yet. This axis is growing.</p>' if gaps else ""
    others = " · ".join(f'<a href="/axis/{e(b["slug"])}/">{e(b["name"])}</a>' for b in load_axes(by) if b["slug"] != a["slug"])
    body = (f'<p class="trail"><a href="/index/#axes">Research axes</a></p><p class="kind">[RESEARCH AXIS]</p><h1>{e(a["name"])}</h1>'
            f'<div class="text"><p>{e(a["text"])}</p></div>{gap}'
            f'<h2>At the core <span class="k">({len(a["core"])})</span></h2><ul class="cols">' + "".join(li(by[i]) for i in a["core"]) + "</ul>"
            f'<h2>Connected <span class="k">({len(rel)})</span></h2>' + "".join(groups) +
            f'<h2>Other axes</h2><p>{others}</p>'
            '<p class="draft">The axes are a lens across the map, not a new division of it. They were drawn from what is already here, as a draft for Saron\'s review.</p>')
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": a["name"] + " · research axis of CreativeEngagers",
          "url": f"{SITE}/axis/{a['slug']}/", "description": a["text"], "author": FOUNDER,
          "hasPart": [{"@type": "DefinedTerm", "@id": f"{SITE}/n/{i}/", "name": by[i]["title"]} for i in a["core"]]}
    return page(f'{a["name"]} · CreativeEngagers', a["text"][:158], f"/axis/{a['slug']}/", body, ld, "website")


def about_page():
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/about/", "name": "About CreativeEngagers",
          "about": {"@type": "Organization", "name": "CreativeEngagers", "url": SITE, "founder": FOUNDER,
                    "description": "A research, intellectual and community space by Saron Paz: a living map of the ideas behind the PhD research Alter."},
          "mainEntity": {**FOUNDER, "jobTitle": "Artist, designer and researcher", "sameAs": ["https://saronpaz.com", "https://www.linkedin.com/in/saron-paz-1246b012/"]}}
    return page("About · CreativeEngagers", "CreativeEngagers is the research space of Saron Paz, artist, designer and researcher: the ideas, sources, people and works behind the PhD research Alter.",
                "/about/", ABOUT, ld, "website")


CSS = """:root{color-scheme:dark;--bg:#071007;--ink:#39ff6a;--mute:#22a845;--line:#145c26;--card:#0c1d0e}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:22px/1.4 VT323,"Courier New",monospace;text-shadow:0 0 4px rgba(57,255,106,.45);background-image:repeating-linear-gradient(0deg,rgba(0,0,0,.22) 0 1px,transparent 1px 3px);background-attachment:fixed;overflow-x:clip}
a{color:var(--ink)}a:hover{background:var(--ink);color:var(--bg);text-shadow:none}
:focus-visible{outline:3px dashed var(--ink);outline-offset:3px}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:var(--ink);color:var(--bg);padding:4px 10px}
header{display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px;padding:12px max(16px,4vw);border-bottom:2px solid var(--ink)}
.home{font-size:30px;text-decoration:none}
header nav{display:flex;gap:16px;margin-inline-start:auto}
main{max-width:860px;margin:0 auto;padding:28px max(16px,4vw) 48px}
h1{font-size:clamp(34px,5vw,52px);line-height:1.05;margin:4px 0 12px;font-weight:400}
h2{font-size:28px;font-weight:400;margin:32px 0 8px;border-bottom:1px solid var(--line)}
h3{font-size:24px;font-weight:400;margin:20px 0 4px}
.kind,.meta,.trail,.k,.rel,.draft,.src{color:var(--mute)}
.trail{font-size:18px;margin:0}.kind{margin:12px 0 0}
.text p,.lead{max-width:68ch}
.draft{border:1px dashed var(--line);padding:6px 10px;font-size:18px}
.pic{max-width:100%;height:auto;border:2px solid var(--ink);margin:8px 0;filter:grayscale(1) sepia(1) hue-rotate(70deg) saturate(3) brightness(.9)}
pre.diagram{overflow-x:auto;font:inherit;line-height:1.1;border:1px solid var(--line);padding:10px}
ul{padding-inline-start:1.2em}li{margin:3px 0}
.near{list-style:none;padding:0}.near .rel{display:inline-block;min-width:9em}
.cols{columns:2 280px;column-gap:32px}
.jump{display:flex;flex-wrap:wrap;gap:6px 16px}
.btn{display:inline-block;border:2px solid var(--ink);background:var(--ink);color:var(--bg);text-shadow:none;padding:6px 16px;text-decoration:none}
.btn:hover{background:transparent;color:var(--ink)}
.open{margin-top:32px}
footer{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 24px;padding:16px max(16px,4vw);border-top:2px solid var(--ink);color:var(--mute);font-size:19px}
@media(max-width:600px){body{font-size:19px}.near .rel{display:block;min-width:0}}
.st{display:inline-block;border:1px solid var(--line);padding:0 .45em;text-decoration:none;font-size:.95em}.st-known{color:var(--ink);border-style:solid}.st-reading{color:var(--ink);border-style:dashed}.st-guess{color:var(--mute);border-style:dotted}
.legend{list-style:none;padding:0}.legend li{margin:.3em 0}.entry{border-top:1px dashed var(--line);margin-top:2em;padding-top:1em}.entry h3{margin:.8em 0 .2em}
"""


STATUS = {"known": ("Established", "published sources, people, quotes and works that exist in the world"),
          "reading": ("Interpretation", "Saron's own concepts and readings of those sources"),
          "guess": ("Hypothesis", "open questions, hypotheses and tensions still being tested")}


def status_of(n):
    if n.get("kind") in ("hypothesis", "question", "tension") or n["type"] == "question": return "guess"
    if n["type"] in ("source", "person", "quote", "work"): return "known"
    return "reading"


def load_notebook(N, by):
    entries = []
    try:
        with open(os.path.join(ROOT, "notebook.json"), encoding="utf-8") as f:
            for x in json.load(f):
                entries.append({**x, "nodes": [i for i in x.get("nodes", []) if i in by]})
    except FileNotFoundError:
        pass
    for p in N:  # every dated post is an entry: what it opened
        if p["type"] != "note" or not p.get("date"): continue
        out = [i for i in (p.get("links") or []) if i in by]
        out += [n["id"] for n in N if (n.get("rel") or {}).get(p["id"]) == "from" and n["id"] not in out]
        entries.append({"date": p["date"], "title": re.sub(r"\s*\((LinkedIn|Facebook)[^)]*\)\s*$", "", p["title"]),
                        "text": desc(p, 420), "post": p["id"], "nodes": out})
    return sorted(entries, key=lambda x: x["date"], reverse=True)


def notebook_page(N, by):
    E = load_notebook(N, by)
    legend = "".join(f'<li><span class="st st-{k}">{e(l)}</span> {e(d)}</li>' for k, (l, d) in STATUS.items())
    arts = []
    for x in E:
        groups = ""
        for k, (label, _) in STATUS.items():
            items = [by[i] for i in x["nodes"] if status_of(by[i]) == k]
            if items:
                groups += f'<h3><span class="st st-{k}">{e(label)}</span></h3><ul>' + "".join(
                    f'<li><a href="/n/{e(n["id"])}/">{e(n["title"])}</a></li>' for n in items) + "</ul>"
        src = ""
        if x.get("post"):
            p = by[x["post"]]; u = safe_url(p.get("url"))
            src = f'<p class="meta"><a href="/n/{e(p["id"])}/">The post in the map</a>' + (f' · <a href="{e(u)}" rel="noopener">original</a>' if u else "") + "</p>"
        dr = '<p class="draft">Draft text by Claude, for Saron to review.</p>' if x.get("draft") else ""
        arts.append(f'<article class="entry" id="e-{e(x["date"])}"><p class="kind"><time datetime="{e(x["date"])}">{e(x["date"])}</time></p>'
                    f'<h2>{e(x["title"])}</h2>{para(x.get("text"))}{src}{groups}{dr}</article>')
    body = (f'<p class="kind">Research notebook</p><h1>How the ideas move</h1>'
            f'<p>A dated log of where Saron\'s thinking shifted: each post, drop or reading, and what it opened on the map. '
            f'Every place it touches is marked by what kind of knowledge it is:</p><ul class="legend">{legend}</ul>' + "".join(arts))
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "CreativeEngagers research notebook",
          "url": SITE + "/notebook/", "author": {"@type": "Person", "name": "Saron Paz", "url": "https://saronpaz.com"},
          "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "datePublished": x["date"],
                        "url": f'{SITE}/notebook/#e-{x["date"]}'} for x in E[:30]]}
    return page("Research notebook · CreativeEngagers", "A dated log of how Saron Paz's research ideas develop, separating established knowledge, interpretation and hypothesis.", "/notebook/", body, ld, "website")


def sitemap(N, axes=()):
    urls = [(SITE + "/", "1.0"), (SITE + "/index/", "0.9"), (SITE + "/about/", "0.9"), (SITE + "/notebook/", "0.9")]
    urls += [(f"{SITE}/axis/{a}/", "0.8") for a in axes]
    urls += [(f"{SITE}/n/{n['id']}/", "0.7" if n["type"] in ("idea", "circle", "question") else "0.5") for n in N]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{e(u)}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) +
            "</urlset>\n")


ROBOTS = f"""# CreativeEngagers: everyone, people and machines, is welcome to read.
User-agent: *
Allow: /
Disallow: /drafts/
Disallow: /tools/
Disallow: /source/

Sitemap: {SITE}/sitemap.xml
"""


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    N, by, kids, cross = load()
    ndir = os.path.join(ROOT, "n")
    keep = {n["id"] for n in N}
    if os.path.isdir(ndir):  # pages of places that left the map
        for old in os.listdir(ndir):
            if old not in keep:
                try: shutil.rmtree(os.path.join(ndir, old))
                except OSError: print("could not remove stale page n/" + old)
    for n in N:
        write(f"n/{n['id']}/index.html", node_page(n, by, kids, cross))
    write("index/index.html", index_page(N, by, kids))
    write("about/index.html", about_page())
    AX = load_axes(by)
    for a in AX:
        write(f"axis/{a['slug']}/index.html", axis_page(a, N, by, kids, cross))
    write("notebook/index.html", notebook_page(N, by))
    write("pages.css", CSS)
    write("sitemap.xml", sitemap(N, [a["slug"] for a in AX]))
    write("robots.txt", ROBOTS)
    print(f"{len(N)} place pages, {len(AX)} axis pages, index, about, sitemap ({len(N)+3+len(AX)} urls), robots.txt")


if __name__ == "__main__":
    main()
