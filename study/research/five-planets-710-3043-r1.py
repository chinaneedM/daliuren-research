"""Historical astronomy research only: geocentric Moshier, Julian calendar.
LMT for a candidate Chang'an site; geometric visibility is not naked-eye detection.
M44 centre is a modern representative, not a point-source or historical lodge boundary.
"""
from itertools import combinations
from math import sin, cos, radians, degrees, acos
import swisseph as swe

SITE=(108.94,34.26,0)
PLANETS=dict(zip(('辰星','太白','荧惑','岁星','镇星'),(swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN)))
F=swe.FLG_MOSEPH
EQ=F|swe.FLG_EQUATORIAL
J2=EQ|swe.FLG_J2000|swe.FLG_NONUT

def jd(m,d,h=19): return swe.julday(710,m,d,h-SITE[0]/15,swe.JUL_CAL)
def label(t):
    y,m,d,h=swe.revjul(t+SITE[0]/360,swe.JUL_CAL)
    return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} LMT'
def angle(a,b):
    x,y=map(radians,a[:2]);u,v=map(radians,b[:2])
    return degrees(acos(max(-1,min(1,sin(y)*sin(v)+cos(y)*cos(v)*cos(x-u)))))
def span(xs):
    v=sorted(a%360 for a in xs)
    return 360-max([b-a for a,b in zip(v,v[1:])]+[v[0]+360-v[-1]])
def get(t,p,flag): return swe.calc_ut(t,p,flag)[0]
def alt(t,p): return swe.azalt(t,swe.EQU2HOR,SITE,0,0,get(t,p,EQ)[:3])[1]
def row(t):
    ec=[get(t,p,F) for p in PLANETS.values()]
    eq=[get(t,p,EQ) for p in PLANETS.values()]
    return span([r[0] for r in ec]),max(angle(a,b) for a,b in combinations(eq,2)),alt(t,swe.SUN),tuple(alt(t,p) for p in PLANETS.values())
def m44(t,pm=True):
    ra=15*(8+40/60+13/3600); dec=19+37/60+16/3600
    years=(t+swe.deltat(t)-2451545)/365.25
    if pm:
        ra+=-36.047*years/(3600000*cos(radians(dec)))
        dec+=-12.917*years/3600000
    return ra,dec

def main():
    print('Swiss',swe.version, 'site',SITE,'delta T seconds',swe.deltat(jd(6,26))*86400)
    start,end=jd(5,1,0),jd(8,1,0)
    # Hourly grid, no inferred ancient visibility or exact moment of observation.
    ts=[start+i/24 for i in range(round((end-start)*24)+1)]
    rows=[row(t) for t in ts]
    for k in (0,1):
        i=min(range(len(ts)),key=lambda i:rows[i][k])
        print('global hourly minimum',k,label(ts[i]),rows[i])
    print('evening snapshots: date, longitude span, spherical max, sun alt, planet altitudes, apparent magnitudes')
    for m,d in [(6,3),(6,5),(6,11),(6,14),(6,19),(6,25),(6,26),(6,28),(7,3)]:
        t=jd(m,d,20); print(label(t),row(t),tuple(round(swe.pheno_ut(t,p,F)[4],3) for p in PLANETS.values()))
    # 10-min intervals in June/July; geometric all-five twilight windows, thresholds are controls not historical definitions.
    start=jd(6,1,0);end=jd(7,11,0)
    grid=[start+i/144 for i in range(round((end-start)*144))]
    rs=[row(t) for t in grid]
    for sa,pa in [(-6,0),(-6,5),(-9,5),(-12,5),(-18,0)]:
        ii=[i for i,r in enumerate(rs) if r[2]<sa and min(r[3])>pa and 14<=swe.revjul(grid[i]+SITE[0]/360,swe.JUL_CAL)[3]]
        if not ii: print('visibility',sa,pa,'none');continue
        j=min(ii,key=lambda i:rs[i][1]); days={label(grid[i])[:10] for i in ii}; near=[i for i in ii if rs[i][1]<=6]
        print('visibility',sa,pa,'days',len(days),'points',len(ii),'min',label(grid[j]),rs[j],'near6days',len({label(grid[i])[:10] for i in near}))
    # M44 centre, compare geocentric positions in J2000; linear proper motion only.
    for name,p in PLANETS.items():
        distances=[angle(get(t,p,J2),m44(t)) for t in ts]
        i=min(range(len(ts)),key=distances.__getitem__);t=ts[i]
        print('M44 closest',name,label(t),distances[i], 'sun/planet alt',alt(t,swe.SUN),alt(t,p))
        jj=[j for j,q in enumerate(ts) if alt(q,swe.SUN)<-6 and alt(q,p)>5]
        i=min(jj,key=distances.__getitem__);t=ts[i]
        print('M44 geometric dusk/dawn closest',name,label(t),distances[i], 'sun/planet alt',alt(t,swe.SUN),alt(t,p))
    # The 10 pairwise angular distances are constrained by a shared set of five directions.
    # Longitude gaps on a single containing arc have 4 independent coordinates.
    t=jd(6,26,20)
    ec=[get(t,p,F)[0] for p in PLANETS.values()]
    print('June26 planet longitude',dict(zip(PLANETS,ec)))
    print('June26 ten angular separations',[(a,b,round(angle(get(t,PLANETS[a],EQ),get(t,PLANETS[b],EQ)),5)) for a,b in combinations(PLANETS,2)])
    assert span([359,1,3])==4 and span([5,5])==0
if __name__=='__main__':main()
