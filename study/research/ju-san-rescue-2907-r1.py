"""Research-only checks of counting scopes, directed support and rescue geometry.
No automatic divination or historical weighting is asserted.
"""
from pathlib import Path
from collections import Counter
import json

S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
E="木火土金水"
BE=(4,2,0,0,2,1,1,2,3,3,2,4)
HOMES="寅辰巳未巳未申戌亥丑"
DATA=Path(__file__).resolve().parents[1]/"data"/"ju-san-rescue-2907-r1.json"

def origin(d):
    return 2*(d%5)

def stems(d,t,q):
    o=origin(d)
    p=origin((o+t)%10)
    return (o+q)%10,(p+q)%10

def freqs(elements):
    c=Counter(elements)
    return [c[i] for i in range(5)]

def unique_high(v):
    return v.count(max(v))==1

def scopes(a,b,g):
    raw2=freqs([a//2,b//2])
    raw3=freqs([a//2,b//2,g])
    dedup3=freqs([x//2 for x in set((a,b))]+[g])
    return raw2,raw3,dedup3

def census():
    c=Counter()
    for day in range(60):
        for t in range(12):
            for q in range(12):
                a,b=stems(day%10,t,q)
                g=BE[q]
                r2,r3,u3=scopes(a,b,g)
                c["total"]+=1
                c["raw2Unique" if unique_high(r2) else "raw2Tie"]+=1
                c["raw3Unique" if unique_high(r3) else "raw3Tie"]+=1
                c["dedup3Unique" if unique_high(u3) else "dedup3Tie"]+=1
                if a==b:
                    c["sameStems"]+=1
                    c["duplicateAndBranchSame" if a//2==g else "duplicateAndBranchDifferent"]+=1
                else:
                    assert a//2!=b//2
                    c["differentStems"]+=1
                    c["distinctAndBranchMatches" if g in (a//2,b//2) else "distinctAndBranchNew"]+=1
                c["uniqueRaw3LostWhenDedup"]+=int(unique_high(r3) and not unique_high(u3))
                c["branchResolvesStemTie"]+=int(not unique_high(r2) and unique_high(r3))
    return dict(c)

def gen(a,b):
    return (a+1)%5==b

def ke(a,b):
    return (a+2)%5==b

def rescue_geometry(r):
    d=S.index(r["day"][0])
    b=B.index(r["day"][1])
    z=B.index(HOMES[d])
    offset=(B.index(r["general"])-B.index(r["hour"]))%12
    upper=[(z+offset)%12,(z+2*offset)%12,(b+offset)%12,(b+2*offset)%12]
    lower=[d//2,BE[upper[0]],BE[b],BE[upper[2]]]
    thief=[u for u,l in zip(upper,lower) if ke(l,BE[u])]
    assert len(set(thief))==1
    triple="".join(B[(thief[0]+k*offset)%12] for k in range(3))
    assert offset==r["offset"]
    assert "".join(B[u] for u in upper)==r["upper"]
    assert triple==r["triple"]
    assert B[(B.index(r["ghost_heaven"])-offset)%12]==r["ghost_earth"]==r["tomb_wood"]
    assert B[(B.index(r["rescue_heaven"])-offset)%12]==r["rescue_earth"]==r["tomb_metal"]
    assert ke(BE[B.index(r["ghost_heaven"])],d//2)
    assert ke(BE[B.index(r["rescue_heaven"])],BE[B.index(r["ghost_heaven"])])
    assert r["order_evidence"]=="UNKNOWN"
    return triple

def verify():
    a=json.loads(DATA.read_text(encoding="utf-8"))
    assert census()==a["counts"]
    for v in a["cases"]:
        d,t,q=S.index(v["day"][0]),B.index(v["hour"]),B.index(v["query"])
        x,y=stems(d,t,q)
        assert (S[x],S[y],E[BE[q]])==(v["initial"],v["rebuild"],v["branch"])
        assert scopes(x,y,BE[q])==(v["raw2"],v["raw3"],v["dedup3"])
    v=a["two_side"]
    t=B.index(v["hour"])
    d=S.index(v["day"][0])
    e,u=B.index(v["earth"]),B.index(v["heaven"])
    assert (e+B.index(v["general"])-t)%12==u
    four=[x//2 for q in (e,u) for x in stems(d,t,q)]
    assert freqs(four)==v["raw_stems"]
    assert freqs(four+[BE[e],BE[u]])==v["plus_branches"]
    s=a["support"]
    x,y=S.index(s["initial"])//2,S.index(s["rebuild"])//2
    assert gen(y,x) and not gen(x,y)
    assert ke(x,S.index(s["day"][0])//2)
    rescue_geometry(a["rescue"])
    return census()

if __name__=="__main__":
    print(verify())
