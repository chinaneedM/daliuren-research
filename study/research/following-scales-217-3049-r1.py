"""217 relative motion and scale sensitivity. Requires pyswisseph.
Julian dates, daily noon UT, not historical thresholds or naked-eye records.
"""
import math
from itertools import combinations
from collections import Counter
import swisseph as s
F=s.FLG_MOSEPH
EQ=F|s.FLG_EQUATORIAL
SITE=(104.066,30.572,0)
PLANETS=(s.VENUS,s.MARS,s.SATURN)
NAMES=('Venus','Mars','Saturn')

def jd(y,m,d,h=12):return s.julday(y,m,d,h,s.JUL_CAL)
def date(t):
 y,m,d,h=s.revjul(t,s.JUL_CAL);return f'{y:04d}-{m:02d}-{d:02d}'
def angle(a,b):
 x,y=map(math.radians,a);u,v=map(math.radians,b)
 return math.degrees(math.acos(max(-1,min(1,math.sin(y)*math.sin(v)+math.cos(y)*math.cos(v)*math.cos(x-u)))))
def arc(a):
 a=sorted(a);return 360-max([v-u for u,v in zip(a,a[1:])]+[a[0]+360-a[-1]])
def row(t):
 a=[s.calc_ut(t,p,F|s.FLG_SPEED)[0] for p in (*PLANETS,s.JUPITER)]
 d=[angle(x[:2],a[-1][:2]) for x in a[:-1]]
 lon=[(x[0]-a[-1][0]+180)%360-180 for x in a[:-1]]
 vel=[x[3]-a[-1][3] for x in a[:-1]]
 return d,lon,vel,arc([x[0] for x in a]),max(angle(a[i][:2],a[j][:2]) for i,j in combinations(range(4),2))
def runs(days,valid):
 out=[];start=None
 for t,on in zip(days,valid):
  if on and start is None:start=t
  if not on and start is not None:out.append((start,t-1));start=None
 if start is not None:out.append((start,days[-1]))
 return [(date(a),date(b),round(b-a)+1) for a,b in out]
def alt(t,p):return s.azalt(t,s.EQU2HOR,SITE,0,0,s.calc_ut(t,p,EQ)[0][:3])[1]
def main():
 print('Swiss',s.version,'Julian daily noon UT',SITE)
 days=[jd(217,1,1)+i for i in range(365)]
 rows=[row(t) for t in days]
 for m,d in [(1,1),(7,1),(7,31),(8,31),(9,30),(10,31),(11,30),(12,22),(12,31)]:
  t=jd(217,m,d);r=row(t)
  print(date(t),'Jdist',*[round(v,4) for v in r[0]],'signed longitude',*[round(v,4) for v in r[1]],'rel speed',*[round(v,4) for v in r[2]],'arc,diam',round(r[3],4),round(r[4],4))
 # Fixed adjacent-day comparisons; change in aggregate arc vs each distance.
 for a,b,name in [(0,365,'full year'),(181,365,'Jul-Dec')]:
  rr=rows[a:b];tt=days[a:b];flags=[tuple(y<x for x,y in zip(p[0],q[0])) for p,q in zip(rr,rr[1:])];sp=[q[3]<p[3] for p,q in zip(rr,rr[1:])]
  print(name,'day-pairs',len(flags),'each shrinking',[sum(f[i] for f in flags) for i in range(3)],'all shrinking',sum(all(f) for f in flags),'arc shrinking',sum(sp),'arc shrinking but not all',sum(x and not all(f) for x,f in zip(sp,flags)))
  print(name,'all-shrinking runs',runs(tt[1:],[all(f) for f in flags]))
  print(name,'all west of J dates',sum(all(x<0 for x in r[1]) for r in rr),'all east',sum(all(x>0 for x in r[1]) for r in rr))
 # Seven-day net change, NOT daily monotonicity. Windows overlapping.
 for step in (7,30):
  flags=[tuple(y<x for x,y in zip(p[0],q[0])) for p,q in zip(rows,rows[step:])]
  print('net',step,'days window count',len(flags),'all shrinking',sum(all(f) for f in flags),'runs of window end dates',runs(days[step:],[all(f) for f in flags]))
 # Angular thresholds compare as modern analysis, not historical one-to-one mapping.
 for lim in (15,30,33,50,60,90):
  print('threshold',lim,'days four arc',sum(r[3]<=lim for r in rows),'all three distances to J',sum(max(r[0])<=lim for r in rows),'each distance to J',[sum(r[0][i]<=lim for r in rows) for i in range(3)])
 # Paired visibility: sample each local civil day on 30-min grid (48); require solar depression and altitude only.
 c=Counter();vdays=[]
 for i in range(365):
  start=jd(217,1,1,0)+i-SITE[0]/360;eligible=set();all_visible=False
  for k in range(48):
   t=start+k/48
   if alt(t,s.SUN)>=-6 or alt(t,s.JUPITER)<=5:continue
   seen={j for j,p in enumerate(PLANETS) if alt(t,p)>5}
   eligible.update(seen);all_visible|=len(seen)==3
  for j in eligible:c[NAMES[j]]+=1
  if len(eligible)==3:c['all paired same day (not necessarily simultaneous)']+=1
  if all_visible:c['all simultaneous']+=1
  vdays.append(len(eligible))
 print('paired visibility local dates',dict(c))
 print('daily visible paired count histogram',dict(Counter(vdays)))
if __name__=='__main__':main()
