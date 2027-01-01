"""USNO low-order solar longitude as an hour-level check. Inputs are UTC+8 civil hours."""
from datetime import datetime
from math import radians,sin
import json

DATES={1969:[8,2,14],1992:[7,15,27],2095:[7,None,None]}


def angle(day,h):
    d=(day-datetime(2000,1,1,12)).days+(h-8+12)/24
    exact=(day-datetime(2000,1,1,12)).total_seconds()/86400+(h-8)/24
    assert abs(d-exact)<1e-9
    g=radians((357.529+0.98560028*d)%360)
    return (280.459+0.98564736*d+1.915*sin(g)+0.020*sin(2*g))%360


def crossing(day,threshold):
    a,b=-2,26
    assert angle(day,a)<threshold<angle(day,b)
    for _ in range(34):
        c=(a+b)/2
        if angle(day,c)<threshold:
            a=c
        else:
            b=c
    return round(30*(a+b),2)


def audit():
    out={}
    for y,(d,h,m) in DATES.items():
        day=datetime(y,8,d)
        mid=crossing(day,135)
        lo,hi=[crossing(day,135+e/60) for e in (-1,1)]
        minute=(h-1)*60+m if h is not None else None
        out[str(y)]=dict(day=str(day.date()),JST=[h,m] if minute is not None else None,
                         fixedEight=minute,estimate=mid,span=[lo,hi],delta=round(mid-minute,2) if minute is not None else None,
                         angles=[round(angle(day,i),5) for i in (7,8,9)],
                         position='before' if hi<420 else ('after' if lo>=540 else 'overlap'))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
