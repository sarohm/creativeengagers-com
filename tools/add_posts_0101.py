#!/usr/bin/env python3
"""Posts as linked knowledge (1 Jan 2027).

1. Every post note gets its exact post URL and date (field `date`, YYYY-MM-DD).
2. What a post holds is pulled out as its own places, each marked with `kind`:
   concept | question | hypothesis | tension | direction | source, and linked back to the post (rel "from").
3. New post: Facebook, 29 Dec 2026, "It's not you, it's AI #1: Who draws whom".

Run once, then tools/build_pages.py.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "ideas.json")
D = json.load(open(P, encoding="utf-8"))
N = D["nodes"]; by = {n["id"]: n for n in N}

LI = "https://www.linkedin.com/feed/update/urn:li:activity:{}/"
LINKEDIN = {  # post note id: (activity id, date)
    "p-li-live-lab": ("7483150908147675137", "2026-07-15"),
    "p-li-fired-twice": ("7480901861512839170", "2026-07-09"),
    "p-li-kids-ai-5": ("7470818379260583937", "2026-06-11"),
    "p-li-kids-ai-4": ("7467568218992193537", "2026-06-02"),
    "p-li-kids-ai-3": ("7450161635559768064", "2026-04-15"),
    "p-li-kids-ai-2": ("7444428236492537856", "2026-03-30"),
    "p-li-kids-ai-1": ("7442609470343507968", "2026-03-25"),
    "p-li-lifelong-learning": ("7409920382473809920", "2025-12-25"),
    "p-li-human-recentered": ("7402361101981589504", "2025-12-04"),
    "p-li-feedback-loops": ("7399718681083084800", "2025-11-27"),
    "p-li-give-take": ("7397304549570420736", "2025-11-20"),
    "p-li-ai-buddy": ("7394769001043779585", "2025-11-13"),
}
for pid, (act, date) in LINKEDIN.items():
    n = by[pid]; n["url"] = LI.format(act); n["date"] = date; n["year"] = date[:4]

FB = "https://www.facebook.com/saron.paz/posts/pfbid0LRdp7DGL2V122dkhBtWmTiZA6sEVr9q4vCFQQmBULBA6GpHjQcui5sjZLxxTFXy9l"
NEW = [
 {"id": "p-fb-not-you-1", "title": "It's not you, it's AI #1: Who draws whom (Facebook, Hebrew)", "type": "note", "parent": "posts",
  "by": "Saron Paz", "date": "2026-12-29", "year": "2026", "place": "Facebook", "url": FB, "draft": True,
  "text": "Opens the Hebrew series \"It's not you, it's AI: on relationships between him/her and AI\". Bialik's seesaw poem asks who is up and who is down; what if the seesaw itself is the \"you\"? In English AI can stay \"it\", a tool. Hebrew has no \"it\": you must choose he or she, and you are in a relationship. One October evening drawing with AI in Two Hands: fourteen versions, and somewhere in the middle Saron changed too, from giving instructions to negotiating. Alongside it, the English podcast It's Not You, It's AI.",
  "links": ["no-it-in-hebrew", "both-sides-rebuilt", "q-build-with-not-quite-someone", "w-two-hands", "w-its-not-you-its-ai", "bialik-nad-ned"],
  "rel": {"no-it-in-hebrew": "leads", "both-sides-rebuilt": "leads", "q-build-with-not-quite-someone": "asks", "w-two-hands": "shown-in", "w-its-not-you-its-ai": "echo", "bialik-nad-ned": "draws-on"}},
 {"id": "no-it-in-hebrew", "title": "There is no \"it\" in Hebrew", "type": "idea", "kind": "concept", "parent": "entities", "draft": True,
  "text": "Language decides the relation before we do. In English an AI can stay \"it\" and be thought of as a tool. Hebrew has no neutral \"it\": you have to call it he or she, and the moment you choose, you are in a relationship. Grammar as the first step from tool to entity.",
  "links": ["p-fb-not-you-1", "entities-not-tools", "computer-to-entity", "bialik-language-closing-and-disclosing"],
  "rel": {"p-fb-not-you-1": "from", "entities-not-tools": "echo", "computer-to-entity": "example", "bialik-language-closing-and-disclosing": "draws-on"}},
 {"id": "both-sides-rebuilt", "title": "In making together, both sides are rebuilt", "type": "idea", "kind": "hypothesis", "parent": "entities-relations-making", "draft": True,
  "text": "Hypothesis from a Two Hands evening: after each round Saron told the AI what bothered them, and it was rebuilt, fourteen versions in one evening. But the human side changed too, from instructions to negotiation (\"OK, let's go with the fish\"). If this holds, co-creation with an entity is a relation that changes both partners, not a tool that changes only its output.",
  "links": ["p-fb-not-you-1", "w-two-hands", "x-creation-without-ownership", "relation-as-unit", "state-of-encounter", "mutual-recognition"],
  "rel": {"p-fb-not-you-1": "from", "w-two-hands": "shown-in", "x-creation-without-ownership": "echo", "relation-as-unit": "example", "state-of-encounter": "echo", "mutual-recognition": "draws-on"}},
 {"id": "q-build-with-not-quite-someone", "title": "What is it to build together with someone who is not quite someone?", "type": "question", "kind": "question", "parent": "open-questions", "draft": True,
  "text": "The question the series starts from, with no answer yet: what does it mean to make something together with a partner that is not quite a person and not quite a thing?",
  "links": ["p-fb-not-you-1", "q-new-kind-of-relationship", "entities"],
  "rel": {"p-fb-not-you-1": "from", "q-new-kind-of-relationship": "echo", "entities": "asks"}},
 {"id": "w-two-hands", "title": "Two Hands", "type": "work", "parent": "works", "by": "Saron Paz", "year": "2026", "draft": True,
  "text": "A platform for creative partnership that Saron built: my line, its line, one drawing. The human draws a line on top and writes what they see and where they pull; the AI does the same below. After each session the AI is rebuilt from the human's feedback.",
  "links": ["both-sides-rebuilt", "x-creation-without-ownership", "p-fb-not-you-1"],
  "rel": {"both-sides-rebuilt": "example", "x-creation-without-ownership": "example"}},
 {"id": "w-its-not-you-its-ai", "title": "It's Not You, It's AI (podcast)", "type": "work", "parent": "works", "by": "Saron Paz", "year": "2026", "draft": True,
  "url": "https://podcasts.apple.com/podcast/its-not-you-its-ai/id6852420551",
  "text": "An English podcast of edited reconstructions of Saron's real conversations with AI. It runs alongside the Hebrew series on relationships between people and AI.",
  "links": ["w-a-mind-of-its-own", "the-encounter-itself", "entities", "p-fb-not-you-1"],
  "rel": {"the-encounter-itself": "example", "entities": "example"}},
 {"id": "w-a-mind-of-its-own", "title": "A Mind of Its Own (podcast episode 1)", "type": "work", "parent": "w-its-not-you-its-ai", "by": "Saron Paz", "year": "2026", "draft": True,
  "url": "https://open.spotify.com/episode/6Mok0hts38dDTpvZGJ90vO",
  "text": "The first episode of It's Not You, It's AI.",
  "links": ["entities-not-tools"], "rel": {"entities-not-tools": "example"}},
 {"id": "bialik-nad-ned", "title": "Bialik: Nad Ned (the seesaw poem)", "type": "source", "kind": "source", "parent": "known", "by": "Hayim Nahman Bialik", "draft": True,
  "text": "A children's poem about two children on a seesaw: up, down, who is up and who is down, only me and you. Read here as a question about a partner in play: what if the seesaw itself is the \"you\"?",
  "links": ["p-fb-not-you-1", "play-game"], "rel": {"play-game": "echo"}},
 # pulled out of earlier LinkedIn posts
 {"id": "q-good-meeting", "title": "What qualifies as a good meeting?", "type": "question", "kind": "question", "parent": "open-questions", "draft": True,
  "text": "From a mondayMakers experiment: which measurable variables in a meeting (time spoken, interruptions, mood over time, dialog changes) can be compared with what the people in it say they felt? Turning the data into a story people recognise as their own turned out to be the hard part.",
  "links": ["p-li-feedback-loops", "qualified-not-quantified", "measuring-relationships"],
  "rel": {"p-li-feedback-loops": "from", "qualified-not-quantified": "asks", "measuring-relationships": "echo"}},
 {"id": "cheap-data-costly-meaning", "title": "Data is cheap, meaning is not", "type": "idea", "kind": "tension", "parent": "qualifiedself", "draft": True,
  "text": "A tension: sensors in every appliance make data easy to collect and pile up, but we rarely ask what human value it holds or what it lets us understand about ourselves. Qualified Self asks to re-evaluate data: its sources, its process and its conclusions.",
  "links": ["p-li-feedback-loops", "qualified-not-quantified", "frayed-measures"],
  "rel": {"p-li-feedback-loops": "from", "qualified-not-quantified": "leads", "frayed-measures": "echo"}},
 {"id": "q-where-is-identity", "title": "Where is our identity stored?", "type": "question", "kind": "question", "parent": "open-questions", "draft": True,
  "text": "Robotic entities may help us re-encounter our humanity and open a public debate: what makes us human, where is our identity stored, and what is the core of our awareness of self?",
  "links": ["p-li-human-recentered", "robots-as-mirrors", "self-awareness", "humanrecentered"],
  "rel": {"p-li-human-recentered": "from", "robots-as-mirrors": "asks", "self-awareness": "asks", "humanrecentered": "echo"}},
 {"id": "robot-human-cohabitation", "title": "Robot-human cohabitation at work", "type": "idea", "kind": "direction", "parent": "entities-relations-making", "draft": True,
  "text": "A research direction still open at mondayMakers: what practical (still few) and social (many) roles can a robot take in the workplace, and how do people and robots live side by side there?",
  "links": ["p-li-human-recentered", "w-backoffice", "q-new-employee", "w-mondaymakers"],
  "rel": {"p-li-human-recentered": "from", "w-backoffice": "shown-in", "q-new-employee": "asks", "w-mondaymakers": "echo"}},
 {"id": "era-of-entities", "title": "The era of entities", "type": "idea", "kind": "hypothesis", "parent": "entities", "draft": True,
  "text": "Hypothesis: after a middle stage of connecting objects to the internet, and with robotics moving fast, we are entering an era of entities. We will no longer pride ourselves on mastering tools, but will have to manage two-way, complex relationships with AI and robotic counterparts, and that needs new human-machine relationship skills.",
  "links": ["p-li-ai-buddy", "computer-to-entity", "entities-not-tools", "everyone-a-ceo"],
  "rel": {"p-li-ai-buddy": "from", "computer-to-entity": "echo", "entities-not-tools": "leads", "everyone-a-ceo": "leads"}},
 {"id": "only-consumers-in-digital", "title": "In the digital realm we can only be consumers", "type": "idea", "kind": "tension", "parent": "posts", "draft": True,
  "text": "A tension with screen time as 'digital literacy': soon AI will outdo us in every part of the digital realm, like meeting a fish in the water with goggles and a snorkel. Our advantage is in the physical: the senses, processing them, and acting with voice and touch.",
  "links": ["p-li-kids-ai-1", "senses-as-advantage", "q-fish-snorkel", "moravec-paradox"],
  "rel": {"p-li-kids-ai-1": "from", "senses-as-advantage": "opposite", "q-fish-snorkel": "echo", "moravec-paradox": "draws-on"}},
 {"id": "live-lab-adapts", "title": "A live lab trains people to adapt", "type": "idea", "kind": "hypothesis", "parent": "posts", "draft": True,
  "text": "Hypothesis: people who work inside a live lab, used to things changing and to testing, iterating and letting go, meet AI disruption without scrambling. They have been adapting the whole time.",
  "links": ["p-li-live-lab", "live-lab", "failure-is-the-model", "psychological-safety"],
  "rel": {"p-li-live-lab": "from", "live-lab": "leads", "failure-is-the-model": "echo", "psychological-safety": "draws-on"}},
]
added = 0
for n in NEW:
    if n["id"] in by:
        continue
    for l in n.get("links", []):
        assert l in by or l in {m["id"] for m in NEW}, (n["id"], l)
    N.append(n); by[n["id"]] = n; added += 1
# link each source post to what was pulled out of it, both ways
for n in NEW:
    for src, r in (n.get("rel") or {}).items():
        if r == "from" and src in by:
            L = by[src].setdefault("links", [])
            if n["id"] not in L: L.append(n["id"])
json.dump(D, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"added {added}, {len(N)} nodes; dated {len(LINKEDIN)} LinkedIn posts")
