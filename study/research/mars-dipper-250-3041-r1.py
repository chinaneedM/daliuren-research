"""250 CE Southern Dipper: independent conditional geometry, research only.
Requires pyswisseph. Julian calendar, geocentric Moshier positions. Star
identifications are modern candidates; linear proper motion is approximate.
"""
from math import radians, degrees, sin, cos, acos, asin, atan2
import swisseph as s

SITE=(118.8,32.1,0) # Jianye (Nanjing) candidate, not a documented observation site
F=s.FLG_MOSEPH
J2=F|s.FLG_EQUATORIAL|s.FLG_J2000|s.FLG_NONUT
EQ=F|s.FLG_EQUATORIAL
# h,m,s; southern d,m,s; pm_RA*cos(dec), pm_Dec in mas/yr.
# Sources: modern catalogue summaries (see companion study).
RAW=(('phi',(18,45,39.38610),(26,59,26.7944),50.61,1.22),
     ('lambda',(18,27,58.24072),(25,25,18.1146),-46.152,-185.067),
     ('mu',(18,13,45.8),(21,3,32),0.30,-0.48),
     ('sigma',(18,55,15.92650),(26,17,48.2068),15.14,-53.43),
     ('tau',(19,6,56.40897),(27,40,13.5189),-50.61,-249.80),
     ('zeta',(19,2,36.73024),(29,52,48.2279),10.79,21.11))
STARS={n:(15*(h+m/60+sec/3600),-(d+dm/60+ds/3600),u,v)
       for n,(h,m,sec),(d,dm,ds),u,v in RAW}

def jd(y,m,d,h=0):
    return s.julday(y,m,d,h-SITE[0]/15,s.JUL_CAL)

def label(t):
    y,m,d,h=s.revjul(t+SITE[0]/360,s.JUL_CAL)
    return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} LMT'

def gz(y,m,d):
    n=(int(s.julday(y,m,d,12,s.JUL_CAL))-2451551)%60
    return '甲乙丙丁戊己庚辛壬癸'[n%10]+'子丑寅卯辰巳午未申酉戌亥'[n%12]

def star(n,t,pm=True):
    a,d,u,v=STARS[n]; years=(t+s.deltat(t)-2451545)/365.25
    if pm:
        a+=u*years/3600000/cos(radians(d)); d+=v*years/3600000
    return a,d

def angle(a,b):
    r,d=map(radians,a[:2]); R,D=map(radians,b[:2]);
    return degrees(acos(max(-1,min(1,sin(d)*sin(D)+cos(d)*cos(D)*cos(r-R)))))

def pos(t,pm=True):
    m=s.calc_ut(t,s.MARS,J2)[0]
    speed=s.calc_ut(t,s.MARS,F|s.FLG_SPEED)[0][3]
    return tuple(angle(m,star(n,t,pm)) for n in STARS),speed

def alt(t,planet):
    x=s.calc_ut(t,planet,EQ)[0]
    return s.azalt(t,s.EQU2HOR,SITE,0,0,x[:3])[1]

def root(fn,a,b):
    fa=fn(a); fb=fn(b)
    assert fa*fb<=0
    for _ in range(45):
        mid=(a+b)/2
        if mid==a or mid==b:break
        if fn(mid)*fa>0:a=mid
        else:b=mid
    return (a+b)/2

def intervals(ts,vs,r):
    out=[]; left=ts[0] if vs[0]<=r else None
    for a,b,u,v in zip(ts,ts[1:],vs,vs[1:]):
        if (u<=r)==(v<=r):continue
        t=a+(b-a)*(r-u)/(v-u)
        if v<=r:left=t
        else:
            out.append((left,t));left=None
    if left is not None:out.append((left,ts[-1]))
    return out

def measures(spans,stations):
    return (sum(b-a for a,b in spans),max((b-a for a,b in spans),default=0),sum(max(0,min(b,stations[1])-max(a,stations[0])) for a,b in spans))

def mean_of_date(a,d,t):
    # IAU 1976 approximate precession J2000 to date; mean equator, no nutation.
    T=(t+s.deltat(t)-2451545)/36525
    zeta=radians((2306.2181*T+0.30188*T*T+0.017998*T**3)/3600)
    z=radians((2306.2181*T+1.09468*T*T+0.018203*T**3)/3600)
    theta=radians((2004.3109*T-0.42665*T*T-0.041833*T**3)/3600)
    a,d=radians(a),radians(d)
    A=cos(d)*sin(a+zeta)
    B=cos(theta)*cos(d)*cos(a+zeta)-sin(theta)*sin(d)
    C=sin(theta)*cos(d)*cos(a+zeta)+cos(theta)*sin(d)
    return degrees(atan2(A,B)+z)%360,degrees(asin(C))

def main():
    start,end=jd(250,2,1),jd(250,12,31)
    ts=[start+i/24 for i in range(round((end-start)*24)+1)]
    rr=[pos(t) for t in ts]
    ss=[v[1] for v in rr]
    stations=[root(lambda t:pos(t)[1],a,b) for a,b,x,y in zip(ts,ts[1:],ss,ss[1:]) if x*y<0]
    assert len(stations)==2
    sol=root(lambda t:s.calc_ut(t,s.SUN,F)[0][0]-90,jd(250,6,20),jd(250,6,26))
    print('Swiss',s.version,'stations',[(label(t),pos(t)) for t in stations],'solstice',label(sol),pos(sol))
    wu5=(jd(250,6,17),jd(250,7,17)); wu7=(jd(250,8,15),jd(250,9,14))
    for name,(a,b) in [('May',wu5),('July',wu7),('all',(start,end+1))]:
        idx=[i for i,t in enumerate(ts) if a<=t<b]
        print(name)
        for k,n in enumerate(STARS):
            i=min(idx,key=lambda i:rr[i][0][k]);t=ts[i]
            print(n,label(t),round(rr[i][0][k],5),'speed',round(ss[i],5),'alt',round(alt(t,s.MARS),2),'sun',round(alt(t,s.SUN),2))
        best=min(idx,key=lambda i:min(rr[i][0]));print('any min',label(ts[best]),min(rr[best][0]))
        vis=[i for i in idx if alt(ts[i],s.MARS)>0 and alt(ts[i],s.SUN)<-6]
        i=min(vis,key=lambda i:min(rr[i][0]));print('night any',label(ts[i]),rr[i], 'alt',alt(ts[i],s.MARS),alt(ts[i],s.SUN))
    for k,n in enumerate([*STARS,'any']):
        vals=[v[0][k] if k<6 else min(v[0]) for v in rr]
        print(n)
        for r in (0.5,1,2,3,5):
            spans=intervals(ts,vals,r);print(r,tuple(round(x,4) for x in measures(spans,stations)),[(label(a),label(b)) for a,b in spans])
    print('solstice mean equator south order', sorted(((n,mean_of_date(*star(n,sol),sol)) for n in STARS),key=lambda x:x[1][1]))
    print('solstice PM sensitivity',pos(sol,False)[0])
    print('dates',[(y,m,d,gz(y,m,d)) for y,m,d in [(250,6,17),(250,7,17),(250,8,15),(250,9,14),(252,4,26),(252,5,25)]])
    print('death ordinary month delay days',jd(252,4,26)-sol,jd(252,5,26)-sol)
if __name__=='__main__':main()
