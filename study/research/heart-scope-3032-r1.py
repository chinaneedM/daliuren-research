"""Research-only comparison: named star vs right-ascension lunar mansion.
IAU 1976 precession (approximate at 107 CE); modern determinative candidates.
"""
from math import sin,cos,asin,atan2,radians,degrees
from pathlib import Path
import runpy
import swisseph as swe
M=runpy.run_path(str(Path(__file__).with_name('mars-heart-107-3031-r1.py')))
TAIL=(M['ra'](16,51,52.22835487),M['dec'](38,2,50.63807),-10.451,-18.315)

def mean_of_date(star,t,pm=True):
 a,d,u,v=star; T=(t+swe.deltat(t)-2451545)/36525
 if pm:
  a+=u*100*T/(3600000*cos(radians(d))); d+=v*100*T/3600000
 a,d=map(radians,(a,d)); zeta=radians((2306.2181*T+.30188*T*T+.017998*T**3)/3600); z=radians((2306.2181*T+1.09468*T*T+.018203*T**3)/3600); th=radians((2004.3109*T-.42665*T*T-.041833*T**3)/3600)
 A=cos(d)*sin(a+zeta); B=cos(th)*cos(d)*cos(a+zeta)-sin(th)*sin(d); C=sin(th)*cos(d)*cos(a+zeta)+cos(th)*sin(d)
 return degrees(atan2(A,B)+z)%360,degrees(asin(max(-1,min(1,C))))

def strip(t,pm=True):
 a=mean_of_date(M['STARS']['sigma'],t,pm)[0]; b=mean_of_date(TAIL,t,pm)[0]
 v=swe.calc_ut(t,swe.MARS,M['EQ']|swe.FLG_NONUT)[0][0]
 return a,v,b

def signed(t,pm=True):
 a,v,b=strip(t,pm); return (v-a+180)%360-180

def main():
 start=M['jd'](107,2,1,0); end=M['jd'](107,10,1,0); ts=[start+k/24 for k in range(round((end-start)*24)+1)]
 for pm in (True,False):
  # within iff both margins nonnegative, using a continuous local RA offset
  rows=[strip(t,pm) for t in ts]; vals=[max(-((v-a+180)%360-180),((v-b+180)%360-180)) for a,v,b in rows]
  # RA difference wraps far from this strip; this window stays near region
  print('PM',pm,'record',strip(M['jd'](107,6,15),pm),'station',strip(M['jd'](107,6,18,.961),pm))
  spans=M['intervals'](ts,vals,0)
  print('spans',[(M['label'](a),M['label'](b),b-a) for a,b in spans]); print('total',sum(b-a for a,b in spans))
  print('max width',max((b-a)%360 for a,v,b in rows))
 # compute RA turning instead of ecliptic longitude
 speeds=[swe.calc_ut(t,swe.MARS,M['EQ']|swe.FLG_SPEED)[0][3] for t in ts]
 roots=[M['root'](lambda q:swe.calc_ut(q,swe.MARS,M['EQ']|swe.FLG_SPEED)[0][3],a,b) for a,b,x,y in zip(ts,ts[1:],speeds,speeds[1:]) if x*y<0]
 print('RA stations',[M['label'](t) for t in roots])
if __name__=='__main__':main()
