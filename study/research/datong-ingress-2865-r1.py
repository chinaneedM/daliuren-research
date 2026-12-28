"""Research-only Datong winter arc: exact rational day and mansion coordinates."""
from datetime import date, datetime, timedelta
from fractions import Fraction as F
from pathlib import Path
import json

PATH = Path(__file__).resolve().parents[1] / "data/datong-ingress-2865-r1.json"
B = "子丑寅卯辰巳午未申酉戌亥"
S = "甲乙丙丁戊己庚辛壬癸"
E = date(1280, 12, 21)
RATES = [(0,F("0"),F("1.0865")),(1,F("1.0865"),F("1.0863")),(2,F("2.1728"),F("1.0860")),(3,F("3.2588"),F("1.0857")),(4,F("4.3445"),F("1.0849")),(5,F("5.4294"),F("1.0843")),(6,F("6.5137"),F("1.0833")),(7,F("7.5970"),F("1.0822"))]
BOUND = {"丑":F("13.3585"),"子":F("42.0238"),"亥":F("72.7366")}

def yellow(r):
    if not 0 <= r < F("8.6792"):
        raise ValueError("outside recovered local rate rows")
    i,a,rate = max((x for x in RATES if x[1] <= r),key=lambda x:x[1])
    return i+(r-a)/rate

def p(n):
    return n + F(n,100000000)*(5133200-24600*n-31*n*n)

def phase(year,epoch=1281):
    w = F(".06")+(year-1281)*F("365.2425")
    s = w+F("88.909225")
    su = s+F("93.712025")
    r = 10-F(".015")*(year-epoch)
    wy = yellow(r)
    next_y = yellow(r-F(".015"))
    q = (F("365.2575")+next_y-wy)/4
    n = s//1-w//1
    night0 = wy-(w%1)*F("1.051085")
    night1 = wy+q-(s%1)*(F(".999703") if su//1-s//1==93 else F(1))
    delta = (night1-night0-p(n))/n
    return dict(w=w,s=s,n=n,r=r,wy=wy,q=q,night0=night0,night1=night1,delta=delta)

def labels(t):
    civil = E+timedelta(days=t//1)
    stamp = datetime.combine(civil,datetime.min.time())+timedelta(seconds=int((t%1)*86400))
    j = (civil-date(2000,1,7)).days%60
    h = int(t%1*24)
    u = t%1*24-h
    ke = ("夜" if h==23 else "")+B[((h+1)//2)%12]+("初" if h%2 else "正")+"初一二三四"[int(u*F(25,6))]+"刻"
    return stamp.isoformat(),S[j%10]+B[j%12],ke

def cross(year,general,epoch=1281):
    a = phase(year,epoch)
    b = BOUND[general]
    for n in range(a["n"]):
        lo = a["night0"]+p(n)+a["delta"]*n
        hi = a["night0"]+p(n+1)+a["delta"]*(n+1)
        if lo <= b < hi:
            t = a["w"]//1+n+(b-lo)/(hi-lo)
            stamp,day,ke = labels(t)
            return dict(stamp=stamp,day=day,ke=ke,n=n,night=lo,daily_motion=hi-lo,t=t)
    raise ValueError("outside validated winter arc")

def verify(data=None):
    data = data or json.loads(PATH.read_text(encoding="utf-8"))
    assert [(i,str(a),str(r)) for i,a,r in RATES] == [(i,str(F(a)),str(F(r))) for i,a,r in data["parameters"]["rate_table"]]
    assert BOUND == {k:F(v) for k,v in data["parameters"]["boundary_from_ji_start"].items()}
    for r in data["results"]:
        q = cross(r["year"],r["general"],r["epoch"])
        assert tuple(q[k] for k in ("stamp","day","ke","n")) == tuple(r[k] for k in ("stamp","day","ke","n"))
        assert abs(float(q["night"])-r["night"])<1e-8
        assert abs(float(q["daily_motion"])-r["daily_motion"])<1e-8
        assert abs(float(q["t"]%1)-r["day_fraction"])<1e-8
    for r in data["controls"]:
        good = cross(r["year"],r["general"],1281)
        bad = cross(r["year"],r["general"],1384)
        assert (good["stamp"],good["day"],good["ke"]) == (r["reconstructed"],r["record_day"],r["record_ke"])
        assert (bad["stamp"],bad["day"],bad["ke"]) == (r["naive_epoch_stamp"],r["naive_epoch_day"],r["naive_epoch_ke"])
        assert bad["day"] != good["day"]
        assert abs(float((good["t"]-bad["t"])*24)-r["advance_hours"])<1e-7
    for r in data["case_comparison"]:
        for opt in r["conditional_ingress"]:
            z = cross(r["year"],"子",opt["epoch"])
            h = cross(r["year"],"亥",opt["epoch"])
            assert z["stamp"]==opt["previous_boundary"] and h["stamp"]==opt["next_boundary"]
            assert z["stamp"] < r["reference_interval"][0] < r["reference_interval"][1] < h["stamp"]
            assert opt["generals"]==["子"]
    a = phase(1599)
    x = cross(1599,"亥")
    for actual,expected in [(a["r"],5.23),(a["wy"],4.816204),(a["night0"],4.632265),(a["q"],91.3109185),(x["night"],71.851091)]:
        assert abs(float(actual)-expected)<1e-6
    # The historical row's uncorrected rate also falls inside the same ke interval.
    raw_t = a["w"]//1+x["n"]+(BOUND["亥"]-x["night"])/(p(x["n"]+1)-p(x["n"]))
    assert labels(raw_t)[2] == "戌正三刻"
    return dict(controls=len(data["controls"]),conditions=len(data["results"]),cases=len(data["case_comparison"]))

if __name__=="__main__":
    print(verify())
