"""Research-only Moshier checks of 217 and 220-221 sky; Julian dates, UT.
Candidate Chengdu site; geometric visibility only. No historical angular threshold inferred.
"""
from itertools import combinations
from math import radians, sin, cos, acos, asin, atan2, degrees
import swisseph as s
F=s.FLG_MOSEPH
EQ=F|s.FLG_EQUATORIAL
P=(s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN)
N=('Mercury','Venus','Mars','Jupiter','Saturn')
SITE=(104.066,30.572,0)
S4=(1,2,3,4)
def jd(y,m,d,h=0): return s.julday(y,m,d,h,s.JUL_CAL)
def label(t):
 y,m,d,h=s.revjul(t,s.JUL_CAL);return f'{y:04d}-{m:02d}-{d:02d} {h:06.3f} UT'
def ang(a,b):
 a,d=map(radians,a);b,e=map(radians,b)
 return degrees(acos(max(-1,min(1,sin(d)*sin(e)+cos(d)*cos(e)*cos(a-b)))))
def arc(x):
 x=sorted(x);return 360-max([b-a for a,b in zip(x,x[1:])]+[x[0]+360-x[-1]])
def sample(t):
 l=[s.calc_ut(t,p,F)[0][:2] for p in P]
 D={(i,j):ang(l[i],l[j]) for i,j in combinations(range(5),2)}
 return l,D
def metrics(row,indices):
 l,D=row;return arc([l[i][0] for i in indices]),max(D[i,j] for i,j in combinations(indices,2))
def scan(a,b,step=1/24):
 ts=[a+i*step for i in range(round((b-a)/step))];rows=[sample(t) for t in ts];return ts,rows
def alt(t,p): return s.azalt(t,s.EQU2HOR,SITE,0,0,s.calc_ut(t,p,EQ)[0][:3])[1]
def show(t,row):
 print(label(t),'lon',*[round(x[0],4) for x in row[0]],'four arc/diam',*[round(x,4) for x in metrics(row,S4)],'five',*[round(x,4) for x in metrics(row,range(5))], 'J dist V/M/S',*[round(row[1][tuple(sorted((i,3)))],4) for i in (1,2,4)])
def main():
 print('Swiss',s.version,'site',SITE)
 # 217 Julian civil year and wider interval covering candidate lunisolar year.
 for a,b in [(jd(217,1,1),jd(218,1,1)),(jd(217,1,1),jd(218,3,1))]:
  ts,rows=scan(a,b);print('range',label(a),label(b),len(ts))
  for ids in list(combinations(range(5),4))+[tuple(range(5))]:
   vals=[metrics(row,ids) for row in rows]
   for k in range(2):
    i=min(range(len(ts)),key=lambda i:vals[i][k]);print('minimum',','.join(N[i] for i in ids),'arc' if k==0 else 'diam',label(ts[i]),round(vals[i][k],5))
  if b==jd(218,3,1):
   for i in (1,2,4):
    k=tuple(sorted((i,3)));j=min(range(len(ts)),key=lambda j:rows[j][1][k]);print('closest to Jupiter',N[i],label(ts[j]),round(rows[j][1][k],5))
   # Every hour (not a guarantee of naked-eye observability).
   for ids in [S4,tuple(range(5))]:
    eligible=[i for i,t in enumerate(ts) if alt(t,s.SUN)<-6 and min(alt(t,P[k]) for k in ids)>5]
    if eligible:
     i=min(eligible,key=lambda i:metrics(rows[i],ids)[1]);print('geometric visibility',ids,len(eligible),label(ts[i]),metrics(rows[i],ids),'altitudes',*[round(alt(ts[i],P[k]),3) for k in ids], 'sun',round(alt(ts[i],s.SUN),3))
    else: print('geometric visibility',ids,0)
 for m,d in [(7,31),(8,31),(9,30),(10,31),(11,30),(12,31)]:
  t=jd(217,m,d,12);show(t,sample(t))
 # "Recently Mars pursued Jupiter" in exhortation after Wei accession and before Shu enthronement.
 # Broad control 220-221, ending 221-05-16 (candidate accession Julian 5/15).
 ts,rows=scan(jd(220,1,1),jd(221,5,16));k=(2,3)
 j=min(range(len(ts)),key=lambda i:rows[i][1][k]);print('recent Mars-Jupiter',label(ts[j]),rows[j][1][k]);show(ts[j],rows[j]);
 for i in range(1,len(ts)-1):
  if rows[i][1][k]<rows[i-1][1][k] and rows[i][1][k]<=rows[i+1][1][k]:show(ts[i],rows[i])
 for d in (15,):
  t=jd(221,5,d,12); n=(int(t)-2451551)%60;print('accession day candidate',label(t),'甲乙丙丁戊己庚辛壬癸'[n%10]+'子丑寅卯辰巳午未申酉戌亥'[n%12])
