"""Research-only reconstruction from Xinfa suanshu 25-26. Not an issued calendar."""
from math import sin, cos, asin, atan2, sqrt, radians, degrees
from datetime import datetime, timedelta
from fractions import Fraction as F

K = F(1792, 100000)
RATE = F(59*60+8) + F(19,60) + F(49,3600)  # arcsec/day
ROOT = F(10*60+37) + F(33,60)  # arcsec at root midnight
AP = F(6*3600+2*60+14)  # opposition to apogee, winter origin
BASE = datetime(1630,12,22)
YEAR = F(365) + F(24218864,100000000)


def center(angle):
    m = radians(angle)
    y = float(K)*sin(m)
    return degrees(asin(y)+atan2(y,sqrt(1-y*y)-2*float(K)*cos(m)))


def vector_center(angle):
    # Independent algebraic combination of the two angular rotations.
    m = radians(angle)
    y = float(K)*sin(m)
    x = sqrt(1-y*y)
    X = x-2*float(K)*cos(m)
    return degrees(atan2(y*X+x*y, x*X-y*y))


def arcsec(d,m,s=0):
    return 3600*d+60*m+s


def position(t, drift=True):
    mean = float(ROOT+RATE*F(t))/3600
    ap = float(AP)/3600+(t*45/float(YEAR)/3600 if drift else 0)
    return mean+center(mean-ap)


def crossing(target, drift=True):
    t = float((F(target*3600)-ROOT)/RATE)
    a,b=t-3,t+3
    assert position(a,drift)<target<position(b,drift)
    for _ in range(60):
        m=(a+b)/2
        if position(m,drift)<target: a=m
        else: b=m
    return (a+b)/2


def main():
    checks=[('distance from apogee 30',150,arcsec(1,0,39)),
            ('distance from perigee 30',30,arcsec(1,2,30)),
            ('1629 winter',6+20/60+36.05/3600,13*60+52+20/60),
            ('1631 winter',6+50/60+45/3600,14*60+57),
            ('1631 Jan example',34+33/60,arcsec(1,10,53)),
            ('1633 minor cold',8+43/60,19*60+1),
            ('1633 major cold',23+30/60+10/3600,49*60+56)]
    for name,a,p in checks:
        q=center(a)*3600
        print(name,round(q,6),'reference',p,'residual arcsec',round(q-p,6))
        assert abs(q-p)<6
    for i in range(3600):
        a=i/10
        assert abs(center(a)-vector_center(a))<1e-12
        assert abs(center(a)+center(-a))<1e-12
    print('printed second 30 deg total',arcsec(1,20,30),
          'sum of printed components',30*60+46+31*60+44)
    assert 30*60+46+31*60+44==arcsec(1,2,30)
    print('period from daily mean rate',float(360*3600/RATE),'printed mean year',float(YEAR))
    for n in (365,366):
        print('annual motion arcsec',n,float(n*RATE),'next root arcsec',float(ROOT+n*RATE-360*3600))
    # Independent annual-root recurrence: 1628 root and printed year length.
    exact_rate = F(360*3600)/YEAR
    a = F(53*60+35)+F(39,60)
    date = BASE-timedelta(days=3*365)
    for year in range(1628,1633):
        print('root recurrence',year,date.date(),float(a))
        if year==1631:
            assert date==BASE and abs(a-ROOT)<F(1,100)
        n=365 if a+365*exact_rate>=360*3600 else 366
        a+=n*exact_rate-360*3600
        date+=timedelta(days=n)
    # 1628 table day correction is reused explicitly; not re-derived.
    for name,a,dt in [('winter',0,8),('start summer',135,11),('grain full',150,12),('grain in ear',165,10),('summer solstice',180,6.5)]:
        t=crossing(a)
        t0=crossing(a,False)
        print(name,BASE+timedelta(days=t),BASE+timedelta(days=t,minutes=dt),
              'apogee drift sensitivity sec',round((t-t0)*86400,3))
    # Historical winter example: approximate arc -> time using maximum daily rate.
    total=F(63*60+27)+F(47,60)
    speed=F(61*60+20)
    sec=total/speed*86400-86400
    print('winter linear conversion seconds after midnight before day correction',float(sec))
    print('same plus 8 min',float(sec+480))

if __name__=='__main__':main()
