"""Three different columns in the Daquan fenye chapter. No operational chart imports."""
from collections import Counter
from datetime import date, timedelta
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
W = runpy.run_path(str(HERE / "datong-holdout-2867-r1.py"))
M, D = W["M"], W["D"]
Q = runpy.run_path(str(HERE / "datong-pingqi-2864-r1.py"))
TARGET = M["coordinates"](D)
E = Q["EPOCH"]
ORDER = "子亥戌酉申未午巳辰卯寅丑"


def read():
    return json.loads((HERE.parent/"data/daquan-stations-2870-r1.json").read_text(encoding="utf-8"))


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def arcs(d):
    names, widths = d["mansion_order"], d["numbered_degrees"]
    need(len(names) == len(set(names)) == len(widths) == 27 and sum(widths) == 338, "degrees")
    start, x = {}, 0
    for name, width in zip(names,widths):
        start[name] = x
        x += width+1
    positions = [start[r[4]]+r[5] for r in d["table"]]
    return [(positions[(i+1)%12]-v)%x for i,v in enumerate(positions)]


@lru_cache(maxsize=256)
def quadrants(year):
    t, nn, night = M["phase"](year)
    out = {}
    for i,n in enumerate(nn):
        func = M["Q"] if i in (1,2) else M["P"]
        out[i] = (int(t[i]),n,night[i],(night[i+1]-night[i]-func(n))/n,func)
    return out


def night_at(year,i,k):
    base,n,zero,adjust,f = quadrants(year)[i]
    need(0 <= k <= n, "outside a quarter")
    return zero+k*adjust+(f(n)-f(n-k) if i in (1,3) else f(k))


def bounds(y, branch, v):
    i = ORDER.index(branch)
    term = (3+2*i)%24
    year = y+(branch == "丑")
    need(Q["T"][term] == v[1], "term")
    j = (Q["qi"](year,term)[0].date()-E).days - v[2]
    return year,j


def exact(year,b,j):
    # Compare two midnights, independent of the timestamp string rounded to seconds.
    i = ("丑子亥戌酉申未午巳辰卯寅".index(b))//3
    base,n,*_ = quadrants(year)[i]
    k = j-base
    return night_at(year,i,k) <= TARGET[b] < night_at(year,i,k+1)


def survey(d, shift=0):
    rows = d["table"]
    hist = Counter()
    hits, full, robust = [], [], []
    lo,hi = d["calendar_test"]["period"]
    for y in range(lo,hi+1):
        clean = anchor = 0
        extra = []
        for v in rows:
            b = v[0]
            year,j = bounds(y,b,v)
            j += shift
            same = exact(year,b,j)
            anchor += same
            if v[3]:
                extra.append(same or exact(year,b,j-1))
            else:
                clean += same
        hist[clean] += 1
        if clean == 10:
            hits.append(y)
            if all(extra):
                robust.append(y)
        if anchor == 12:
            full.append(y)
    return dict(exact10=hits, truncated12=full, within_one_for_odd=robust,
                histogram=dict(sorted(hist.items())))


def compare_year(d,y):
    by = {r["general"]:r for r in M["solve"](y,D)}
    by["丑"] = next(r for r in M["solve"](y+1,D) if r["general"] == "丑")
    rows = []
    for v in d["table"]:
        b = v[0]
        year,j = bounds(y,b,v)
        actual = date.fromisoformat(by[b]["stamp"][:10])
        anchor = E + timedelta(days=j)
        need(exact(year,b,j) == (actual == anchor), "calendar and midnight agree")
        need(exact(year,b,(actual-E).days), "verify the computed day")
        rows.append((b,anchor.isoformat(),actual.isoformat(),(anchor-actual).days))
    return rows


def external(d):
    by = {r[0]:r for r in d["table"]}
    out = []
    for (v,stamp),b in zip(W["observed"](W["read"]()),W["GENERALS"],strict=True):
        day = date.fromisoformat(stamp)
        year,j = bounds(day.year,b,by[b])
        dated = E+timedelta(days=j)
        need(exact(year,b,(day-E).days),"inscribed day")
        out.append((b,stamp,dated.isoformat(),(dated-day).days))
    return out


def consistency(d, free=True):
    # Days of twelve consecutive jie, and the following lichun. The fractional
    # time of the first jie may range over the whole day.
    step = Q["YEAR"]/12
    table = d["table"]
    cuts = sorted({F(0), F(1)} | {(-i*step)%1 for i in range(13)})
    mismatches = Counter()
    for lo,hi in zip(cuts,cuts[1:]):
        for a,b,c in product(range(1+int(free)),repeat=3):
            # The two lichun exceptions in adjacent years can vary separately.
            tails = {0:a,9:b,12:c}
            starts = [(lo+i*step)//1 - table[i%12][2] - tails.get(i,0) for i in range(13)]
            gaps = [v-u for u,v in zip(starts,starts[1:])]
            mismatches[sum(g != r[6] for g,r in zip(gaps,table,strict=True))] += 1
    return mismatches


def annual_intervals(d, y):
    ordinary = d["table"]
    starts = [bounds(y,v[0],v)[1] for v in ordinary]
    starts.append(bounds(y+1,"子",ordinary[0])[1])
    return [b-a for a,b in zip(starts,starts[1:])]


def verify(d=None):
    d = read() if d is None else d
    rows = d["table"]
    need("".join(r[0] for r in rows) == ORDER and [r[0] for r in rows if r[3]] == ["子","卯"],
         "order and fractional exceptions")
    need([r[6] for r in rows] == [30,32,33,31,30,30,32,32,33,29,27,27], "days")
    need(arcs(d) == [32,32,33,30,28,29,30,33,32,30,29,27], "arc widths")
    need(d["calendar_test"]["period"] == [1500,1699], "fixed range")
    trial = survey(d)
    need(trial['exact10'] == [1636,1640,1644,1648] and
         trial['truncated12'] == [1640,1644,1648], "eligibility")
    need([x[-1] for x in external(d)] == [2,1,1]+[2]*9, "1524 inscription")
    need([x[-1] for x in compare_year(d,1644)] == [0]*12, "1644")
    need(annual_intervals(d,1644) == [30,32,33,31,30,30,31,33,32,29,27,27], "days across jie")
    for free in (False,True):
        counts = consistency(d,free)
        need(min(counts) == 3 and sum(counts.values()) == (104 if free else 13), "phase")
    return trial


if __name__ == "__main__":
    d = read()
    print(verify(d))
    print(external(d))
    for y in (1524,1599,1644):
        print(y,[(a,delta) for a,b,c,delta in compare_year(d,y)])
