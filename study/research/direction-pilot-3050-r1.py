"""B01 geometric pilot, not a glyph match. Requires pyswisseph 2.10.03.
Use mean equator/equinox of date, winter solstice RA=270, dec=-obliquity.
Epoch is a Julian year TT (BCE 1 = 0), not a computed historic civil date.
Fixed rounded J2000 star positions: arcosmos.space/constellations/orion;
no proper motion or ancient brightness changes; belt PM sensitivity separately.
"""
import ctypes as ct
import math
import swisseph as swe
from math import sin, cos, tan, asin, acos, atan2, radians as R, degrees as D

LIB=ct.CDLL(swe.get_library_path())
LIB.swi_precess.argtypes=[ct.POINTER(ct.c_double),ct.c_double,ct.c_int32,ct.c_int]
LIB.swi_precess.restype=ct.c_int
LIB.swi_epsiln.argtypes=[ct.c_double,ct.c_int32]
LIB.swi_epsiln.restype=ct.c_double
# Swiss source default long/short precession Vondrak 2011, from swephexp.h.
STARS={'alpha':(88.792939,7.407064),'beta':(78.634467,-8.201638),
       'gamma':(81.282764,6.349703),'delta':(83.001667,-0.299095),
       'epsilon':(84.053389,-1.201919),'zeta':(85.189694,-1.942574),
       'kappa':(86.939120,-9.669605)}
BELT=('delta','epsilon','zeta')
# Mean epoch; zero PM is a coarse pilot, not an ancient star catalogue.
def epoch(bce):return 1-bce

def jd(y):return 2451545.0+365.25*(y-2000.0)

def mean_pos(ra,dec,y):
 a,d=R(ra),R(dec);v=(ct.c_double*3)(cos(d)*cos(a),cos(d)*sin(a),sin(d))
 assert LIB.swi_precess(v,jd(y),0,-1)==0
 assert abs(sum(x*x for x in v)-1)<1e-10
 return D(atan2(v[1],v[0]))%360,D(asin(v[2]))

def horizon(ra,dec,lst,lat):
 p,d,h=R(lat),R(dec),R(lst-ra)
 east=-cos(d)*sin(h);north=cos(p)*sin(d)-sin(p)*cos(d)*cos(h)
 up=sin(p)*sin(d)+cos(p)*cos(d)*cos(h)
 return D(atan2(east,north))%360,D(asin(max(-1,min(1,up))))

def solstice(y,lat,solar_alt):
 eps=LIB.swi_epsiln(jd(y),0);p=R(lat);d=-eps
 c=(sin(R(solar_alt))-sin(p)*sin(d))/(cos(p)*cos(d))
 if not -1<=c<=1:raise ValueError('no specified dusk')
 lst=(270+D(acos(c)))%360
 assert abs(horizon(270,-D(eps),lst,lat)[1]-solar_alt)<1e-9
 return lst,D(eps)

def sample(bce,lat=35,solar_alt=-6):
 y=epoch(bce);lst,eps=solstice(y,lat,solar_alt)
 return {n:horizon(*mean_pos(a,d,y),lst,lat) for n,(a,d) in STARS.items()}

def south_dist(az):return abs((az-180+180)%360-180)

def pass_gate(rows,width=30,min_alt=10):
 return all(south_dist(az)<=width and h>=min_alt for az,h in rows.values())

def main():
 assert all(abs(a-b)<1e-10 for a,b in zip(mean_pos(84,0,2000),(84,0)))
 epochs=range(1000,9001,500)
 print('Swiss',swe.version,'mean Julian epoch; astronomical year=1-BCE')
 print('BCE az(eps Ori) alt(eps Ori) max7 south distance min7 altitude, all seven')
 for bce in reversed(list(epochs)):
  q=sample(bce);print(bce,*(round(v,3) for v in (*q['epsilon'],max(south_dist(a) for a,h in q.values()),min(h for a,h in q.values()))),pass_gate(q))
 print('fixed broad gates, epoch pass lists')
 for lat in (25,35,45):
  for sun in (0,-6,-12,-18):
   print(lat,sun,{w:[b for b in epochs if pass_gate(sample(b,lat,sun),w)] for w in (15,30,45)})
 print('5000 BCE seven stars at -6 and -12 solar alt',sample(5000),sample(5000,35,-12))
 # geometric controls: orientation is not exclusive to a winter solstice epoch.
 # At upper meridian, northern latitude and declination south of observer implies south transit.
 y=epoch(5000);a,d=mean_pos(*STARS['epsilon'],y)
 print('5000 BCE center upper culmination',horizon(a,d,a,35))
 # Belt PM sensitivity: catalogue summaries Mintaka, Alnilam; SIMBAD zet Ori.
 pm={'delta':(.64,-.69),'epsilon':(1.49,-1.06),'zeta':(3.19,2.03)}
 lst,_=solstice(y,35,-6);base=sample(5000)
 for n,(u,v) in pm.items():
  a,d=STARS[n];years=y-2000
  aa=a+u*years/(3600000*cos(R(d)));dd=d+v*years/3600000
  q=horizon(*mean_pos(aa,dd,y),lst,35)
  print('belt PM sensitivity',n,tuple(round(x-z,6) for x,z in zip(q,base[n])))
 print('north celestial pole elevation independent of epoch',horizon(0,90,10,35))
 assert abs(horizon(0,90,10,35)[1]-35)<1e-9
if __name__=='__main__':main()
