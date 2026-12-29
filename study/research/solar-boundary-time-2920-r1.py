"""Historical variant and bounded-motion countermodels; not production."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime
import json
import runpy
BASE=Path(__file__).resolve().parents[1]
M=runpy.run_path(str(BASE/"research/datong-annual-2866-r1.py"))
W=M["W"]
def read(name):
    return json.loads((BASE/"data"/name).read_text(encoding="utf-8"))
def crossing(year,bound):
    a=W["phase"](year); p=W["p"]
    for n in range(a["n"]):
        lo=a["night0"]+p(n)+a["delta"]*n
        hi=a["night0"]+p(n+1)+a["delta"]*(n+1)
        if lo<=bound<hi:
            t=a["w"]//1+n+(bound-lo)/(hi-lo)
            return t,W["labels"](t)
    raise ValueError("outside previous winter arc")
def rates(years):
    out=[]
    for y in years:
        _,N,night=M["phase"](y)
        for i,nmax in enumerate(N):
            f=[M["P"],M["Q"],M["Q"],M["P"]][i]
            def g(n):
                return f(nmax)-f(nmax-n) if i in (1,3) else f(n)
            delta=(night[i+1]-night[i]-g(nmax))/nmax
            out.extend(g(n+1)-g(n)+delta for n in range(nmax))
    return out
def intervals(order,coords,cycle):
    return [(coords[order[(i+1)%12]]-coords[b])%cycle for i,b in enumerate(order)]
def mean_bad(order,values,widths,lo,hi,rounded):
    bad=[]
    T=F("365.2425")/12
    for i,b in enumerate(order):
        dt=T+values[(i+1)%12]-values[i]
        minimum,maximum=widths[i]/hi,widths[i]/lo
        possible=dt+1>minimum and dt-1<maximum if rounded else minimum<=dt<=maximum
        if not possible:
            bad.append(b+"→"+order[(i+1)%12])
    return bad
def angle_bounds(order,values,coords,cycle,lo,hi,rounded):
    assert min(values)>=0
    r=[(coords[b]-coords[order[0]])%cycle-i*cycle/12 for i,b in enumerate(order)]
    return max(lo*v-x for v,x in zip(values,r,strict=True)),min(hi*(v+int(rounded))-x for v,x in zip(values,r,strict=True))
def close_number(a,b,tolerance=F("0.000001")):
    assert abs(a-F(b))<=tolerance,(a,b)
def verify():
    d=read("solar-boundary-time-2920-r1.json")
    old=read("datong-annual-2866-r1.json")
    assert next(x[2] for x in old["mansion_bounds"] if x[0]=="丑")==d["variant"]["standard"]
    bounds=(F("9.59")+F(d["variant"]["standard"]),F("9.59")+F(d["variant"]["alternate"]))
    assert bounds[0]-bounds[1]==1
    for y,base,bd,bk,alt,ad,ak,hours in d["sensitivity"]:
        t,a=crossing(y,bounds[0]); s,b=crossing(y,bounds[1])
        for v,stamp,day,ke in ((a,base,bd,bk),(b,alt,ad,ak)):
            assert v[1:]==(day,ke)
            assert abs((datetime.fromisoformat(v[0])-datetime.fromisoformat(stamp)).total_seconds())<=1
        assert bd!=ad
        close_number((t-s)*24,hours,F("0.000006"))
    H=runpy.run_path(str(BASE/"research/datong-holdout-2867-r1.py"))
    r,day=list(H["observed"](H["read"]()))[10]
    assert r["month"]==11 and r["station"]=="星紀"
    c=[day,r["ganzhi"],r["hour"]+r["ke"]+"刻"]
    v=next(r for r in old["controls"] if r["year"]==1600 and r["general"]=="丑")
    assert [c,[v["stamp"][:10],v["day"],v["ke"]]]==d["variant"]["case_recorded"]
    for y,c in zip(d["variant"]["case_control_years"],d["variant"]["case_recorded"],strict=True):
        _,a=crossing(y,bounds[0]); _,b=crossing(y,bounds[1])
        assert [a[0][:10],a[1],a[2]]==c
        assert b[0][:10]!=c[0]
    row=d["variant"]["ming_1599_case"]
    assert F(row["midnight"])>F(d["variant"]["alternate"])
    assert 0<(F(d["variant"]["standard"])-F(row["midnight"]))/F(row["rate"])<1
    rr=rates([x[0] for x in d["sensitivity"]]); lo,hi=map(F,d["rate_bound"])
    assert len(rr)==d["daily_rate_control"]["count"]
    assert lo<min(rr)<=max(rr)<hi
    close_number(min(rr),d["daily_rate_control"]["min_approx"],F("0.000000001"))
    close_number(max(rr),d["daily_rate_control"]["max_approx"],F("0.000000001"))
    a=read("cross-art-solar-stations-2916-r1.json")
    e=read("solar-station-early-late-2919-r1.json")
    tables=dict(L=[F(x,12) for x in a["expected"]["elapsed_shichen"]],
                W=list(map(F,a["wy_days"])),M=list(map(F,a["sanming_time_days"])),
                C=list(map(F,a["sanming_chen_days"])))
    tables.update({k:list(map(F,v)) for k,v in e["older"].items()})
    order=d["order"]; assert order==a["order"]==e["order"]
    coords=M["coordinates"](old); cycle=F(old["cycle"])
    alt=dict(coords);alt["丑"]-=1
    for k,c in (("base",coords),("alt",alt)):
        widths=intervals(order,c,cycle)
        assert sum(widths)==cycle
        assert widths==list(map(F,d["widths_"+k]))
        bad={name:mean_bad(order,table,widths,lo,hi,name!="L") for name,table in tables.items()}
        assert bad==d["mean_time_bad_"+k],bad
    for name,table in tables.items():
        if min(table)<0:
            assert name=="G";continue
        l,u=angle_bounds(order,table,coords,cycle,lo,hi,name!="L")
        assert l>u
        for a,b in zip((l,u),d["equal_angle_base_bounds"][name],strict=True):
            close_number(a,b)
    return dict(years=len(d["sensitivity"]),rates=len(rr),tables=len(tables),angle_rejected=6)
if __name__=="__main__":
    print(verify())
