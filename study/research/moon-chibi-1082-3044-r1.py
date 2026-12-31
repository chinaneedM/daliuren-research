"""Research-only lunar geometry. Requires pyswisseph. Not a historical calendar or observation.
Dates Julian unless explicitly stated. LMT=UT+longitude/15. Rounded catalog data.
"""
from math import sin,cos,asin,acos,atan2,radians,degrees
import swisseph as s
F=s.FLG_MOSEPH
EQ=F|s.FLG_EQUATORIAL
J2=EQ|s.FLG_J2000|s.FLG_NONUT
HUANG=(114+51/60+46.61/3600,30+27/60+9.94/3600,0)
KAI=(114.35,34.80,0)
def ra(h,m,sec): return 15*(h+m/60+sec/3600)
def dec(sign,d,m,sec): return sign*(d+m/60+sec/3600)
# Qiu 1991 Table 5: determinative stars, zero proper motion for this coarse test.
# Additional candidates from modern public catalogue summaries and SIMBAD.
STARS={
 'Dou phi Sgr': (ra(18,45,39.2),dec(-1,26,59,27),0,0),
 'Niu beta Cap': (ra(20,21,0.5),dec(-1,14,46,53),0,0),
 'Nu epsilon Aqr': (ra(20,47,40.3),dec(-1,9,29,45),0,0),
 'Xu beta Aqr': (ra(21,31,33.3),dec(-1,5,34,16),0,0),
 'Wei alpha Aqr': (ra(22,5,46.8),dec(-1,0,19,11),0,0),
 'Shi alpha Peg': (ra(23,4,45.5),dec(1,15,12,19),0,0),
 'Bi gamma Peg': (ra(0,13,14.1),dec(1,15,11,1),0,0),
 'Kui eta And': (ra(0,57,12.4),dec(1,23,25,4),0,0),
 'Yunyu kappa Psc': (ra(23,26,55.955872),dec(1,1,15,20.177913),87.005,-95.945),
 'Xuliang1 44 Aqr': (ra(22,17,6.49946),dec(-1,5,23,13.8),-6.05,18.67),
 'Xuliang2 51 Aqr': (ra(22,24,6.88433),dec(-1,4,50,13.2692),26.90,-7.35),
 'Xuliang3 kappa Aqr': (ra(22,37,45.381),dec(-1,4,13,41),-69.411,-119.631),
 'Xuliang4 HD216718': (ra(22,55,10.961633),dec(-1,4,59,16.449139),25.543,-4.823),
}
MANSIONS=list(STARS)[:8]
def jd(d,h=20,site=HUANG,cal=s.JUL_CAL): return s.julday(1082,8,d,h-site[0]/15,cal)
def label(t,site=HUANG,cal=s.JUL_CAL):
 y,m,d,h=s.revjul(t+site[0]/360,cal);return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f}'
def gz(y,m,d,cal=s.JUL_CAL):
 n=(int(s.julday(y,m,d,12,cal))-2451551)%60
 return '甲乙丙丁戊己庚辛壬癸'[n%10]+'子丑寅卯辰巳午未申酉戌亥'[n%12]
def star(name,t,pm=True):
 a,d,p,q=STARS[name];yrs=(t+s.deltat(t)-2451545)/365.25
 if pm:a+=p*yrs/3600000/cos(radians(d));d+=q*yrs/3600000
 return a,d
# IAU1976 mean precession from J2000; compare mean RA with NONUT moon.
def precess(a,d,t):
 T=(t+s.deltat(t)-2451545)/36525
 zeta=radians((2306.2181*T+0.30188*T*T+0.017998*T**3)/3600)
 z=radians((2306.2181*T+1.09468*T*T+0.018203*T**3)/3600)
 th=radians((2004.3109*T-0.42665*T*T-0.041833*T**3)/3600)
 a,d=radians(a),radians(d)
 A=cos(d)*sin(a+zeta);B=cos(th)*cos(d)*cos(a+zeta)-sin(th)*sin(d);C=sin(th)*cos(d)*cos(a+zeta)+cos(th)*sin(d)
 return degrees(atan2(A,B)+z)%360,degrees(asin(max(-1,min(1,C))))
def angle(a,b):
 r,d=map(radians,a[:2]);R,D=map(radians,b[:2]);return degrees(acos(max(-1,min(1,sin(d)*sin(D)+cos(d)*cos(D)*cos(r-R)))))
def altaz(t,p,site,topo=True):
 s.set_topo(*site);r=s.calc_ut(t,p,EQ|(s.FLG_TOPOCTR if topo else 0))[0]
 az,alt,_=s.azalt(t,s.EQU2HOR,site,0,0,r[:3]);return (az+180)%360,alt
