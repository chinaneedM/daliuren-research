"""Test a rainwater/solar-passage pair across Ming tiger years. D8 only."""
from datetime import date
from pathlib import Path
import runpy

Q = runpy.run_path(str(Path(__file__).with_name("wuyun-six-2991-r1.py")))
A = Q["D"]
D = A["D"]
F, label = D["F"], D["label"]
# Ordered by year, first dated entry actually used (not necessarily day one).
INPUT = (
    (1374,1,"丁卯",1,"丁酉"), (1386,1,"戊午",1,"丁亥"),
    (1398,1,"己酉",1,"戊寅"), (1410,1,"戊辰",1,"戊戌"),
    (1422,1,"己未",1,"戊子"), (1434,1,"己卯",1,"己酉"),
    (1446,1,"己巳",2,"庚子"), (1458,1,"庚申",1,"庚寅"),
    (1470,1,"庚辰",1,"庚戌"), (1482,1,"庚午",1,"庚子"),
    (1494,1,"辛卯",1,"庚申"), (1506,1,"辛巳",1,"辛亥"),
    (1518,1,"辛丑",1,"庚午"), (1530,1,"壬辰",1,"辛酉"),
    (1542,1,"壬午",1,"壬子"), (1554,3,"甲辰",1,"壬申"),
    (1566,1,"癸巳",1,"癸亥"), (1578,2,"甲寅",2,"癸未"),
    (1590,1,"甲辰",2,"甲戌"), (1602,1,"甲午",1,"甲子"),
    (1614,1,"甲寅",2,"甲申"), (1626,1,"乙巳",2,"乙亥"),
    (1638,1,"乙丑",2,"丙申"),
)
RATES = ((4,"4.3445","1.0849"),(5,"5.4294","1.0843"),(6,"6.5137","1.0833"),
         (7,"7.5970","1.0823"),(8,"8.6793","1.0812"))


def longitude(y):
    r = 10-(y-1281)*F(".015")
    for i,base,rate in RATES:
        if F(base)<=r<F(base)+F(rate):
            return i+(r-F(base))/F(rate)
    raise ValueError("outside covered rows")


def passage(y,offset=None):
    # Only the first winter segment, without extrapolating an out-of-range rate.
    w = D["winter"](y)
    e = w+D["WINTER"]
    n = int(e)-int(w)
    start = longitude(y)-w%1*F("1.051085")
    spring_rate = {93:F(".999703"),94:F(1)}[int(e+D["SUMMER"])-int(e)]
    end = longitude(y)+(D["SKY"]+longitude(y+1)-longitude(y))/4-e%1*spring_rate
    correction = (end-start-D["curve"](n,0))/n
    xs = [start+D["curve"](i,0)+correction*i for i in range(n+1)]
    target = D["B"]["亥"]
    if offset is not None:
        target += F(offset)-F("12.6491")
    t, = [int(w)+i+(target-x)/(z-x) for i,(x,z) in enumerate(zip(xs,xs[1:])) if x<=target<z]
    return t


def term(y,n):
    return D["winter"](y)+n*D["YEAR"]/24


def starts(data):
    y,a,s,b,t = data
    # Use a civil window independent of the rainwater calculation.
    lo = date(y,1,1).toordinal()+a-1
    hi = date(y,2,28).toordinal()+a-1
    first = Q["identify"](s,range(lo,hi+1))-a+1
    second = Q["identify"](t,[first+29+b-1,first+30+b-1])-b+1
    return first,second


def row(data):
    y = data[0]
    first,second = starts(data)
    r,h = int(term(y,4)),int(passage(y))
    return y,label(first)[1],label(second)[1],second-first,r-first+1,h-second+1,h-r


def candidates(rain=29,second_day=4):
    return [x[0] for x in map(row,INPUT) if x[4:6]==(rain,second_day)]


if __name__=="__main__":
    for data in INPUT:
        print(*row(data))
    print("candidates",candidates())
    print("1602 terms",[label(term(1602,i)) for i in range(3,7)])
    print("1602 passage",[label(passage(1602,o)) for o in (None,12,13)])


def compare_origins():
    # No assumption that the text treats all these dates as starts.
    L = Q["L"]
    a,b = starts(next(data for data in INPUT if data[0]==1602))
    r,h = int(term(1602,4)),int(passage(1602))
    result = []
    for origin in (a,r,b,h):
        elapsed = h-origin
        s = L["BELT"][(L["BELT"].index("室")+elapsed)%28]
        result.append((elapsed+1,s,L["HOUSE"][s]))
    return result


def residual_days(y):
    # Possible elapsed dates between day 29 and the following month's day 4.
    d = int(passage(y))-int(term(y,4))
    return [n for n in (29,30) if d==n+4-29]
