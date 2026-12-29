"""Check every documents/*/document.json and publish them to the viewer (documents/all.js).
all.js exists only because a page opened by double click may not read JSON files itself."""
import json, sys
from common import LAB
docs=[]; bad=[]
for p in sorted(LAB.glob("documents/*/document.json")):
    d=json.loads(p.read_text(encoding="utf-8")); W,H=d["image"]["width"],d["image"]["height"]; ids=set()
    if d["id"]!=p.parent.name: bad.append(f"{p}: id differs from folder name")
    if not (LAB/d["image"]["src"]).exists(): bad.append(f"{d['id']}: image not found")
    for l in d["lines"]:
        for w in l["words"]:
            x,y,ww,h=w["box"]; at=f"{d['id']} {w['id']}"
            if w["id"] in ids: bad.append(at+": duplicate id")
            ids.add(w["id"])
            if w["status"] not in("sure","doubtful","unread"): bad.append(at+": bad status")
            if x<0 or y<0 or ww<=0 or h<=0 or x+ww>W or y+h>H: bad.append(at+": box outside photo")
    m=p.with_name("matches.json")                     # letter suggestions, made by matrix.py
    if m.exists():
        m=json.loads(m.read_text(encoding="utf-8")); d["matrix"]=m["stats"]
        for l in d["lines"]:
            for w in l["words"]:
                if w["id"] in m["words"]: w["match"]=m["words"][w["id"]]["pieces"]
    docs.append(d); print(d["id"],len(d["lines"]),"lines,",len(ids),"words")
if bad: sys.exit("\n".join(bad))
(LAB/"documents/all.js").write_text("window.MANUSCRIPTS="+json.dumps(docs,ensure_ascii=False)+";\n",encoding="utf-8")
