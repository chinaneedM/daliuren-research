"""Printed solar longitudes and historical clock recipes. No modern time scale."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import runpy

C = runpy.run_path(str(Path(__file__).with_name("gengyin-charts-3004-r1.py")))
G = C["G"]
Z = C["Z"]
# Input keyed by the term. Positions are (palace, degrees, arcminutes);
# an arrow through 30 degrees must change palace, in reverse branch order.
SCAN = {
    "春分": (4, 2, 19, "壬寅", ("亥",29,20), ("戌",0,20)),
    "芒种": (8, 5,  8, "庚申", ("申",14,57), ("申",15,54)),
    "处暑": (12,7, 27, "戊寅", ("午",29,24), ("巳",0,22)),
}
# Historical comparison only. 卷25, 戊辰历元. Units: HALF clock minutes.
# Start from 小寒. These are signed additions FROM 平时 TO 用时.
DELTA = dict(zip(G["TERMS"][-2:]+G["TERMS"][:-2],
                 [F(i,2) for i in (3,-10,-16,-14,-10,0,9,17,22,24,20,13,
                                    8,4,6,12,21,32,41,48,48,42,31,16)],strict=True))


def position(b,d,m):
    if b not in tuple(Z) or not (0<=d<30 and 0<=m<60):
        raise ValueError("bad solar position")
    return ((Z.index("戌")-Z.index(b))%12*30+d)*60+m


def offsets(t):
    _,m,d,gz,a,b=SCAN[t]
    i=G["TERMS"].index(t)
    if (t,m,d,gz)!=list(G["compare"]())[i][:4]:
        raise ValueError("wrong day")
    target = ((i-3)*15%360)*60
    # signed nearest angular offsets, including spring/equinox wraparound
    out=tuple((position(*p)-target+10800)%21600-10800 for p in (a,b))
    if not out[0]<0<out[1] or not 50<=out[1]-out[0]<=65:
        raise ValueError("not a one-day solar crossing")
    return out


def fraction(a,b):
    if not a<0<b:
        raise ValueError("uncertain side")
    return F(-a,b-a)


def minutes(t,lo=-1,hi=1,table=True):
    """Lower, printed, upper. Corners suffice by monotonicity on a<0<b."""
    if not lo<=0<=hi:
        raise ValueError("error bounds must enclose zero")
    a,b=offsets(t)
    shift=DELTA[t] if table else 0
    def at(x,y):
        return 1440*fraction(a+x,b+y)+shift
    corners=[at(x,y) for x,y in product((lo,hi),repeat=2)]
    return min(corners),at(0,0),max(corners)


def compare(name,t):
    _,m,d,_,_,_=SCAN[t]
    case=C["CASES"][name]
    n,={n for month in case[0] for row in C["dates"](month,case[1]) for n in row}
    a,_,b=minutes(t)
    day=G["day"](m,d)
    return tuple("前" if (hi-day)*1440<=a else "后" if (lo-day)*1440>=b else "两可"
                 for lo,hi in C["window"](n,case[2]))


def summer():
    # 文渊阁 788–445. Convert per the stated rate of 4 time seconds per arcminute.
    angular_difference = 45*60-(42*60+29)
    first_root = 33-13
    return (angular_difference, (angular_difference+first_root)*4, (2*60+50)*4, 11*60+16)


def hms(t):
    # One decimal second for diagnostics only.
    h,t=divmod(t,60)
    m,s=divmod(t*60,60)
    return f"{h:02}:{m:02}:{float(s):04.1f}"


if __name__=="__main__":
    for t in SCAN:
        print(t,offsets(t),"原四率",hms(minutes(t,table=False)[1]),"旁表",DELTA[t])
        for e in ((-1,1),(-F(1,2),F(1,2)),(0,1)):
            print(e,*map(hms,minutes(t,*e)))
    for name,t in (("孙杨","春分"),("远行","芒种"),("行人","处暑"),("府试","处暑")):
        print(name,t,compare(name,t))
    print("立夏",summer())
