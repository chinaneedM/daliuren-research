"""Exact rational replay of the already recorded 2196 rate table.
Research only: fixed epoch and conditional coordinate conventions.
"""
from pathlib import Path
from fractions import Fraction as F
import json
BASE=Path(__file__).resolve().parents[1]/"data"
def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))
def starts(pairs):
    a=F(0); out={}
    for m,w in pairs:
        out[m]=a
        a+=F(w)
    return out,a
def convert(x,C,R,r):
    A=C/4
    q=x//A
    z=x-q*A
    if q%2==0:
        n=max(i for i,v in enumerate(R) if v<=z)
        return q*A+n+(z-R[n])/r[n]
    n=z//1
    return q*A+R[n]+(z-n)*r[n]
def projection(d,a):
    C=F(d["cycle"])
    s,total=starts(d["red_mansion_widths"])
    assert total==C
    R=list(map(F,d["R"])); r=list(map(F,d["rate"]))
    w=F(d["w"])
    first=s["虚"]+F(d["center"])-C/24
    lookup={p:(m,F(v)) for p,m,v in a["mansion_bounds"]}
    out=[]
    for i,p in enumerate(d["order"]):
        x=(first+i*C/12)%C
        m,v=lookup[p]
        red=x-s[m]
        assert 0<=red<F(dict(d["red_mansion_widths"])[m])
        yellow=convert(x-w,C,R,r)-convert(s[m]-w,C,R,r)
        out.append((p,red,yellow,v))
    return out
def opposition(d,a,change=F(0)):
    s,C=starts(a["mansion_widths"])
    assert C==F(d["cycle"])
    b={p:s[m]+F(v) for p,m,v in a["mansion_bounds"]}
    b["丑"]+=change
    return [((b[q]-b[p])%C)-C/2 for p,q in zip(d["order"][:6],d["order"][6:],strict=True)]
def verify():
    d=read("equatorial-station-2923-r1.json")
    a=read("datong-annual-2866-r1.json")
    text=(BASE.parent.parent/d["source_rates"]).read_text(encoding="utf-8")
    assert ", ".join(d["R"]) in text and ", ".join(d["rate"]) in text
    rows=projection(d,a)
    assert [v[1] for v in rows]==list(map(F,d["expected_red"]))
    assert [f"{float(v[2]):.6f}" for v in rows]==d["expected_yellow_6dp"]
    assert max(abs(v[2]-v[3]) for v in rows)<F(".004")
    assert abs(rows[-1][2]-F("3.7685"))<F(".0001")
    assert abs(rows[-1][2]-F("2.7685"))>F(1)
    for k,c in (("standard",F(0)),("lower",F(-1)),("later_read",F(".2"))):
        assert opposition(d,a,c)==list(map(F,d["opposite_residuals"][k]))
    C=F(d["cycle"])
    assert C/24==F("15.2190625")
    assert F("11.35")+6-C/24==F("2.1309375")
    assert F("11.35")+6-F("15.2290625")!=F("2.1309375")
    return {"bounds":len(rows),"dou":f"{float(rows[-1][2]):.6f}","max_error":float(max(abs(v[2]-v[3]) for v in rows))}
if __name__=="__main__":
    print(json.dumps(verify(),ensure_ascii=True))
