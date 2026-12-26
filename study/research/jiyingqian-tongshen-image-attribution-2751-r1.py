"""Replay finite four-lesson geometry; no divination or historical source authentication."""
import hashlib, json
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/jiyingqian-tongshen-image-attribution-2751-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
g=d["geometry"]; stems=g["stems"]; branches=g["branches"]; lodge=g["lodge"]
all_counts=Counter(); d0=[]; d0_counts=Counter()
for i in range(60):
    a,b=lodge[i%10],i%12
    for D in range(12):
        U=lambda x:(x+D)%12
        u=(U(a),U(U(a)),U(b),U(U(b)))
        pairs=((u[0],("stem",i%10)),(u[1],("branch",u[0])),(u[2],("branch",b)),(u[3],("branch",u[2])))
        p,q=len(set(u)),len(set(pairs))
        k=f"{p},{q}"
        all_counts[k]+=1
        if D==0:
            day=stems[i%10]+branches[b]
            d0.append(dict(day=day,D=0,upper="".join(branches[x] for x in u),distinct_upper=p,distinct_typed_pairs=q,role_count=4))
            d0_counts[k]+=1
assert sum(all_counts.values())==720
assert dict(all_counts)==g["all_distribution"]
assert dict(d0_counts)==g["D0_distribution"]=={"2,3":55,"1,2":5}
assert d0==g["D0_rows"]
assert [x["day"] for x in d0 if x["distinct_upper"]==1]==g["D0_same_lodge_day_branch"]
assert d0[0]["upper"]=="寅寅子子"
assert len(d["images"])==6
assert d["prefaces"]["difference"]==1502-1467
print("PASS: 720 geometric states, 60 Fuyin rows; no transmission-selection or prediction conclusion")
