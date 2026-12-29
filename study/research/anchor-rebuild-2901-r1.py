"""Compare anchors on observed prefixes and rebuild stems on source-labelled cases."""
from pathlib import Path
import json
from collections import Counter

S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
BASE=Path(__file__).resolve().parents[1]/"data"
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def origin(d):
    return 2*(d%5)
def skip(a,used):
    for i in range(5):
        s=(a+2*i)%10
        if origin(s) not in used:
            return s
    raise AssertionError("no unused origin")
def anchor_census():
    a=read("five-change-appendix-2899-r1.json")
    c=Counter()
    for r in a["rows"]:
        t=B.index(r["hour"])
        for i in range(1,5):
            k=r["anchors"][i]
            if k is None:
                continue
            v=S.index(k)
            used=[S.index(s) for s in r["origin_inferred"][:i]]
            b=B.index(r["appendix_heaven"][i-1])
            fixed=(used[-1]+t)%10
            j=(t-b)%12
            virtual=j%10
            fs,vs=skip(fixed,used),skip(virtual,used)
            c["n"]+=1
            c["fixedRaw"]+=int(v==fixed)
            c["virtualRaw"]+=int(v==virtual)
            c["fixedSkip"]+=int(v==fs)
            c["virtualSkip"]+=int(v==vs)
            c["strictDefined"]+=int(j<10)
            c["strictSkip"]+=int(j<10 and v==vs)
            c["bothSkip"]+=int(v==fs and v==vs)
            c["neitherSkip"]+=int(v!=fs and v!=vs)
    return dict(c)
def rebuild(day,hour,query):
    d,t,q=S.index(day[0]),B.index(hour),B.index(query)
    o=origin(d)
    a=(o+t)%10
    return S[(o+q)%10],S[(origin(o)+q)%10],S[(origin(a)+q)%10]
def rebuild_census(cases):
    c=Counter()
    groups=set()
    discriminating=set()
    for r in cases:
        first,h0,h1=rebuild(r["day"],r["hour"],r["query"])
        c["fields"]+=1
        groups.add(r["group"])
        if h0!=h1:
            discriminating.add(r["group"])
            c["discriminating_fields"]+=1
        else:
            c["non_discriminating_fields"]+=1
        if r["first"] is not None:
            c["first_known"]+=1
            c["first_match"]+=int(r["first"]==first)
        c["H0_match"]+=int(r["second"]==h0)
        c["H1_match"]+=int(r["second"]==h1)
    c["distinct_contexts"]=len(groups)
    c["discriminating_contexts"]=len(discriminating)
    return dict(c)
def upper_ding(day):
    # Only the two variants, known shift +2, Ding lodged at Wei.
    v=B.index(day[1])
    return "".join(B[i%12] for i in (B.index("未")+2,B.index("未")+4,v+2,v+4))
def verify():
    d=read("anchor-rebuild-2901-r1.json")
    a,b=anchor_census(),rebuild_census(d["cases"])
    assert a==d["anchors"]
    assert b==d["expected_rebuild"]
    v=d["variant"]
    assert upper_ding(v["miben"])==v["upper_dingyou"]
    assert upper_ding(v["quan"])==v["upper_dinghai"]
    assert all(rebuild(v["miben"],"酉",q)==rebuild(v["quan"],"酉",q) for q in B)
    return a,b
if __name__=="__main__":
    print(verify())
