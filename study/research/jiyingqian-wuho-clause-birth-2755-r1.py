"""Read-only audit of recorded quote-window metadata and conditional birth-reference geometry.
Does not fetch or authenticate the historical text; counts refer to the earlier observed electronic excerpts."""
import hashlib,json
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/jiyingqian-wuho-clause-birth-2755-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
j,v=d["jiazi"],d["volume6"]
assert len(j)==10 and len(v)==16 and len({x["id"] for x in j+v})==26
assert Counter(x["n"] for x in j)=={15:1,16:8,17:1}
assert Counter(x["n"] for x in v)=={15:5,16:10,17:1}
assert sum(x["clauses"]==[4,4,4,4] for x in v)==8
assert all(sum(x["clauses"])==x["n"] for x in v)
assert set(x["course"] for x in j)|{3,9}==set(range(1,13))
m=d["model"];G=m["stem_order"];B=m["branch_order"];L=m["lodging"];eg=m["stem_element"];eb=m["branch_element"]
def sheng(a,b):return (b-a)%5==1
rows={}
for i in range(60):
    g,b=i%10,i%12;a=L[g];day=G[g]+B[b]
    for D in range(12):
        A=(a+D)%12==b and sheng(eb[b],eg[g])
        Bb=(b+D)%12==a and sheng(eb[b],eg[g])
        C=(b+D)%12==a and sheng(eb[b],eb[a])
        rows[(day,D)]=(A,Bb,C)
assert len(rows)==720
for i,k in enumerate("ABC"):
    assert [f"{day}D{D}" for (day,D),v in rows.items() if v[i]]==m["sets"][k]
assert all(v[0]==rows[(day,(-D)%12)][1] for (day,D),v in rows.items())
assert sum(v[0] and v[1] for v in rows.values())==0
assert sum(v[1] and v[2] for v in rows.values())==6
assert [{"day":day,"D":D,"B":v[1],"C":v[2]} for (day,D),v in rows.items() if v[1]!=v[2]]==m["B_C_diff"]
print("PASS: 26 recorded windows, 720 conditional geometric states; no source-image or efficacy claim")
