"""Guo's six charts. Preserve empty transmission fields and the anomalous triple."""
from functools import lru_cache
from pathlib import Path
import runpy

def study(name):
    return runpy.run_path(str(Path(__file__).with_name(name+"-r1.py")))

L = study("jingui-lodges-2985")
N = study("three-dun-and-nobles-2972")
D = study("datong-calendar-2965")
E, Z, label = L["E"], L["Z"], D["label"]
# Plate order. Month index refers to four historical month starts below.
# Last field: legible pairs of upper branch and general. 白 normalized to 虎.
FIGURES = (
    ("阳武",2,13,"酉甲 辰酉 酉寅 辰酉","酉辰亥","酉勾 辰玄"),
    ("再占",2,14,"子乙 申子 亥卯 未亥","未卯亥","子贵 亥后 未虎"),
    ("城头",3,8,"丑戊 酉丑 戌寅 午戌","戌午寅","丑贵 酉勾 戌六 午虎"),
    ("许州",2,1,"卯壬 未卯 午寅 戌午",None,"卯贵 未勾 午六 戌虎"),
    ("孟津",0,15,"辰壬 酉辰 酉辰 寅酉","辰酉寅","辰后 酉空 寅蛇"),
    ("陈留",2,18,"卯己 亥卯 卯未 亥卯",None,"卯六 亥后"),
)
MONTHS = ("戊寅","癸酉","壬寅","辛未")


def identify(gz, candidates):
    match, = [day for day in candidates if label(day)[1]==gz]
    return match


def starts(names=MONTHS):
    days = []
    for y,name in zip((1640,1641),names[:2],strict=True):
        d = int(D["D"]["winter"](y+1))
        days.append(identify(name,range(d-29,d+1)))
    for name in names[2:]:
        days.append(identify(name,[days[-1]+29,days[-1]+30]))
    return days


def infer(day,pairs):
    keys = [day+str(j) for j in range(1,13)]
    key, = [k for k in keys if L["record"](k)[0]==pairs]
    return key


def recover(marks):
    pairs = marks.split()
    return [(z,s) for z in Z for s in (1,-1)
            if all(N["placement"](z,s)[Z.index(b)]==g for b,g in pairs)]


def path(first,j):
    return "".join(E["advance"](first,i*(1-j)) for i in range(3))


@lru_cache(None)
def boundaries(y):
    w = D["D"]["winter"](y+1)
    a = D["annual"](y)
    return ([(a[z],z) for z in "寅丑子"],
            [(w+n*D["D"]["YEAR"]/12,z) for n,z in enumerate("丑子亥")])


def latest(d,events):
    # Only for this sample. No arbitrary assumption about the hour of a transition.
    if any(d==int(t) for t,_ in events):
        raise ValueError("boundary day requires time")
    return max((t,z) for t,z in events if t<d)[1]


def rows():
    m = starts()
    for title,i,n,lessons,ink,marks in FIGURES:
        d = m[i]+n-1
        iso,day,_ = label(d)
        key = infer(day,lessons)
        j = int(key[2:])
        actual = L["record"](key)[1]
        noble, = recover(marks)
        solar,regular = boundaries(1640 if i==0 else 1641)
        choices = (latest(d,solar),latest(d,regular),"丑丑子亥"[i])
        yield (title,iso,key,ink,actual,noble,
               tuple(g+E["below"](g,j) for g in choices))


if __name__=="__main__":
    print("months", [label(d)[:2] for d in starts()])
    for y in (1640,1641):
        for events in boundaries(y):
            print([(z,label(t)) for t,z in events])
    for row in rows():
        print(*row)
    for table in E["tables"]():
        print("辰酉寅",sorted(k for k,v in table.items() if v=="辰酉寅"))
