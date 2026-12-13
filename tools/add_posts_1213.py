import json
p="ideas.json";d=json.load(open(p));N=d["nodes"];by={n["id"]:n for n in N}
new=[
 {"id":"p-fb-two-works-4","title":"Two Works, One Thought #4 (Facebook, Hebrew)","type":"note","parent":"posts","by":"Saron Paz","year":"2026","place":"Facebook",
  "url":"https://www.facebook.com/saron.paz/posts/pfbid04msSMkv7RomWjBxgUQzJjfX7gmyNnwwqnxP85Mz2EyEDuA8BtTgJ9ZnTaiVfPGa9l",
  "text":"SolidSilhouette (2013) and Face2Face (2026): the future that watches us.",
  "rel":{"the-future-that-watches-us":"example","w-two-works-one-thought":"echo","w-solidsilhouette":"echo","w-face2face":"echo"}},
 {"id":"the-future-that-watches-us","title":"The future that watches us","type":"idea","parent":"posts","draft":True,
  "text":"What people love most is to see themselves. SolidSilhouette turns a profile photo into a silhouette and then into an object you can hold: a smooth move from physical to digital and back, and above all a mirror that lets us recognise ourselves, differently. Years later, Face2Face turns two profiles into a 3D-printed Rubin vase. Since Narcissus we have loved to look at ourselves, and technology has always been a chance to examine our humanity. Now those questions meet us every day, in every conversation with AI. Soon it will look us in the eye, physically, and may ask questions of its own. Meanwhile we have time to take stock, with ourselves and with a future that watches us and, for now, mostly listens.",
  "rel":{"w-solidsilhouette":"shown-in","w-face2face":"shown-in","robots-as-mirrors":"echo","the-mirror":"echo","x-observing-entity":"echo","mutual-recognition":"echo","physi-digi-liminal":"echo"}},
 {"id":"q-see-themselves","title":"What people love most is to see themselves","type":"quote","parent":"posts",
  "text":"What people love most is to see themselves. (Zvika Markfeld, as Saron recalls it)",
  "rel":{"the-future-that-watches-us":"leads","zvika-markfeld":"from"}},
]
ids={n["id"] for n in N}
for x in new:
  assert x["id"] not in ids
  for t in x["rel"]: assert t in ids or t in {y["id"] for y in new},t
N.extend(new)
# Hegel: the relation as the unit also echoes the earlier idea
by["relation-as-unit"].setdefault("rel",{})["the-relationship-is-the-unit"]="echo"
json.dump(d,open(p,"w"),ensure_ascii=False,indent=1);print(len(N))
