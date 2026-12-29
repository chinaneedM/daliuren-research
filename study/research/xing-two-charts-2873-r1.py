"""Printed two-plate argument. No inference about the outcome of a divination."""
from pathlib import Path
from datetime import date, timedelta
from fractions import Fraction as F
import runpy

HERE = Path(__file__).resolve().parent
R = runpy.run_path(str(HERE/"xiang-roles-check-r5.py"))
A = runpy.run_path(str(HERE/"datong-annual-2866-r1.py"))
B, C, Q, need = R["B"], R["Q"]["CYCLE"], R["Q"], R["need"]


def source():
    return R["read"]("xing-two-charts-2873-r1.json")


def shift(upper, lower):
    return (B.index(upper) - B.index(lower)) % 12


def direct(day, general, hour, order):
    diff = shift(general,hour)
    key,u,layer,_ = R["form"](day,diff)
    a = Q["analyze"](key)
    need(layer == "克" and len(a["eligible"]) == 1, "unique candidate after parity")
    first = a["eligible"]
    t = "".join(R["move"](first,i*diff) for i in range(3))
    need(day[0] == "壬" and hour == "午", "restrict general placements")
    seat = R["move"]("巳",-diff)
    need(seat in ("午","未"), "reverse")
    tags = [order[shift("巳",b)] for b in t]
    return (u, t, tags, a["raw"])


def possible(plate, targets):
    sets = []
    for (g,t) in targets:
        sets.append({day for day in C if plate[R["form"](day,shift(g,"午"))[0]] == t})
    return sets[0],sets[1],sets[0]&sets[1]


def boundaries(d):
    n,after,b,l,v,k = d["alternate"]["source43"]
    need(0 <= 100*(F(b)-F(l))/F(v) - F(k) < F(1,10000), "reported precision")
    need(15 < 24*F(k)/100 < 16, "hour only")
    annual = R["read"]("datong-annual-2866-r1.json")
    a0 = A["W"]["labels"](A["phase"](1599)[0][3])
    base = date.fromisoformat(a0[0][:10])
    need(a0[1] == C[n] == "壬午" and base == date(1599,9,24), "autumn anchor")
    old = next(t for t in A["solve"](1599,annual) if t["general"] == "辰")
    need((old["day"], old["ke"]) == tuple(d["charts"][1][1:3]), "second clock")
    need((base + timedelta(days=after-1)).isoformat() == old["stamp"][:10], "previous day")
    need((n+after, C[n+after], C[d["alternate"]["literal43"]]) == (28,"壬辰","辛卯"),
         "printed arithmetic conflict")
    day = base + timedelta(days=after)
    need(C[(day-date(2000,1,7)).days % 60] == d["day"] == d["charts"][0][1], "day")
    delta = (C.index(d["alternate"]["day"]) - C.index(d["day"])) % 60
    return [str(day+timedelta(days=x)) for x in (delta-60,0,delta)]


def verify(d=None):
    d = source() if d is None else d
    charts = d["charts"]
    need([(r[1],r[2],r[3]) for r in charts] ==
         [("壬辰","申初一刻","巳"),("辛卯","酉正三刻","辰")], "actual labels")
    dates = boundaries(d)
    need(dates == ["1599-09-14","1599-10-04","1599-11-13"], "neighbouring days")
    options = []
    order = d["order"].split()
    for i, (_, _, _, g, u, t, tags, names) in enumerate(charts):
        result = direct(d["day"],g,d["hour"],order)
        need(result == (u,t,tags,("戌卯","寅")[i]), "diagram")
        options.append([(day,h) for day in C for h in B
                        if R["form"](day,shift(g,h))[1] == u])
    need(options == [[("壬辰","午")]]*2, "unique across 720 inputs")
    alt = d["alternate"]
    need(R["form"](d["day"],shift("辰",alt["hour"]))[1] == "亥亥辰辰", "literal hour")
    need(R["table"]("壬辰1") == ["亥辰戌"]*4, "same hour and general")
    targets = [(r[3],r[5]) for r in charts]
    counts = {}
    for name,table in R["TABLES"].items():
        left,right,both = possible(table,targets)
        counts[name] = [len(left),len(right),len(both)]
        need(right == {"壬午","壬辰"}, "second")
        need(counts[name] == ([8,2,0] if name == "T" else [13,2,2]), "table count")
        need((not both and all(table[day+"2"] == "□□□" for day in right)) if name == "T"
             else both == right, "no inferred titles")
    contrasts = {}
    for day in (alt["day"],"壬午"):
        contrasts[day] = [direct(day,g,d["hour"],order) for g,t in targets]
    for day in (alt["day"],"壬午"):
        one,two = contrasts[day]
        need(one[1:3] == tuple(charts[0][5:7]) and one[3] == "戌", "false positive")
        need((two[1] == charts[1][5]) == (day == "壬午"), "change chart")
        need(one[0] != charts[0][4] and two[0] != charts[1][4], "different pairs")
    return dict(dates=dates, counts=counts, alternatives=contrasts, reverse=options)


if __name__ == "__main__":
    print(verify())