def mansion(t,site,topo=True):
 s.set_topo(*site);a=s.calc_ut(t,s.MOON,EQ|s.FLG_NONUT|(s.FLG_TOPOCTR if topo else 0))[0][0]
 p=[precess(*star(n,t),t)[0] for n in MANSIONS]
 for i in range(len(p)-1):
  if (a-p[i])%360<(p[i+1]-p[i])%360:return MANSIONS[i],a,p[i],p[i+1]
 return 'outside modeled range',a,p[0],p[-1]
def sample(t,site=HUANG,pm=True,topo=True):
 s.set_topo(*site);m=s.calc_ut(t,s.MOON,J2|(s.FLG_TOPOCTR if topo else 0))[0]
 az,alt=altaz(t,s.MOON,site,topo);sunalt=altaz(t,s.SUN,site)[1]
 ph=s.pheno_ut(t,s.MOON,F)[1]
 return az,alt,sunalt,ph,{n:angle(m,star(n,t,pm)) for n in STARS}
def main():
 print('Swiss',s.version,'sites',HUANG,KAI,'deltaT seconds',s.deltat(jd(12))*86400)
 start=s.julday(1082,7,28,12,s.JUL_CAL)
 print('month first',start,gz(1082,7,28),'16th',start+15,gz(1082,8,12),'Gregorian',s.revjul(start+15,s.GREG_CAL))
 assert start+15==2116482 and gz(1082,8,12)=='乙未'
 print('day14,15,16,17,18',[(d,gz(1082,8,d)) for d in range(10,15)])
 for d in range(7,15):
  t=jd(d);az,alt,sh,ph,dist=sample(t)
  print(label(t),'alt/az/sun/phase',round(alt,3),round(az,3),round(sh,3),round(ph,6),'mansion',mansion(t,HUANG),'Dou/Niu/Yunyu',*[round(dist[n],3) for n in (MANSIONS[0],MANSIONS[1],'Yunyu kappa Psc')])
 for h in (19,20,20.6,21.45,22,24,28):
  t=jd(12,h);az,alt,sh,ph,dist=sample(t);print('chibi',label(t),round(az,3),round(alt,3),round(sh,3),round(ph,6),[(n,round(dist[n],3)) for n in [MANSIONS[0],MANSIONS[1],'Yunyu kappa Psc']])
 t=jd(12,20,cal=s.GREG_CAL);print('wrong numeric Gregorian',label(t),sample(t)[:4],mansion(t,HUANG))
 for topo in (False,True):
  t=jd(12);print('mansion geocentric/topocentric',topo,mansion(t,HUANG,topo))
 # Entire preceding local day, sampled ten minutes. No claim of actual sighting.
 t0=jd(11,0,KAI);rows=[]
 for i in range(144):
  t=t0+i/144;az,al,sh,ph,dist=sample(t,KAI)
  rows.append((t,al,sh,dist))
 visible=[r for r in rows if r[1]>0 and r[2]<-6]
 for n in list(STARS)[-4:]:
  a=min(rows,key=lambda r:r[3][n]);v=min(visible,key=lambda r:r[3][n]);print(n,'all',label(a[0],KAI),a[3][n],a[1:3],'visible',label(v[0],KAI),v[3][n],v[1:3])
 print('star RA order',sorted([(n,precess(*star(n,t0),t0)[0]) for n in list(STARS)[-4:]],key=lambda r:r[1]))
 for pm in (True,False):
  print('pm control',pm,sample(jd(12),pm=pm)[4]['Yunyu kappa Psc'])
def controls():
 # Historical month starts and lengths from comparative Song calendar table.
 site=KAI;names=list(STARS)[-4:]
 for month,day,n,g,west in [(5,30,30,'己亥',2),(7,28,30,'甲午',2),(11,23,29,'癸未',3)]:
  j0=s.julday(1082,month,day,12,s.JUL_CAL);matches=[]
  for k in range(n):
   y,mm,d,_=s.revjul(j0+k,s.JUL_CAL)
   if gz(y,mm,d)==g:matches.append((y,mm,d))
  assert len(matches)==1
  for y,mm,d in matches:
   t0=s.julday(y,mm,d,-site[0]/15,s.JUL_CAL);rows=[]
   for i in range(144):
    t=t0+i/144;az,al,sh,ph,ds=sample(t,site);rows.append((t,al,sh,ds))
   vis=[r for r in rows if r[1]>0 and r[2]<-6]
   print('record',g,west,y,mm,d)
   for name in names:
    a=min(rows,key=lambda r:r[3][name]);v=min(vis,key=lambda r:r[3][name]);print(name,'whole',label(a[0],site),round(a[3][name],4),'night',label(v[0],site),round(v[3][name],4),round(v[1],1))
if __name__=='__main__':
 main()
 controls()