# Candidate modern determinative stars; compare mean equatorial positions of date.
# Rounded SIMBAD positions and PM in mas/year; beta Ari PM omitted, sensitivity below.
def hms(h,m,ss):return 15*(h+m/60+ss/3600)
def dms(d,m,ss):return d+m/60+ss/3600
STARS=(('Lou beta Ari',hms(1,54,38.41099),dms(20,48,28.9133),0,0),
 ('Wei 35 Ari',hms(2,43,27.114279),dms(27,42,25.737873),8.502,-11.433),
 ('Mao 17 Tau',hms(3,44,52.53709),dms(24,6,48.01626),20.542,-46.081),
 ('Bi eps Tau',hms(4,28,37.000255),dms(19,10,49.563141),107.526,-36.200),
 ('Zi lam Ori',hms(5,35,8.27761),dms(9,56,2.9611),-.34,-2.94))
def mean_ra(st,t,pm=True):
 _,a,d,p,q=st;T=(t+s.deltat(t)-2451545)/36525
 if pm:a+=p*(100*T)/3600000/cos(radians(d));d+=q*(100*T)/3600000
 zeta=radians((2306.2181*T+0.30188*T*T+0.017998*T**3)/3600)
 z=radians((2306.2181*T+1.09468*T*T+0.018203*T**3)/3600)
 th=radians((2004.3109*T-0.42665*T*T-0.041833*T**3)/3600)
 a,d=radians(a),radians(d)
 A=cos(d)*sin(a+zeta);B=cos(th)*cos(d)*cos(a+zeta)-sin(th)*sin(d)
 return degrees(atan2(A,B)+z)%360
def mansion(t,pm=True):
 ra=[mean_ra(st,t,pm) for st in STARS];out=[]
 for p in (s.MARS,s.JUPITER):
  a=s.calc_ut(t,p,EQ|s.FLG_NONUT)[0][0]
  n=next((STARS[i][0] for i in range(len(ra)-1) if (a-ra[i])%360<(ra[i+1]-ra[i])%360),'outside')
  out.append((round(a,5),n))
 return [round(x,5) for x in ra],out

def supplemental():
 t=jd(221,1,17,19);print('221 near, candidate mean RA strip',mansion(t), 'without PM',mansion(t,False))
 print('delta T seconds',s.deltat(t)*86400)
 a,b=jd(220,12,1),jd(221,5,16);ts,rows=scan(a,b)
 visible=[i for i,t in enumerate(ts) if alt(t,s.SUN)<-6 and min(alt(t,p) for p in (s.MARS,s.JUPITER))>5]
 i=min(visible,key=lambda i:rows[i][1][(2,3)]);q=ts[i]
 print('recent visible',label(q),rows[i][1][(2,3)],mansion(q),'altitudes',*[round(alt(q,p),3) for p in (s.MARS,s.JUPITER,s.SUN)])
 # 10-minute visibility cross-check, all of the extended 217 window.
 a,b=jd(217,1,1),jd(218,3,1);counts={i:0 for i in (S4,tuple(range(5)))}
 for k in range(round((b-a)*144)):
  t=a+k/144
  if alt(t,s.SUN)>=-6:continue
  heights=[alt(t,P[i]) for i in range(5)]
  for ids in counts:counts[ids]+=int(min(heights[i] for i in ids)>5)
 print('217 10-minute visibility counts',counts)
if __name__=='__main__':main();supplemental()
