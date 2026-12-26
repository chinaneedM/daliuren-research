"""Recheck fixed reference predicates; not source authentication, historical emendation or efficacy."""
import hashlib,json,re
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/yuyao-weiwu-guide-snow-bingxin-2758-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
idx=json.loads((root/"study/data/traveller-xuanwu-audience-2725-r1.json").read_text(encoding="utf-8"))
pat=re.compile(r"^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]\s+(?:[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}\s*){12}$")
t={};n=0
for pin in idx["tanyuan_pins"]:
    for raw in (root/pin["path"]).read_text(encoding="utf-8").splitlines():
        line=raw.strip()
        if not pat.fullmatch(line):continue
        day,*a=line.split();n+=1
        if day in t:assert t[day]==a
        t[day]=a
m=d["model"];G=m["G"];B=m["B"];L=m["L"]
assert n==83 and len(t)==60
stats=Counter();both=[];water_any=[];byD=Counter();possible=set()
for i in range(60):
    g,b=i%10,i%12;day=G[g]+B[b];c,s=(b-g+2)%12,(b-g+7)%12
    assert c%2==0 and s%2==1
    C,S=B[c],B[s];assert not {C,S}<=set("申子辰")
    for D in range(12):
        for u in range(12):
            if {c,s}<={(u+j*D)%12 for j in range(3)}:possible.add(D)
        tr=t[day][(L[g]+D)%12][1:];id=day+"D"+str(D)
        a=C in tr or S in tr;ab=C in tr and S in tr;ini=tr[0] in (C,S);w=set(tr)==set("申子辰") and len(tr)==3
        stats["any"]+=a;stats["both"]+=ab;stats["initial"]+=ini;stats["water"]+=w
        stats["water_any"]+=w and a;stats["water_both"]+=w and ab;stats["water_initial"]+=w and ini
        if ab:both.append([id,tr,C,S]);byD[str(D)]+=1
        if w and a:water_any.append([id,tr,C,S,int(ini)])
assert possible=={5,7}
assert dict(stats)==m["counts"]=={"any":320,"both":25,"initial":127,"water":28,"water_any":9,"water_both":0,"water_initial":2}
assert both==m["both_rows"] and water_any==m["water_any_rows"] and dict(byD)==m["both_by_D"]
assert d["collation"]["W_G_equal_pairs"]==[[3,5],[4,6],[5,7]]
print("PASS: 720 pinned reference keys, Bing/Xin predicates and ordinary-chain geometry")
