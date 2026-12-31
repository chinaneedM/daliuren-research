"""Research only: 196 Julian calendar, candidate Luoyang/Any i; Moshier.
No historical observation time or ancient angular threshold presumed.
"""
import math
import swisseph as s
from scipy.optimize import brentq, minimize_scalar
F=s.FLG_MOSEPH
J=F|s.FLG_EQUATORIAL|s.FLG_J2000|s.FLG_NONUT
EQ=F|s.FLG_EQUATORIAL
SITES={'Luoyang':(112.45,34.62,0),'Anyi candidate':(111.00,35.05,0)}
# SIMBAD zet Tau, Hipparcos 2007A&A...474..653V; PM in mas/year.
RA=15*(5+37/60+38.6854231/3600)
DEC=21+8/60+33.158804/3600
PMRA,PMDEC=1.78,-20.07

def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def label(t):
 y,m,d,h=s.revjul(t,s.JUL_CAL);return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} UT'
def pos(t,p):return s.calc_ut(t,p,J)[0][:2]
def star(t,pm=True):
 yrs=(t+s.deltat(t)-2451545)/365.25
 return (RA+PMRA*yrs/(3600000*math.cos(math.radians(DEC))),DEC+PMDEC*yrs/3600000) if pm else (RA,DEC)
def ang(a,b):
 a,d=map(math.radians,a);b,e=map(math.radians,b)
 return math.degrees(math.acos(max(-1,min(1,math.sin(d)*math.sin(e)+math.cos(d)*math.cos(e)*math.cos(a-b)))))
def pair(t):return ang(pos(t,s.VENUS),pos(t,s.MARS))
def vs(t):return ang(pos(t,s.VENUS),star(t))
def ms(t):return ang(pos(t,s.MARS),star(t))
def speed(t):return s.calc_ut(t,s.VENUS,F|s.FLG_SPEED)[0][3]
def lon_diff(t):return (s.calc_ut(t,s.VENUS,F)[0][0]-s.calc_ut(t,s.MARS,F)[0][0]+180)%360-180
def roots(ts,ys,fn):
 return [brentq(fn,a,b,xtol=1e-9) for a,b,x,y in zip(ts,ts[1:],ys,ys[1:]) if x*y<0 and abs(x-y)<180]
def minima(ts,ys,fn):
 out=[]
 for i in range(1,len(ts)-1):
  if ys[i]<=ys[i-1] and ys[i]<ys[i+1]:
   a=ts[i];o=minimize_scalar(lambda dt:fn(a+dt),bounds=(-1/24,1/24),method='bounded',options={'xatol':1e-8})
   out.append((a+o.x,o.fun))
 return out

def intervals(ts,ys,lim):
 out=[];a=ts[0] if ys[0]<=lim else None
 for t,u,x,y in zip(ts,ts[1:],ys,ys[1:]):
  if (x<=lim)==(y<=lim):continue
  q=t+(u-t)*(lim-x)/(y-x)
  if y<=lim:a=q
  else:out.append((a,q));a=None
 if a is not None:out.append((a,ts[-1]))
 return out

def alt(t,p,site):return s.azalt(t,s.EQU2HOR,site,0,0,s.calc_ut(t,p,EQ)[0][:3])[1]
def details(t):return (label(t),round(pair(t),6),round(vs(t),6),round(ms(t),6),round(speed(t),6),*[tuple(round(alt(t,p,site),3) for p in (s.VENUS,s.MARS,s.SUN)) for site in SITES.values()])
def main():
 print('Swiss',s.version,'sites',SITES,'deltaT seconds',s.deltat(jd(196,7,8))*86400)
 print('columns: date UT, Venus-Mars, Venus-star, Mars-star, Venus lon speed, altitudes V/M/S at sites')
 for year in (195,196):
  a,b=jd(year,1,1),jd(year+1,1,1);ts=[a+k/24 for k in range(round((b-a)*24)+1)]
  p=[pair(t) for t in ts];v=[vs(t) for t in ts];m=[ms(t) for t in ts];sp=[speed(t) for t in ts];ld=[lon_diff(t) for t in ts]
  print(year,'all pair minima',[details(t) for t,_ in minima(ts,p,pair)])
  print('same longitude',[details(t) for t in roots(ts,ld,lon_diff)])
  print('Venus stations',[details(t) for t in roots(ts,sp,speed)])
  print('Venus-star minima',[details(t) for t,_ in minima(ts,v,vs)])
  print('Mars-star minima',[details(t) for t,_ in minima(ts,m,ms)])
  for lim in (1,2,3,5,10):
   vr=intervals(ts,v,lim);pr=intervals(ts,p,lim)
   joint=[(max(a,c),min(b,d)) for a,b in vr for c,d in pr if min(b,d)>max(a,c)]
   print('threshold',lim,'V-star intervals',[(label(a),label(b),round(b-a,5)) for a,b in vr], 'joint with V-M same threshold days',sum(b-a for a,b in joint))
  for site in SITES.values():
   good=[i for i,t in enumerate(ts) if min(alt(t,s.VENUS,site),alt(t,s.MARS,site))>0 and alt(t,s.SUN,site)<-6 and p[i]<5]
   if good:
    k=min(good,key=p.__getitem__);print('visible pair',site,len(good),details(ts[k]))
  if year==196:
   for mm,dd in [(5,1),(7,8),(7,15)]:
    t=jd(year,mm,dd);print('same civil day UT examples',details(t))
   for lim in (1,3,5,10):
    vj=min((max(v[i],p[i]),i) for i in range(len(ts)));print('joint minimax grid',lim,vj[0],details(ts[vj[1]])) if lim==1 else None
   # Test proper-motion sensitivity at the nearest star sample.
   k=min(range(len(ts)),key=v.__getitem__);print('PM sensitivity',label(ts[k]),v[k],ang(pos(ts[k],s.VENUS),star(ts[k],False)))
if __name__=='__main__':main()
