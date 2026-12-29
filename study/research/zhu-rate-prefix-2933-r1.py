"""Partial facsimile prefix and dependency coverage; no change to production or old models."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_right
import json
import runpy
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"data"
M=runpy.run_path(str(HERE/"zhu-yellow-proxy-2929-r1.py"))
E=M["E"]
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def prefix(d):
    a=read("equatorial-station-2923-r1.json")
    r=d["rows"]
    assert [v["i"] for v in r]==list(range(23))
    assert r[0]["redAccum"] is None
    R=[F(0)]+[F(v["redAccum"],10000) for v in r[1:]]
    rates=[F(v["redRate"],10000) for v in r]
    oldR=list(map(F,a["R"])); oldRate=list(map(F,a["rate"]))
    out=dict(shared_rate=sum(x==y for x,y in zip(rates[:8],oldRate[:8])),
             shared_accum=sum(x==y for x,y in zip(R[1:8],oldR[1:8])),
             provisional_rate=sum(x==y for x,y in zip(rates[8:],oldRate[8:23])),
             provisional_accum=sum(x==y for x,y in zip(R[8:],oldR[8:23])),
             adjacent_closure=sum(y-x==q for x,y,q in zip(R,R[1:],rates)))
    assert out==d["expected_prefix_matches"]
    assert [x["grade"] for x in r]==["SHARED_PREFIX_READ"]*8+["LV_SINGLE_PAGE_PROVISIONAL"]*15
    return out
def endpoint_indices(y):
    p=M["Proxy"]()
    w=E["winter"](y,p.d); offset=p.s[w[6]]+w[7]
    def idx(x):
        A=p.C/4
        q=x//A
        z=x-q*A
        return bisect_right(p.R,z)-1 if q%2==0 else z//1
    def pair(m,v):
        return idx(p.s[m]-offset),idx(p.s[m]+v-offset)
    widths=[(m,*pair(m,v)) for m,v in zip(p.m,p.width,strict=True)]
    bounds=[(b,*pair(m,F(v))) for b,m,v,_ in p.d["bounds"]]
    return widths,bounds
def coverage(y,limit):
    w,b=endpoint_indices(y)
    all_indices=[i for _,a,c in w+b for i in (a,c)]
    good=[i for i in all_indices if i<=limit]
    return dict(limit=limit,widths="".join(m for m,i,j in w if max(i,j)<=limit),
                bounds="".join(m for m,i,j in b if max(i,j)<=limit),
                endpointCount=len(good),totalEndpoints=len(all_indices),uniqueIndices=sorted(set(good)))
def legacy(d):
    a=read("datong-ingress-2865-r1.json")
    b=read("datong-annual-2866-r1.json")
    c=read("solar-boundary-time-2920-r1.json")
    old=a["parameters"]["rate_table"][7]
    e=d["legacy"]
    assert old[0]==7 and F(old[1])==F(e["threshold"]) and F(old[2])==F(e["legacy"])
    assert F(d["rows"][7]["redRate"],10000)==F(e["new_read"])
    years={(v["year"],v["epoch"]) for v in a["results"]}
    years.update((y,1281) for y in b["years"]+[1525])
    # The 2921 dates are a subset of these years; their model shares the 1281 phase.
    assert len(years)==e["pair_count"]
    inputs=[10-F(".015")*(y+k-ep) for y,ep in years for k in (0,1)]
    assert [min(inputs),max(inputs)]==list(map(F,e["legacy_range"]))
    assert sum(v>=F(e["threshold"]) for v in inputs)==e["affected"]
    return dict(pairs=len(years),affected=e["affected"])
def verify():
    d=read("zhu-rate-prefix-2933-r1.json")
    x=prefix(d)
    for row in d["coverage"]:
        assert [coverage(row["year"],v["limit"]) for v in row["limits"]]==row["limits"]
    l=legacy(d)
    return dict(prefix=x,legacy=l,coverage=d["coverage"])
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
