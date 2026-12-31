"""Research-only Mars and Heart asterism controls; requires pyswisseph.
Julian dates, Luoyang local mean time, geocentric apparent Mars. J2000
star positions with linear proper motions; not a precision ancient star catalogue.
"""
import math
from pathlib import Path
import runpy
import swisseph as swe
D=runpy.run_path(str(Path(__file__).with_name('astro-duration-3031-r1.py')))
intervals=D['intervals']
SITE=(112.45,34.62,0)
F=swe.FLG_MOSEPH
EQ=F|swe.FLG_EQUATORIAL
J2=EQ|swe.FLG_J2000|swe.FLG_NONUT

def ra(h,m,s): return 15*(h+m/60+s/3600)
def dec(d,m,s): return -(d+m/60+s/3600)
# RA, Dec, pmRA*cos(dec), pmDec (mas/year), public modern catalogue summaries
STARS={
 'sigma':(ra(16,21,11.31571),dec(25,35,34.0515),-10.60,-16.28),
 'alpha':(ra(16,29,24),dec(26,25,55),-12.11,-23.30),
 'tau':(ra(16,35,52.9537),dec(28,12,57.658),-8.59,-22.50),
}

def jd(y,m,d,h=19): return swe.julday(y,m,d,h-SITE[0]/15,swe.JUL_CAL)
def label(t):
 y,m,d,h=swe.revjul(t+SITE[0]/360,swe.JUL_CAL)
 return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} LMT'
def gz(y,m,d):
 i=(int(swe.julday(y,m,d,12,swe.JUL_CAL))-2451551)%60
 return '甲乙丙丁戊己庚辛壬癸'[i%10]+'子丑寅卯辰巳午未申酉戌亥'[i%12]
def starpos(n,t,pm=True):
 a,d,u,v=STARS[n]; yrs=(t+swe.deltat(t)-2451545)/365.25
 if pm: a+=u*yrs/(3600000*math.cos(math.radians(d))); d+=v*yrs/3600000
 return a,d

def angle(a,b):
 r,d=map(math.radians,a[:2]); R,D=map(math.radians,b[:2]);
 return math.degrees(math.acos(max(-1,min(1,math.sin(d)*math.sin(D)+math.cos(d)*math.cos(D)*math.cos(r-R)))))

def row(t,pm=True):
 m=swe.calc_ut(t,swe.MARS,J2)[0]; speed=swe.calc_ut(t,swe.MARS,F|swe.FLG_SPEED)[0][3]
 return tuple(angle(m,starpos(n,t,pm)) for n in STARS),speed

def alt(t,planet):
 r=swe.calc_ut(t,planet,EQ)[0]; return swe.azalt(t,swe.EQU2HOR,SITE,0,0,r[:3])[1]

def root(fn,a,b):
 fa=fn(a); fb=fn(b)
 if fa*fb>0: raise ValueError('not bracketed')
 for _ in range(42):
  mid=(a+b)/2
  if mid==a or mid==b: break
  if fn(mid)*fa>0: a=mid
  else: b=mid
 return (a+b)/2

def summary(ts,vals,stations):
 for r in (.5,1,2,3,5):
  spans=intervals(ts,vals,r)
  total,longest,retro=D['measures'](spans,stations)
  print(f' r={r} total={total:.3f} longest={longest:.3f} retro={retro:.3f}',[(label(a),label(b)) for a,b in spans])

def main():
 print('Swiss',swe.version,'dates',gz(107,6,15),gz(107,12,21),'delay',jd(107,12,21)-jd(107,6,15))
 start,end=jd(107,2,1,0),jd(107,10,1,0)
 ts=[start+k/24 for k in range(round((end-start)*24)+1)]
 rows=[row(t) for t in ts]; speeds=[x[1] for x in rows]
 stations=[root(lambda q:row(q)[1],a,b) for a,b,x,y in zip(ts,ts[1:],speeds,speeds[1:]) if x*y<0]
 print('stations',[(label(t),row(t)[0]) for t in stations]); assert len(stations)==2
 for m,d in [(4,9),(4,16),(5,19),(6,15),(6,18),(6,21),(7,19)]:
  t=jd(107,m,d); print(label(t),row(t),'alt mars sun',alt(t,swe.MARS),alt(t,swe.SUN))
 for k,n in enumerate(STARS):
  vals=[v[0][k] for v in rows]; i=min(range(len(vals)),key=vals.__getitem__);print(n,'min',label(ts[i]),vals[i]);summary(ts,vals,stations)
 print('any heart star');summary(ts,[min(v[0]) for v in rows],stations)
 # recorded day: sample 10-min local times, filter geometry, not actual sightings
 day=jd(107,6,15,0); v=[]
 for i in range(144):
  t=day+i/144; d,speed=row(t); ah,sh=alt(t,swe.MARS),alt(t,swe.SUN)
  if ah>0 and sh<-6:v.append((t,d[0],speed,ah,sh))
 print('record date visible',len(v),'range',min(x[1] for x in v),max(x[1] for x in v),'retro',all(x[2]<0 for x in v),'first last',label(v[0][0]),label(v[-1][0]))
 print('pm sensitivity at record date',row(jd(107,6,15),False)[0])

if __name__=='__main__':main()
