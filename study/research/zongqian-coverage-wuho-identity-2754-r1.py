"""Rebuild pinned Tanyuan reference and verify tentative Zongqian assignments.
No historical attribution from reference matches; no final transmission-selection algorithm."""
import hashlib,json,re
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[2]
d=json.loads((root/"study/data/zongqian-coverage-wuho-identity-2754-r1.json").read_text(encoding="utf-8"))
for p in d["pins"]:
    raw=(root/p["path"]).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==p["sha"],p["path"]
g=d["model"];G=g["G"];B=g["B"];L=g["lodge"];eg=g["stem_element"];eb=g["branch_element"]
days=[G[i%10]+B[i%12] for i in range(60)]
pilot=json.loads((root/"study/SESSION-2524-ZONGQIAN-TRANSCRIPTION-PILOT-R1.json").read_text(encoding="utf-8"))
idx=json.loads((root/"study/data/traveller-xuanwu-audience-2725-r1.json").read_text(encoding="utf-8"))
pat=re.compile(r"^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]\s+(?:[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}\s*){12}$")
t={}
for pin in idx["tanyuan_pins"]:
    for raw in (root/pin["path"]).read_text(encoding="utf-8").splitlines():
        line=raw.strip()
        if not pat.fullmatch(line):continue
        day,*a=line.split()
        assert day in days and len(a)==12
        if day in t:assert t[day]==a
        t[day]=a
assert set(t)==set(days)
def ke(a,b):return (b-a)%5==2
assert ke(0,2) and not ke(2,0)
def candidate(day,D):
    k=G.index(day[0]);a=L[k];b=B.index(day[1])
    u=[(a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12]
    lo=[eg[k],eb[u[0]],eb[b],eb[u[2]]]
    dn=[j for j in range(4) if ke(lo[j],eb[u[j]])]
    up=[j for j in range(4) if ke(eb[u[j]],lo[j])]
    c=list(dict.fromkeys(u[j] for j in (dn or up)))
    f=[x for x in c if x%2==k%2]
    if len(c)>1 and f:c=f
    return {"direction":"下贼" if dn else "上克" if up else "无直接克贼","candidates":[B[x] for x in c],"upper":"".join(B[x] for x in u)}
rows={(x["cell"],x["day"]):x for x in d["rows"]}
assert len(rows)==25
seen=set();counts=Counter();matches=Counter();remain=0
for c in pilot["raw_and_interpretation"]:
    u=B.index(c["key"][1]);D=(u-L[G.index(c["key"][0])])%12
    ds=[day for day in days if day[0]==c["key"][0]]
    assigned=set()
    for a in c["assignments"]:
        gr=next(x for x in c["groups"] if x["id"]==a["group"])
        for br in a["branches"]:
            day=c["key"][0]+br;k=(c["key"],day)
            assert k not in seen and day in ds
            seen.add(k);assigned.add(day)
            x=rows[k];obs=gr["trans"];ref=t[day][u][1:]
            assert x["observed"]==obs and x["D"]==D and x["basis"]==a["basis"]
            assert candidate(day,D)==x["candidate"] and obs[0] in x["candidate"]["candidates"]
            assert "".join(B[(B.index(obs[0])+i*D)%12] for i in range(3))==obs
            assert x["tanyuan"]==ref and x["fixed_match"]==(obs==ref)
            counts[x["basis"]]+=1;matches[x["basis"]]+=int(obs==ref)
    remain+=len(ds)-len(assigned)
assert seen==set(rows) and remain==77
assert counts=={"EXPLICIT_LABEL_INITIAL_READ":8,"INFERRED_COMPLEMENT":17}
assert matches=={"EXPLICIT_LABEL_INITIAL_READ":7,"INFERRED_COMPLEMENT":15}
assert len(d["unmapped_groups"])==12
for x in d["unmapped_groups"]:
    ds=[day for day in days if day[0]==x["cell"][0]];u=B.index(x["cell"][1])
    assert [day for day in ds if t[day][u][1:]==x["raw"]]==x["fixed_compatible_days"]==ds
assert len(d["licheng_recheck"])==3
print("PASS: pinned reference 720 keys, tentative mappings 25, unresolved groups 12; no original transcription claim")
