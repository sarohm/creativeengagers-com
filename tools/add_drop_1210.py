import json
p="ideas.json";d=json.load(open(p));N=d["nodes"];ids={n["id"] for n in N}
new=[
 {"id":"qualities-for-the-ai-era","title":"Qualities for the AI era","type":"idea","parent":"creativeengagers","src":"saron, 10 Dec 2026",
  "text":"The main claim. The qualities this community holds are a set that carries the basis of what economy, society and culture are about to become in the AI era. They are tested in practice through processes of development, not only argued.",
  "rel":{"economics":"leads","society":"leads","culture":"leads","creative-engagement":"draws-on","entities-relations-making":"echo"}},
 {"id":"frayed-measures","title":"Frayed measures","type":"idea","parent":"qualities-for-the-ai-era","src":"saron, 10 Dec 2026",
  "text":"Because this community revolves around experience, its measures are frayed rather than rigid. They touch an elusive quality more than a well-defined one. What it values can be felt and told before it can be counted.",
  "rel":{"qualified-not-quantified":"echo","measuring-relationships":"echo","qualifiedself":"draws-on","from-quantified-to-qualified":"echo"}},
 {"id":"tools-for-anyone-to-join","title":"Tools for anyone to join","type":"idea","parent":"qualities-for-the-ai-era","src":"saron, 10 Dec 2026",
  "text":"More than describing the community, the aim is to develop educational tools and creative practices that let anyone become part of it. Being a Creative Engager is something you learn by doing, not a label you are born with.",
  "rel":{"education":"draws-on","learning-by-doing":"echo","makers-time-to-shine":"echo","creative-engagement":"echo"}},
 {"id":"retreatech-building-entities","title":"RetreaTech: Building Entities","type":"work","parent":"qualities-for-the-ai-era","by":"Saron Paz","src":"saron, 10 Dec 2026",
  "text":"Workshops, series and retreats where the claim is put to the test through processes of development. It starts with building entities and looking at the relations between people and machines through a new prism, one that fits the in-between era we are living in.",
  "url":"https://retreatech.com","rel":{"qualities-for-the-ai-era":"example","entities-relations-making":"draws-on","dealing-with-the-in-between":"echo","the-third-space":"echo","tools-for-anyone-to-join":"example"}},
]
for n in new:
  assert n["id"] not in ids
  for t in n["rel"]: assert t in ids or t in {x["id"] for x in new}, t
  assert n["parent"] in ids or n["parent"] in {x["id"] for x in new}
N.extend(new);json.dump(d,open(p,"w"),ensure_ascii=False,indent=1);print(len(N))
