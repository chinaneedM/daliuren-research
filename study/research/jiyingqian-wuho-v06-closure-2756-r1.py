"""Recheck recorded metadata and pinned old Tanyuan reference; not OCR or source authentication."""
import json,hashlib,re
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/jiyingqian-wuho-v06-closure-2756-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
p=json.loads((root/"study/data/jiyingqian-wuho-clause-birth-2755-r1.json").read_text(encoding="utf-8"))
r=d["rows"]; v=p["volume6"]+r; allr=p["jiazi"]+v
assert len(r)==28 and len(v)==44 and len(allr)==54
assert all(sum(x["clauses"])==x["n"] for x in r)
assert Counter(x["n"] for x in r)=={15:5,16:20,17:3}
assert Counter(x["n"] for x in v)=={15:10,16:30,17:4}
assert Counter(x["n"] for x in allr)=={15:11,16:38,17:5}
assert sum(x["clauses"]==[4]*4 for x in v)==22
assert len({x["sha256"] for x in allr})==54
m=d["geometry"];G=m["G"];B=m["B"];L=m["L"];eg=m["eg"];eb=m["eb"]
idx=json.loads((root/"study/data/traveller-xuanwu-audience-2725-r1.json").read_text(encoding="utf-8"))
pat=re.compile(r"^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]\s+(?:[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}\s*){12}$")
t={};n=0
for pin in idx["tanyuan_pins"]:
    for l in (root/pin["path"]).read_text(encoding="utf-8").splitlines():
        if not pat.fullmatch(l.strip()):continue
        day,*a=l.strip().split();n+=1
        if day in t:assert t[day]==a
        t[day]=a
assert n==83 and len(t)==60
fy=[];ext=[]
for i in range(60):
    g,b=i%10,i%12;day=G[g]+B[b];a=L[g]
    assert t[day][a][0]=="V"
    tr=t[day][a][1:];void=B[(b-g+10)%12]+B[(b-g+11)%12]
    fy.append([day,tr,void,"".join("1" if x in void else "0" for x in tr)])
    for D in range(12):
        u=[(a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12];lo=[eg[g],eb[u[0]],eb[b],eb[u[2]]]
        nd=sum((eb[x]-y)%5==2 for x,y in zip(u,lo));nu=sum((y-eb[x])%5==2 for x,y in zip(u,lo))
        if nd==4 or nu==4:ext.append([day+"D"+str(D),"".join(B[x] for x in u),nd,nu])
assert fy==m["fuyin"] and ext==m["extreme"]
assert Counter(x[3] for x in fy)=={"000":33,"100":7,"010":8,"001":12}
assert [x for x in fy if x[3][1]=="1"]==m["middle_void"]
assert sum(x[2]==4 for x in ext)==7 and sum(x[3]==4 for x in ext)==5
print("PASS: recorded metadata, fixed reference 720 keys, 60 Fuyin void masks and 12 extreme-role states; no source-image or efficacy claim")
