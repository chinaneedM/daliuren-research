"""Research-only audit of A08: 230/231 Venus-Jupiter and Mars-Fang.
Requires pyswisseph; coordinates are geocentric apparent unless noted.
Historical month labels are sourced separately, not inferred from conjunctions.
"""
from math import radians, degrees, sin, cos, asin, sqrt, floor
from importlib.metadata import version
import swisseph as s

Z = '子丑寅卯辰巳午未申酉戌亥'
S = '甲乙丙丁戊己庚辛壬癸'
LON, LAT = 112.45, 34.62
EQ = s.FLG_MOSEPH | s.FLG_EQUATORIAL
J2K = EQ | s.FLG_J2000 | s.FLG_NONUT
# J2000 right ascension h,m,s; declination signed degrees,m,s;
# proper motions mu_alpha*cos(delta), mu_delta, in mas/year.
STARS = (
    ('房一 pi Sco', (15,58,51.11324), (-26,6,50.7886), (-11.42,-26.83)),
    ('房二 rho Sco', (15,56,53.07624), (-29,12,50.6612), (-15.68,-24.88)),
    ('房三 delta Sco', (16,0,20.00528), (-22,37,18.1431), (-10.21,-35.41)),
    ('房四 beta1 Sco', (16,5,26.2319826), (-19,48,19.630018), (-5.20,-24.04)),
)


def jd(y,m,d,h=0):
    return s.julday(y,m,d,h-LON/15,s.JUL_CAL)


def local(t):
    y,m,d,h = s.revjul(t+LON/360,s.JUL_CAL)
    return f'{y:04}-{m:02}-{d:02} {h:06.3f} LMT'


def sex(t):
    n = (floor(t+.5+LON/360)-2451551)%60
    return S[n%10]+Z[n%12]


def eq(t,p,flags=EQ):
    vals, flags_used = s.calc_ut(t,p,flags)
    if not flags_used & s.FLG_MOSEPH:
        raise RuntimeError('unexpected ephemeris')
    return vals[:2]


def sep(a,b):
    ra,de,rb,db=map(radians,(*a,*b))
    q=sin((de-db)/2)**2+cos(de)*cos(db)*sin((ra-rb)/2)**2
    return degrees(2*asin(min(1,sqrt(max(0,q)))))


def star(t,row,pm=True):
    _,(h,m,sec),(d,dm,ds),(mua,mud)=row
    ra=15*(h+m/60+sec/3600)
    dec=d-dm/60-ds/3600
    years=(t-2451545.0)/365.25
    if pm:
        ra+=years*mua/(3600000*cos(radians(dec)))
        dec+=years*mud/3600000
    return ra,dec


def mars(t,pm=True):
    p=eq(t,s.MARS,J2K)
    return min((sep(p,star(t,row,pm)),row[0]) for row in STARS)


def venus_jupiter(t):
    a,b=eq(t,s.VENUS),eq(t,s.JUPITER)
    return sep(a,b),a[1]-b[1]


def sample(a,b,step):
    for i in range(int(round((b-a)/step))):
        yield a+i*step


def moon_sun_diff(t):
    a=s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0]
    b=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
    return (a-b+180)%360-180


def new_moons(a,b):
    prev=a; x=moon_sun_diff(prev)
    for t in sample(a+0.25,b,0.25):
        y=moon_sun_diff(t)
        if x<0<=y and y-x<90:
            lo,hi=prev,t
            for _ in range(24):
                mid=(lo+hi)/2
                if moon_sun_diff(mid)<0: lo=mid
                else: hi=mid
            yield (lo+hi)/2
        prev,x=t,y


def altitude(t,p):
    ra,dec=eq(t,p)
    return s.azalt(t,s.EQU2HOR,(LON,LAT,0),0,0,(ra,dec,1))[1]


def main():
    print('pyswisseph',version('pyswisseph'),'Swiss',s.version)
    for y,m,d,h in ((230,8,12,19),(230,12,10,19),(230,12,24,22),(231,1,3,19)):
        t=jd(y,m,d,h)
        print('VJ',local(t),sex(t),*venus_jupiter(t), 'alt', altitude(t,s.VENUS),altitude(t,s.JUPITER),altitude(t,s.SUN))
    a,b=jd(230,2,1),jd(231,2,20)
    t=min(sample(a,b,1/24),key=lambda t: venus_jupiter(t)[0])
    print('VJ hourly minimum',local(t),sex(t),venus_jupiter(t))
    for label,a,b in (('魏五月',jd(231,6,18),jd(231,7,17)),('魏六月',jd(231,7,17),jd(231,8,16)),('魏七月',jd(231,8,16),jd(231,9,14)),('全年',jd(231,1,1),jd(232,1,1))):
        t=min(sample(a,b,1/24),key=lambda t:mars(t)[0])
        print('Mars-Fang hourly minimum',label,local(t),sex(t),mars(t), 'no PM',mars(t,False),'alt',altitude(t,s.MARS),altitude(t,s.SUN))
    for h in (18,19,20,21,22):
        t=jd(231,8,21,h)
        print('Mars-Fang evening',local(t),mars(t),altitude(t,s.MARS),altitude(t,s.SUN))
    for t in new_moons(jd(231,5,1),jd(231,9,30)):
        print('conjunction',local(t),sex(t))


if __name__=='__main__':
    main()
