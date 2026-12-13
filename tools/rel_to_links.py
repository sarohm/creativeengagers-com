# Make sure every rel target is also in links, so the walk shows it as an exit.
import json
p="ideas.json";d=json.load(open(p));by={n["id"]:n for n in d["nodes"]};c=0
for n in d["nodes"]:
  for t in (n.get("rel") or {}):
    if t==n.get("parent") or by.get(t,{}).get("parent")==n["id"]: continue
    L=n.setdefault("links",[])
    if t not in L: L.append(t);c+=1
json.dump(d,open(p,"w"),ensure_ascii=False,indent=1);print("added",c)
