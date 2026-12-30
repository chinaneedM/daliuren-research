"""A01458 images 45–49. Separate inferred dates from manuscript readings."""
from pathlib import Path
import runpy

M = runpy.run_path(str(Path(__file__).with_name("moon-lodges-2978-r1.py")))
E = runpy.run_path(str(Path(__file__).with_name("erfan-2983-r1.py")))
BELT, HOUSE, Q = M["BELT"], M["HOUSE"], E["Q"]
FIRST = "室奎毕觜参鬼张角氐心斗虚"
# Each integer is the start of a consecutive triple. Ambiguous numerals
# do not contribute to the primary evaluation. Keep 10 子, including 29.
ROWS = (
    (5,12,19,26), (3,10,17,None), (1,8,15,None),
    (5,12,19,26), (3,10,17,24), (1,8,None,22),
    (5,12,19,26), (3,10,17,24), (1,8,15,None),
    (5,12,19,27), (3,10,17,24), (1,8,15,22),
)
BRANCHES = E["ORDER"]
Z = Q["BRANCHES"]


def dates(start, palace_start=False, days=28):
    if start not in BELT or days not in (28,29,30):
        raise ValueError("bad lodge or window")
    if palace_start:
        start = next(s for s in BELT if HOUSE[s] == HOUSE[start])
    i = BELT.index(start)
    return "".join(BELT[(i+n)%28] for n in range(days))


def score(row, line):
    # Directional check: all listed dates must be covered, no inference about
    # omitted days 29 and 30. Slot 29 in month 10 is always checked.
    if len(line) < max(i+2 for i in row if i is not None):
        raise ValueError("window ends before listed day")
    return {b:sum(HOUSE[line[i-1+n]] == b for n in range(3))
            for i,b in zip(row,BRANCHES) if i is not None}


def invert(row):
    by_lodge = {s:score(row,dates(s,days=30)) for s in BELT}
    best = max(sum(v.values()) for v in by_lodge.values())
    return "".join(s for s,v in by_lodge.items() if sum(v.values()) == best), best


def totals(lines, rows=ROWS):
    if len(lines) != len(rows):
        raise ValueError("need one start per month")
    hits = [x for row,line in zip(rows,lines) for x in score(row,line).values()]
    return sum(hits), 3*len(hits), hits.count(3), len(hits)


def models():
    return {
        "literal":[dates(s,days=30) for s in FIRST],
        "palace":[dates(s,True,30) for s in FIRST],
        "six":[M["month"](m) for m in range(1,13)],
        "quarter":[dates(s,days=30) for s in "室奎胃"*4],
    }


def rotate(day, general, hour):
    if day not in E["DAYS"] or general not in Z or hour not in Z:
        raise ValueError("bad day, general or hour")
    return day+str(1+(Z.index(hour)-Z.index(general))%12)


def record(key):
    a = Q["analyze"](key)
    seq = E["C"]["H"]["transmission"](a)[1]
    return (" ".join(a["lessons"]),seq,E["below"]("辰",int(key[2:])),
            E["below"](seq[0],int(key[2:])))


# Image inputs are recorded as upper/lower pairs, then first through last.
# Normalize the stem-like 己 in a branch position to 巳 for comparison.
CHARTS = (
    ("己卯","卯","寅己 酉寅 戌卯 巳戌","戌巳子","子丑寅卯"),
    ("丙午","午","未丙 酉未 申午 戌申","申戌子","未申酉戌"),
    ("癸酉","酉","酉癸 巳酉 巳酉 丑巳","巳丑酉","丑寅卯辰"),
)


def solve(chart):
    day,hour,pairs,seq,top = chart
    results = [[],[],[]]
    for g in Z:
        key = rotate(day,g,hour)
        a,b,_,_ = record(key)
        edge = "".join(E["advance"](x,1-int(key[2:])) for x in "巳午未申")
        for out,ok in zip(results,(a==pairs,b==seq,edge==top)):
            if ok:
                out.append(g)
    return results


if __name__=="__main__":
    print("best", [invert(row) for row in ROWS])
    for name,lines in models().items():
        print(name,totals(lines))
    for data in CHARTS:
        print(data[:2],solve(data))
    for k in ("己卯6","丙午11","癸酉5","癸酉3","庚戌6","庚戌1","己酉10","丙午4","己卯4","壬子10"):
        print(k,*record(k))
