"""Conditional full-year Datong reconstruction; research only."""
import json
from pathlib import Path
from datetime import date, datetime, timedelta
from fractions import Fraction as F
from itertools import accumulate
import runpy

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/"data/datong-annual-2866-r1.json"
W=runpy.run_path(str(ROOT/"research/datong-ingress-2865-r1.py"))
P=W["p"]
def Q(n):
    return n-F(n,10**8)*(4870600-22100*n-27*n*n)

def phase(year):
    a=W["phase"](year)
    w=a["w"]
    t=[w,w+F("88.909225"),w+F("182.62125"),w+F("276.333275"),w+F("365.2425")]
    n=[int(v)-int(u) for u,v in zip(t,t[1:])]
    m=list(map(F,["1.051085",".999703" if n[1]==93 else "1",".951516","1.000505" if n[3]==88 else "1","1.051085"]))
    night=[a["wy"]+i*a["q"]-(v%1)*r for i,(v,r) in enumerate(zip(t,m))]
    return t,n,night

def coordinates(data):
    widths=[F(v) for _,v in data["mansion_widths"]]
    assert sum(widths)==F("365.2575")
    starts=dict(zip([m for m,_ in data["mansion_widths"]],[F(0)]+list(accumulate(widths))))
    return {b:starts[m]+F(v) for b,m,v in data["mansion_bounds"]}

def solve(year,data,reverse=True):
    t,N,night=phase(year)
    out=[]
    for i,nmax in enumerate(N):
        f=[P,Q,Q,P][i]
        def g(n):
            return f(nmax)-f(nmax-n) if reverse and i in (1,3) else f(n)
        delta=(night[i+1]-night[i]-g(nmax))/nmax
        for b,target in coordinates(data).items():
            if not night[i]<=target<night[i+1]:
                continue
            for n in range(nmax):
                lo=night[i]+g(n)+delta*n
                hi=night[i]+g(n+1)+delta*(n+1)
                if lo<=target<hi:
                    v=t[i]//1+n+(target-lo)/(hi-lo)
                    stamp,day,ke=W["labels"](v)
                    out.append(dict(year=year,general=b,quarter=i,days_after=n,stamp=stamp,day=day,ke=ke,night=lo,daily_motion=hi-lo,raw_rate=g(n+1)-g(n),day_correction=delta))
                    break
    assert len(out)==12
    return out

def verify(data=None):
    data=data or json.loads(D.read_text(encoding="utf-8"))
    rows=[r for y in data["years"] for r in solve(y,data)]
    assert len(rows)==len(data["rows"])==84
    assert [[y,phase(y)[1]] for y in data["years"]]==data["quarter_day_counts"]
    lookup={(r["year"],r["general"]):r for r in rows}
    for a,b in zip(rows,data["rows"]):
        for k in ("year","general","quarter","days_after","stamp","day","ke"):
            assert a[k]==b[k],(k,a,b)
        for k in ("night","daily_motion","raw_rate","day_correction"):
            assert abs(float(a[k])-b[k])<1e-8,(k,a,b)
    nr=0
    for r in data["controls"]:
        a=lookup[r["year"],r["general"]]
        assert (a["stamp"],a["day"],a["ke"])==(r["stamp"],r["day"],r["ke"])
        b=next(x for x in solve(r["year"],data,False) if x["general"]==r["general"])
        assert {k:b[k] for k in ("day","ke","stamp")}==r["without_reversal"]
        nr+=int((b["day"],b["ke"])==(r["day"],r["ke"]))
    assert nr==data["no_reverse_matches"]
    h=data["holdout_1524"]
    assert lookup[1524,"戌"]["day"]==h["observed_ingress_ganzhi"]=="庚戌"
    w=F(".06")+(1524-1281)*F("365.2425")+6*F("365.2425")/24
    stamp,day,ke=W["labels"](w)
    assert (stamp,day,ke)==tuple(h["equinox"][k] for k in ("stamp","day","ke"))
    assert day=="甲辰"
    assert (date.fromisoformat(lookup[1524,"戌"]["stamp"][:10])-date.fromisoformat(stamp[:10])).days==6
    n=0
    for r in data["case_comparison"]:
        start=datetime.fromisoformat(r["civil"])+timedelta(hours=2*W["B"].index(r["hour"])-1)
        def get(t):
            return max((a for a in rows if datetime.fromisoformat(a["stamp"])<=t),key=lambda a:a["stamp"])["general"]
        gs=list(dict.fromkeys(get(t) for t in (start,start+timedelta(hours=2,microseconds=-1))))
        assert gs==r["conditional_fixed"]
        n+=int(gs==[r["expected"]])
    assert n==data["case_counts"]["fixed_match"]==7
    return dict(rows=len(rows),controls=len(data["controls"]),fixed_matches=n,holdout_days=6)

if __name__=="__main__":
    print(verify())
