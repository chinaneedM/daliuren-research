"""Trace 36 printed daily headings, then compare a constant qi interval.
Gregorian labels only index days, without adopting an hour or modern zone.
"""
import runpy
from datetime import date
from pathlib import Path

D = runpy.run_path(str(Path(__file__).resolve().with_name("datong-dingyou-2964-r1.py")))
Z = D["Z"]
G = "甲乙丙丁戊己庚辛壬癸"
TERMS = "立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split()
# Source: GGZBCK388, scan number and upper (a) or lower (b) section.
MONTHS = (
    ("戊寅",29,"乙卯","1b",3,"丁巳","1b",18,"壬申","2b"),
    ("己卯",30,"甲申","3a",4,"丁亥","3a",19,"壬寅","4a"),
    ("庚辰",30,"甲寅","4b",4,"丁巳","4b",20,"癸酉","5b"),
    ("辛巳",29,"甲申","6a",5,"戊子","6b",21,"甲辰","7a"),
    ("壬午",30,"癸丑","7b",8,"庚申","8a",23,"乙亥","8b"),
    ("癸未",29,"癸未","9a",9,"辛卯","9b",25,"丁未","10b"),
    ("甲申",30,"壬子","10b",12,"癸亥","11a",27,"戊寅","12a"),
    ("乙酉",30,"壬午","12a",13,"甲午","12b",28,"己酉","13b"),
    ("丙戌",29,"壬子","13b",13,"甲子","14a",28,"己卯","15a"),
    ("丁亥",29,"辛巳","15a",14,"甲午","15b",29,"己酉","16b"),
    ("戊子",30,"庚戌","16b",15,"甲子","17b",29,"戊寅","18a"),
    ("己丑",29,"庚辰","18a",14,"癸巳","18b",29,"戊申","19b"),
)
# 2859: 2/1 is March 2. The two 甲申 first days are 60 days apart.
SECOND = date(1650,3,2).toordinal()


def name(n):
    return G[n%10]+Z[n%12]


def day(m,d):
    if m not in range(1,13) or d not in range(1,MONTHS[m-1][1]+1):
        raise ValueError("day outside the printed year")
    return SECOND - MONTHS[0][1] + sum(r[1] for r in MONTHS[:m-1]) + d - 1


def check():
    serial = 51  # 甲子=0; 乙卯=51
    for m,(jian,size,head,_,j,x,_,q,y,_) in enumerate(MONTHS,1):
        assert jian == name(14+m-1)
        assert 1 < j < q <= size
        for d,want in ((1,head),(j,x),(q,y)):
            assert want == name(serial+d-1) == D["label"](day(m,d))[1], (m,d,want)
        serial += size
    return serial-51


def compare():
    for i,term in enumerate(TERMS):
        m = i//2+1
        row = MONTHS[m-1]
        d,gz,_ = row[4+3*(i%2):7+3*(i%2)]
        n = day(m,d)
        u = D["winter"](1650)+D["YEAR"]*(3+i)/24
        regular,tag,_ = D["label"](u)
        yield term,m,d,gz,date.fromordinal(n).isoformat(),regular,tag,int(u)-n



def trials():
    # Explicitly counterfactual for 1650. Old transit parameters do not define
    # the equinox in the Shixian calendar.
    A = runpy.run_path(str(Path(__file__).resolve().with_name("datong-calendar-2965-r1.py")))
    old = A["annual"](1650)
    for row, (branch,w) in zip(list(compare())[1::2], old.items(),strict=True):
        term,m,d,gz,stamp,regular,tag,lag = row
        current = day(m,d)
        valley = sorted((current,current+lag))
        inside = range(valley[0]+1,valley[1])
        yield (term,branch,stamp,regular,D["label"](w)[0],int(w)-current,
               tuple((date.fromordinal(i).isoformat(),D["label"](i)[1]) for i in inside))


def at_date(n):
    # One row per model, and two options when only a boundary day is known.
    if not day(1,1) <= n <= day(12,29):
        raise ValueError("out of printed year")
    table = list(trials())
    results = []
    for col in (2,3,4):
        active = "子"
        for row in table:
            edge=date.fromisoformat(row[col]).toordinal()
            if n < edge:
                break
            if n == edge:
                active += row[1]
                break
            active = row[1]
        results.append(active)
    return tuple(results)


if __name__=="__main__":
    print(check())
    for record in compare():
        print(*record)
    for record in trials():
        print(*record)
