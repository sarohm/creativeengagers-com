#!/usr/bin/env python3
"""Darwin as the source of Alter's uniformity vs multiplicity (saron, 1 Jan 2027)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "ideas.json")
D = json.load(open(P, encoding="utf-8")); N = D["nodes"]; by = {n["id"]: n for n in N}
n = {"id": "darwin-origin-of-species", "title": "Darwin: On the Origin of Species", "type": "source", "kind": "source",
     "parent": "known", "by": "Charles Darwin", "year": "1859", "draft": True,
     "url": "https://en.wikipedia.org/wiki/On_the_Origin_of_Species",
     "text": "Where Alter's tension between uniformity and multiplicity comes from. Variation between individuals is the raw material of evolution: selection can only work on difference. A system that flattens difference loses its ability to adapt, which is the claim behind Alter: the world moves forward through multiplicity and experimentation, while human systems push towards uniformity.",
     "links": ["alter", "evolvability", "the-blind-watchmaker", "technological-darwinism", "order-and-chaos", "multipotentialites"],
     "rel": {"alter": "feeds", "evolvability": "leads", "the-blind-watchmaker": "echo", "technological-darwinism": "echo", "order-and-chaos": "feeds", "multipotentialites": "feeds"}}
if n["id"] not in by:
    for l in n["links"]: assert l in by, l
    N.append(n)
    L = by["alter"].setdefault("links", [])
    if n["id"] not in L: L.append(n["id"])
json.dump(D, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(N), "nodes")
