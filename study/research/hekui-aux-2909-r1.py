"""Research-only fixed-noble auxiliary plate comparison."""
from pathlib import Path
import json
S="甲乙丙丁戊己庚辛壬癸"
B="子丑寅卯辰巳午未申酉戌亥"
G=("贵人","螣蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴","天后")
HOMES="寅辰巳未巳未申戌亥丑"
DATA=Path(__file__).resolve().parents[1]/"data"/"hekui-aux-2909-r1.json"

def earth(n,o):
    return (n-o)%12
def direction(e):
    return 1 if e in (11,0,1,2,3,4) else -1
def general(n,o,q):
    return G[((q-n)*direction(earth(n,o)))%12]
def census():
    c=dict(same=0,flip=0,bothForward=0,bothReverse=0,forwardToReverse=0,reverseToForward=0)
    flips=[]
    for g in range(12):
        count=0
        for t in range(12):
            for n in range(12):
                a=direction(earth(n,g-t))
                b=direction(earth(n,10-t))
                c["same" if a==b else "flip"]+=1
                c["bothForward" if a==b==1 else "bothReverse" if a==b==-1 else "forwardToReverse" if a==1 else "reverseToForward"]+=1
                count+=int(a!=b)
                # A fixed earth location instead of a fixed heavenly branch preserves direction.
                assert earth((earth(n,g-t)+10-t)%12,10-t)==earth(n,g-t)
        flips.append(count)
    return c,flips

def verify():
    d=json.loads(DATA.read_text(encoding="utf-8"))
    c,flips=census()
    assert c==d["expected"] and flips==d["flip_by_general"]
    w=d["case_wuzi"]
    t,g=B.index(w["hour"]),B.index(w["general"])
    o,a=(g-t)%12,(10-t)%12
    assert (o,a)==(w["base_offset"],w["aux_offset"])
    match="".join(B[n] for n in range(12) if general(n,o,B.index(w["source_snake"]))=="螣蛇")
    assert match==w["all_matching_nobles"]
    assert not any(n in match for n in w["conventional_nobles"])
    for n,be,bd,bs,ae,ad,ats in w["rows"]:
        i=B.index(n)
        assert (B[earth(i,o)],direction(earth(i,o)),B[(i+direction(earth(i,o)))%12])==(be,bd,bs)
        assert (B[earth(i,a)],direction(earth(i,a)),B[(i+direction(earth(i,a)))%12])==(ae,ad,ats)
    assert [B[t],B[(t+o)%12],B[earth(t,o)]]==w["time_refs"]
    assert w["order_gate"]=="UNKNOWN"
    w=d["case_guihai"]
    o=(B.index(w["general"])-B.index(w["hour"]))%12
    n=B.index(w["noble"])
    assert (B[earth(n,o)],direction(earth(n,o)))==(w["earth"],w["direction"])
    assert all(general(n,o,B.index(q))==v for q,v in w["pairs"])
    for v in d["day_roles"]:
        s=S.index(v["day"][0]); b=B.index(v["day"][1])
        o=(B.index(v["general"])-B.index(v["hour"]))%12
        p=2*(s%5); z=B.index(HOMES[s])
        assert S[p]==v["initial_origin"]
        assert "".join(B[i%12] for i in (z+o,z+2*o,b+o,b+2*o))==v["upper"]
        for e,u,es,us in (v["base"],v["attack"]):
            i,j=B.index(e),B.index(u)
            assert (i+o)%12==j
            assert (S[(p+i)%10],S[(p+j)%10])==(es,us)
        assert v["base"][2 if v["day_role"]=="earth" else 3]==v["day"][0]
        assert all((S.index(v["attack"][k])//2+2)%5==S.index(v["base"][k])//2 for k in (2,3))
    return c,flips
if __name__=="__main__":
    print(verify())
