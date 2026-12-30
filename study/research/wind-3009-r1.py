"""D8. Compare three columns by month before checking the case wording."""
from datetime import date
from itertools import combinations, product
from pathlib import Path
import runpy

C = runpy.run_path(str(Path(__file__).with_name("gengyin-charts-3004-r1.py")))
W, Z = C["W"], C["Z"]
A, N = W["D"], W["N"]
# Independent transcription. A dash means no entry located in the relevant band.
# First 風伯, then upper 風煞, then lower 風煞. CADAL06054168 scans 39-57.
SCAN = ("申未午巳辰卯寅丑子亥戌酉","寅丑子亥戌-申未午巳-卯","申未午巳辰卯寅丑子-戌-")
# Online text /六壬大全/1: first and continuation lines (not facsimile bands).
TEXT = ("申未午巳辰卯寅子子亥戌酉","寅丑子亥戌酉申午午巳辰卯","申未午巳辰卯寅丑子-戌-")
CHARTS = {
    "祈雨": ((3,),"己巳","丑","辰己 丑辰 寅巳 亥寅","寅亥申"),
    "雪": ((12,),"丁酉","卯","巳丁 卯巳 未酉 巳未","丑巳巳"),
    "鸠": C["CASES"]["闻鸠"],
}


def series(start,step=-1):
    if step not in (-1,0,1):
        raise ValueError("step")
    return "".join(Z[(Z.index(start)+step*i)%12] for i in range(12))


def errors(observed,expected):
    return tuple(i for i,(x,y) in enumerate(zip(observed,expected,strict=True),1) if x!=y)


def fit(row):
    trial = [(len(errors(row,series(z,s))),z,s) for z in Z for s in (-1,0,1)]
    minimum = min(item[0] for item in trial)
    return [x for x in trial if x[0]==minimum]


def support(*rows):
    return {(m,z) for row in rows for m,z in enumerate(row,1) if z!="-"}


def pairs(rows):
    # Compare annotations even if alignment into "upper" vs "lower" is lost.
    actual = support(*rows)
    results=[]
    for a,b in combinations(Z,2):
        expected = support(series(a),series(b))
        results.append((len(actual^expected),a,b,len(actual-expected),len(expected-actual)))
    return [r for r in results if r[0]==min(x[0] for x in results)]


def cross(bo,sha):
    # Snow and rain are the constraints. Read a month for the dove only after fitting.
    return [(a,b,tuple(m for m in (4,5) if bo[a][m-1]=="未" and sha[b][m-1]=="巳"))
            for a,b in product(bo,sha)
            if bo[a][2]==bo[a][11]=="未" and sha[b][11]=="酉"]


def match():
    return cross({"固定":series("未",0),"申":series("申"),"寅":series("寅")},
                 {"申":series("申"),"寅":series("寅")})


def above(z,g,h):
    return Z[(Z.index(z)+Z.index(g)-Z.index(h))%12]


def dates():
    for title,anchor,gz,n in (("雪",date(1638,1,15),"乙未",3),
                              ("祈雨",date(1638,4,14),"甲子",6)):
        day=anchor.toordinal()
        assert A["label"](day)[1]==gz
        assert A["label"](day+n-1)[1]==CHARTS[title][1]
        yield title,day+n-1


def timeline():
    w = A["D"]["winter"](1638)
    d = A["D"]["YEAR"]/24
    old=A["annual"](1637)
    new=A["annual"](1638)
    for (name,n),i in zip(dates(),(1,7),strict=True):
        solar = (old["丑"],old["子"]) if i==1 else (new["戌"],new["酉"])
        edges = ((w+d*(i-1),w+d*(i+1)),solar,(w+d*i,w+d*(i+2)))
        yield name,A["label"](n)[:2],tuple(tuple(A["label"](x)[0] for x in e) for e in edges),tuple(
            lo<n and n+1<hi for lo,hi in edges)


if __name__=="__main__":
    for rows in (SCAN,TEXT):
        print([fit(r) for r in rows],pairs(rows[1:]))
    print("case fit",match())
    for title,case in CHARTS.items():
        print(title,C["invert"](case))
    for item in timeline():
        print(*item)
