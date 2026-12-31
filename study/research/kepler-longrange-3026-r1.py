"""Independent low-precision check of A08 (JPL SSD approximate elements 2a/2b).
Valid -3000 to 3000 per source https://ssd.jpl.nasa.gov/planets/approx_pos.html.
Geometric heliocentric positions; subtract EMB, not exact Earth center.
No light time/aberration/nutation; approximate TT = UT+8200 s for this sample.
Not JPL DE441, not a production ephemeris, not a precise observation.
"""
from math import radians, degrees, sin, cos, sqrt, acos, pi

# a,e,I,L,varpi,Omega and rates per Julian century, J2000 ecliptic.
DATA = {
    'V': ((.72332102,.00676399,3.39777545,181.97970850,131.76755713,76.67261496),
          (-.00000026,-.00005107,.00043494,58517.81560260,.05679648,-.27274174)),
    'E': ((1.00000018,.01673163,-.00054346,100.46691572,102.93005885,-5.11260389),
          (-.00000003,-.00003661,-.01337178,35999.37306329,.31795260,-.24123856)),
    'J': ((5.20248019,.04853590,1.29861416,34.33479152,14.27495244,100.29282654),
          (-.00002864,.00018026,-.00322699,3034.90371757,.18199196,.13024619)),
}


def julian_jdn(y,m,d):
    a=(14-m)//12; y=y+4800-a; m=m+12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083


def epoch(y,m,d,h):
    return julian_jdn(y,m,d)-.5+(h-112.45/15)/24+8200/86400


def heliocentric(name,jde):
    t=(jde-2451545)/36525
    v,r=DATA[name]
    a,e,i,L,p,node=(x+y*t for x,y in zip(v,r))
    m=L-p
    if name=='J':
        f=radians(38.35125*t)
        m+=-.00012452*t*t+.06064060*cos(f)-.35635438*sin(f)
    m=radians((m+180)%360-180)
    E=m
    for _ in range(10):
        E-=(E-e*sin(E)-m)/(1-e*cos(E))
    x=a*(cos(E)-e); y=a*sqrt(1-e*e)*sin(E)
    i,w,n=map(radians,(i,p-node,node))
    xx=x*cos(w)-y*sin(w); yy=x*sin(w)+y*cos(w)
    return (xx*cos(n)-yy*cos(i)*sin(n),xx*sin(n)+yy*cos(i)*cos(n),yy*sin(i))


def sub(a,b): return tuple(x-y for x,y in zip(a,b))


def separation(a,b):
    dot=sum(x*y for x,y in zip(a,b))
    norm=sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    return degrees(acos(max(-1,min(1,dot/norm))))


def angle(jde):
    e=heliocentric('E',jde)
    return separation(sub(heliocentric('V',jde),e),sub(heliocentric('J',jde),e))


def main():
    for y,m,d,h in ((230,8,12,19),(230,12,10,19),(230,12,24,22),(231,1,3,19),(231,1,3,22)):
        print(y,m,d,h,angle(epoch(y,m,d,h)))
    a=epoch(230,12,23,0)
    best,t=min((angle(a+i/24),i/24) for i in range(29*24))
    print('minimum from Dec23 00 LMT',best,t,'days')
    assert angle(epoch(230,12,24,22))>9
    assert angle(epoch(231,1,3,19))<1


if __name__=='__main__':
    main()
