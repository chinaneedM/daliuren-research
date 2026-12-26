"""Replay bounded direct-candidate comparison; not a full divination algorithm."""
import json, hashlib
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/tongshen-zhiyi-zuanyi-2752-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
g=d["model"]; G,B=g["G"],g["B"]; lodge,eg,eb=g["lodge"],g["stem_element"],g["branch_element"]
def ke(a,b):return (b-a)%5==2
assert ke(0,2) and not ke(2,0) and ke(2,4)
rows=[]; counts=Counter(); dist=Counter(); mixed=Counter(); repeat=Counter()
for i in range(60):
    for D in range(12):
        a,b=lodge[i%10],i%12
        u=[(a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12]
        lo=[eg[i%10],eb[u[0]],eb[b],eb[u[2]]]
        down=[j+1 for j,x in enumerate(u) if ke(lo[j],eb[x])]
        up=[j+1 for j,x in enumerate(u) if ke(eb[x],lo[j])]
        sel=down or up
        c=list(dict.fromkeys(u[j-1] for j in sel)); m=[x for x in c if x%2==i%2]
        outcome="no_direct" if not c else "single" if len(c)==1 else "parity_unique" if len(m)==1 else "unresolved"
        counts[outcome]+=1; dist[f"{len(down)},{len(up)}"]+=1
        if len(down)==2 and len(up)==1:mixed[outcome]+=1
        if len(sel)>1 and len(c)==1:repeat["down" if down else "up"]+=1
        rows.append(dict(id=G[i%10]+B[b]+"D"+str(D),upper="".join(B[x] for x in u),lower_overcomes_upper=down,upper_overcomes_lower=up,priority_candidates="".join(B[x] for x in c),parity_candidates="".join(B[x] for x in m),outcome=outcome))
assert rows==g["rows"] and len(rows)==720
assert dict(counts)==g["priority_outcomes"]=={"no_direct":160,"single":381,"parity_unique":97,"unresolved":82}
assert dict(dist)==g["raw_counts_lower_upper"]
assert dict(mixed)==g["mixed_exact_two_lower_one_upper"]["outcomes"]=={"parity_unique":20,"unresolved":3}
assert dict(repeat)==g["repeated_role_one_candidate"]=={"down":18,"up":15}
assert next(x for x in rows if x["id"]=="甲子D11")["parity_candidates"]=="子"
assert len(d["windows"])==14 and len(d["catalogue"])==5
print("PASS: 720 conditional states, direction controls and distinct candidate counts; no original-image or prediction claim")
