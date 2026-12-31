"""Research only: Julian dates, Moshier, geocentric. No historical-calendar reconstruction.
Tianjin coordinates rounded, no proper motion; Beihe linear proper motion.
All close-approach thresholds are comparison parameters, not ancient units.
"""
import math
import swisseph as s
from scipy.optimize import brentq, minimize_scalar
F=s.FLG_MOSEPH
J=F|s.FLG_EQUATORIAL|s.FLG_J2000|s.FLG_NONUT
EQ=F|s.FLG_EQUATORIAL
SITE=(112.45,34.62,0) # candidate Luoyang, not documented observation site

def ra(h,m,sec=0):return 15*(h+m/60+sec/3600)
def dec(d,m,sec=0):return d+m/60+sec/3600
BEIHE={
 'rho Gem':(ra(7,29,6.71887),dec(31,47,4.3773),159.09,193.29),
 'alpha Gem':(113.6495,31.8883,-206.33,-148.18),
 'beta Gem':(ra(7,45,18.94987),dec(28,1,34.316),-626.55,-45.80),
}
# Coordinates from the rounded Chinese/Western star-name crosswalk.
TIANJIN={n:(ra(h,m),dec(d,k)) for n,h,m,d,k in [
 ('gamma Cyg',20,22.2,40,15),('delta Cyg',19,45,45,8),('30 Cyg',20,13.3,46,49),
 ('alpha Cyg',20,41.4,45,17),('nu Cyg',20,57.2,41,10),('tau Cyg',21,14.8,38,3),
 ('upsilon Cyg',21,17.9,34,54),('zeta Cyg',21,12.9,30,14),('epsilon Cyg',20,46.2,33,58)]}

def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def date(t):
 y,m,d,h=s.revjul(t,s.JUL_CAL);return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} UT'
def pos(t,p):return s.calc_ut(t,p,J)[0][:2]
def dot(a,b):
 a,d=map(math.radians,a); b,e=map(math.radians,b)
 return math.sin(d)*math.sin(e)+math.cos(d)*math.cos(e)*math.cos(a-b)
def ang(a,b):return math.degrees(math.acos(max(-1,min(1,dot(a,b)))))
def gb(a):return math.degrees(math.asin(max(-1,min(1,dot(a,(192.85948,27.12825))))))
def star(t,n,pm=True):
 a,d,u,v=BEIHE[n]; years=(t+s.deltat(t)-2451545)/365.25
 return (a+u*years/(3600000*math.cos(math.radians(d))),d+v*years/3600000) if pm else (a,d)
def near(t,pm=True):
 m=pos(t,s.MARS);return min((ang(m,star(t,n,pm)),n) for n in BEIHE)
def speed(t):return s.calc_ut(t,s.MARS,F|s.FLG_SPEED)[0][3]
def alt(t,p):return s.azalt(t,s.EQU2HOR,SITE,0,0,s.calc_ut(t,p,EQ)[0][:3])[1]
def sunalt(t):return alt(t,s.SUN)
def roots(ts,ys,fn):return [brentq(fn,a,b,xtol=1e-9) for a,b,x,y in zip(ts,ts[1:],ys,ys[1:]) if x*y<0]
def intervals(ts,ys,limit):
 # linear interpolation on hourly samples, with explicit edge handling
 out=[];a=ts[0] if ys[0]<=limit else None
 for t,u,x,y in zip(ts,ts[1:],ys,ys[1:]):
  if (x<=limit)==(y<=limit):continue
  q=t+(u-t)*(limit-x)/(y-x)
  if y<=limit:a=q
  else:out.append((a,q));a=None
 if a is not None:out.append((a,ts[-1]))
 return out

def precess(a,d,t):
 T=(t+s.deltat(t)-2451545)/36525
 zeta=math.radians((2306.2181*T+0.30188*T*T+0.017998*T**3)/3600)
 z=math.radians((2306.2181*T+1.09468*T*T+0.018203*T**3)/3600)
 th=math.radians((2004.3109*T-0.42665*T*T-0.041833*T**3)/3600)
 a,d=map(math.radians,(a,d))
 A=math.cos(d)*math.sin(a+zeta)
 B=math.cos(th)*math.cos(d)*math.cos(a+zeta)-math.sin(th)*math.sin(d)
 C=math.sin(th)*math.cos(d)*math.cos(a+zeta)+math.cos(th)*math.sin(d)
 return math.degrees(math.atan2(A,B)+z)%360,math.degrees(math.asin(max(-1,min(1,C))))
