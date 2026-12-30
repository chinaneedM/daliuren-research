"""D8. Separate month names, date evidence, solar boundaries and chart rotation."""
from functools import lru_cache
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent
G = runpy.run_path(str(ROOT/"gengyin-2980-r1.py"))
W = runpy.run_path(str(ROOT/"wuyun-six-2991-r1.py"))
Z, L, D, A = W["Z"], W["L"], G["D"], W["D"]
F, label, day = D["F"], D["label"], G["day"]
TABLES = L["E"]["tables"]()
TERMS = list(G["compare"]())
JIE = [day(m,d) for _,m,d,*rest in TERMS[::2]]
QI = [day(m,d) for _,m,d,*rest in TERMS[1::2]]
MEAN = [D["winter"](1650)+D["YEAR"]*(4+2*i)/24 for i in range(12)]
OLD = list(A["annual"](1650).values())
HEADS = [day(i,1) for i in range(1,13)]

# Related titles and captions are NOT independent cases. 右起, upper then lower.
# The month sets include variants on the same putative 庚寅 year.
# They are input to date search, not derived from an inferred general.
CASES = {
    "孙杨": ((2,),"癸卯","子","亥癸 酉亥 丑卯 亥丑","丑亥酉"),
    "逃子": ((4,),"乙酉","巳","申乙 子申 丑酉 巳丑","申子辰"),
    "闻鸠": ((4,5),"甲寅","卯","未甲 子未 未寅 子未","子巳戌"),
    "远行": ((5,),"庚申","丑","卯庚 戌卯 卯申 戌卯","戌巳子"),
    "途中": ((1,5),"甲戌","未","卯甲 辰卯 亥戌 子亥","辰巳午"),
    "射覆": ((5,),"甲申","酉","子甲 戌子 午申 辰午","午辰寅"),
    "地理": ((5,),"乙酉","寅","酉乙 寅酉 寅酉 未寅","未子巳"),
    "行人": ((7,),"丁丑","巳","申丁 酉申 寅丑 卯寅","申酉戌"),
    "府试": ((7,),"甲申","寅","巳甲 申巳 亥申 寅亥","申亥寅"),
    "日食": ((10,),"辛巳","午","未辛 辰未 寅巳 亥寅","寅亥申"),
    "失马": ((10,),"癸卯","申","申癸 卯申 戌卯 巳戌","卯戌巳"),
}


def invert(case):
    _,gz,h,pairs,transfers = case
    key = W["infer"](gz,pairs)
    g, = [x for x in Z if L["rotate"](gz,x,h)==key]
    return key,g,tuple(t[key] for t in TABLES),transfers


@lru_cache(None)
def dates(m,gz):
    if not 1<=m<12:
        raise ValueError("boundaries missing")
    def matching(seq):
        return [n for n in seq if label(n)[1]==gz]
    return (matching(range(HEADS[m-1],HEADS[m])),
            matching(range(JIE[m-1],JIE[m]+1)))


def calendar_date(n):
    m = sum(n>=d for d in HEADS)
    return m,n-HEADS[m-1]+1


def window(n,h):
    # No midnight hour convention chosen. 子 may name either side of the date.
    if h=="子":
        return [(n-F(1,24),n+F(1,24)),(n+F(23,24),n+1)]
    u = n+F(2*Z.index(h)-1,24)
    return [(u,u+F(2,24))]


def generals(lo,hi,events,approx=False):
    # When only a day heading is known, allow a change anywhere on that date.
    counts = range(sum(d+int(approx)<=lo for d in events),1+sum(d<hi for d in events))
    return "".join(Z[-j%12] for j in counts)


def models(n,h):
    # Same branch windows in all calendars; main sample away from 子.
    return [tuple(generals(lo,hi,t,day_only) for t,day_only in
                  ((QI,True),(MEAN,False),(OLD,False),(HEADS,False)))
            for lo,hi in window(n,h)]


def rows():
    for name,case in CASES.items():
        key,g,books,seq = invert(case)
        months,gz,h,*_ = case
        for m in months:
            lunar,jie = dates(m,gz)
            for n in sorted(set(lunar+jie)):
                origin = ("朔" if n in lunar else "")+("节" if n in jie else "")
                if n in JIE and n in jie:
                    origin += "?"
                yield name,m,gz,h,key,g,seq,books,origin,calendar_date(n),label(n)[0],models(n,h)


def solutions(which=("行人","日食")):
    # No mixture of dates, no open hour, and no selection by expected answer.
    result = set("甲乙丙丁")
    for name in which:
        (months,gz,h,_,_) = CASES[name]
        m, = months
        n, = dates(m,gz)[0]
        if h=="子":
            raise ValueError("ambiguous hour")
        g = invert(CASES[name])[1]
        result.intersection_update(k for k,x in zip("甲乙丙丁",models(n,h)[0],strict=True) if g in x)
    return sorted(result,key="甲乙丙丁".index)


def bracket(before,after,error=1):
    # Signed arcminutes either side of zero. Linear interpolation sensitivity
    # for each tabular coordinate within error, not historical clock precision.
    if before>=-error or after<=error or error<0:
        raise ValueError("uncertain crossing")
    return tuple(F(-before+r,after-before) for r in (-error,0,error))


def transmission_only(case):
    _,gz,h,_,seq=case
    return tuple("".join(g for g in Z if t[L["rotate"](gz,g,h)]==seq) for t in TABLES)


def compare_except_zi():
    # Explicit test of the single fifth-month reading for the journey.
    result=[]
    for name,case in CASES.items():
        if case[2]=="子":
            continue
        n, = {x for m in case[0] if m!=1 for hits in dates(m,case[1]) for x in hits}
        g = invert(case)[1]
        trial, = models(n,case[2])
        result.append((name,tuple(g in options for options in trial)))
    return result


def changepoint(name,events):
    # Required delay of the target change relative to the given estimate,
    # if the instant of casting can be anywhere in the printed double hour.
    if name not in ("行人","日食"):
        raise ValueError("pair only")
    case=CASES[name]
    m, = case[0]
    n, = dates(m,case[1])[0]
    (start,end), = window(n,case[2])
    boundary = events[6 if name=="行人" else 8]
    return (start-boundary,end-boundary)


if __name__=="__main__":
    for row in rows():
        print(*row)
    print("行人",solutions(("行人",)),"日食",solutions(("日食",)),"joint",solutions())
    for title,a,b in (("春分",-40,20),("芒种",-3,54),("处暑",-36,22)):
        print(title,tuple(round(float(x*1440),2) for x in bracket(a,b)))


    print("counts", [sum(column) for column in zip(*(r for _,r in compare_except_zi()),strict=True)])
    for model in (MEAN,OLD):
        print("delay limits in hours",float(24*changepoint("行人",model)[0]),
              float(24*changepoint("日食",model)[1]))