def mansion(t,p):
 # Reuse the approximate determinative-star model from 3044, no PM.
 edges=[('Dou',(ra(18,45,39.2),-dec(26,59,27))),('Niu',(ra(20,21,.5),-dec(14,46,53))),('Nu',(ra(20,47,40.3),-dec(9,29,45)))]
 a=s.calc_ut(t,p,EQ|s.FLG_NONUT)[0][0]
 v=[precess(*x,t)[0] for _,x in edges]
 return a,v,next((edges[i][0] for i in range(2) if (a-v[i])%360<(v[i+1]-v[i])%360),'outside')

def main():
 print('Swiss',s.version,'SITE',SITE,'dates in Julian calendar UT')
 for year in (194,195):
  start,end=jd(year,1,1),jd(year+1,1,1)
  ts=[start+i/24 for i in range(round((end-start)*24)+1)]
  v=[pos(t,s.VENUS) for t in ts]; sat=[pos(t,s.SATURN) for t in ts]
  d=[ang(x,y) for x,y in zip(v,sat)];k=min(range(len(ts)),key=d.__getitem__)
  print(year,'Venus-Saturn grid min',date(ts[k]),d[k])
  if 0<k<len(ts)-1:
   # Optimize a small relative coordinate, not absolute JD (bounded tolerance).
   o=minimize_scalar(lambda dt:ang(pos(ts[k]+dt,s.VENUS),pos(ts[k]+dt,s.SATURN)),bounds=(-1/24,1/24),method='bounded',options={'xatol':1e-8})
   t=ts[k]+o.x
   print('refined Venus-Saturn',date(t),o.fun,'altitudes',alt(t,s.VENUS),alt(t,s.SATURN),sunalt(t),'ecliptic longitudes',s.calc_ut(t,s.VENUS,F)[0][0],s.calc_ut(t,s.SATURN,F)[0][0])
   print('mean RA mansion candidates',mansion(t,s.VENUS),mansion(t,s.SATURN))
  vis=[i for i,t in enumerate(ts) if d[i]<2 and sunalt(t)<-6 and alt(t,s.VENUS)>0 and alt(t,s.SATURN)>0]
  if vis:
   i=min(vis,key=d.__getitem__);print('visible geometry closest',date(ts[i]),d[i],len(vis),'altitudes',alt(ts[i],s.VENUS),alt(ts[i],s.SATURN),sunalt(ts[i]))
  else:print('no hourly visible geometry within 2 deg')
  gv=[gb(x) for x in v]
  for t in roots(ts,gv,lambda t:gb(pos(t,s.VENUS))):
   print('galactic equator cross',date(t),'nearest Tianjin member (no PM)',min((ang(pos(t,s.VENUS),p),n) for n,p in TIANJIN.items()))
  tv=min((ang(p,a),i,n) for i,p in enumerate(v) for n,a in TIANJIN.items());print('annual nearest Tianjin member',date(ts[tv[1]]),tv[0],tv[2])
  mars=[pos(t,s.MARS) for t in ts]
  sp=[speed(t) for t in ts];st=roots(ts,sp,speed)
  print('Mars stations',[(date(t),near(t)) for t in st])
  ranges=intervals(ts,sp,0)
  for n in BEIHE:
   a=[ang(p,star(t,n)) for p,t in zip(mars,ts)];i=min(range(len(ts)),key=a.__getitem__)
   print('Mars closest',n,date(ts[i]),a[i], 'speed',sp[i], 'no PM',ang(mars[i],star(ts[i],n,False)))
  a=[min(ang(p,star(t,n)) for n in BEIHE) for p,t in zip(mars,ts)]
  for lim in (1,2,3,4,5):
   spans=intervals(ts,a,lim);lens=[y-x for x,y in spans]
   overlaps=[max(0,min(y,v)-max(x,u)) for x,y in spans for u,v in ranges]
   print('Beihe min-member threshold',lim,'total',sum(lens),'longest',max(lens,default=0),'retro total',sum(overlaps),'retro longest',max(overlaps,default=0),'spans',[(date(x),date(y)) for x,y in spans])
  print('sample end boundary values',a[0],a[-1])
if __name__=='__main__':main()
