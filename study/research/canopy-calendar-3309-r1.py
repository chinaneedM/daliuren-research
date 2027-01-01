"""Modern HKO civil dates, not dates assigned to the historical examples."""
from datetime import date,timedelta
from collections import Counter
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
# Start inclusive, stop exclusive. Lunar month, year-month openers, principal terms.
WINDOWS=[(2,'2026-03-19','2026-04-17',5,20,5,20),
         (5,'2026-06-15','2026-07-14',5,21,7,23),
         (8,'2026-09-11','2026-10-10',7,23,8,23),
         (11,'2026-12-09','2027-01-08',7,22,5,20)]


def dayname(d):
    day=C['cycle']((d-date(2000,1,7)).days)
    assert day==C['cycle'](C['jdn'](d)+49)
    return day


def audit():
    index={k:(u,t) for k,b,u,x,t in entries()}
    def cast(day,h,j):
        k=day+str(1+(Z.index(h)-Z.index(j))%12)
        u,t=index[k]
        w=t['S']
        assert known(w)
        g=gods(k,w)[int(h not in '卯辰巳午未申')]
        return dict(k=k,j=j,h=h,up=u,w=w,g=g,mask=E['flags'](k,w)['mask'],
                    same=''.join(n for n,v in t.items() if v==w),
                    yinOrHe=bool(set(g)&set('阴六')))
    counts={}
    hits={}
    ignored=[]
    for m,start,end,a,b,c,e in WINDOWS:
        start,end=map(date.fromisoformat,(start,end))
        q=counts[str(m)]=Counter()
        for i in range((end-start).days):
            t=start+timedelta(i)
            q['days']+=1
            opening,mid=(a,b) if t.month==start.month else (c,e)
            assert t.day>opening or t.month!=start.month
            if t.day in (opening,mid):
                ignored.append(t.isoformat())
                continue
            day=dayname(t)
            q['included']+=1
            if day[1] not in M:
                continue
            build=(t.month-int(t.day<opening))%12
            assert C['cycle'](t.year-1984-int(t.month==1))=='丙午'
            for h in '子卯午酉':
                q['hours']+=1
                for mode,j in [('节',1-build),('中',1-build+int(t.day<mid)),('朔',-m)]:
                    r=cast(day,h,Z[j%12])
                    q[mode]+=int(middle(r['w']))
                    if middle(r['w']):
                        labels='午'+Z[(m+1)%12]+day[1]+h
                        assert set(labels)<=M
                        q['yinOrHe']+=int(r['yinOrHe'])
                        q['four']+=int(len(set(labels))==4)
                        hits[t.isoformat()+h+mode]=dict(r,labels=labels,build=Z[build],lunarDay=i+1)
    controls={}
    for iso,m,h,a,b in [('2016-02-12',1,'卯',4,19),('2026-08-15',7,'酉',7,23),
                        ('2026-08-18',7,'酉',7,23),('2026-04-14',3,'午',5,20)]:
        t=date.fromisoformat(iso)
        assert a<t.day<b and t.month==m+1
        controls[iso]=[cast(dayname(t),h,Z[(c-m-1)%12]) for c in (1,2)]
    return dict(counts=counts,skipped=ignored,hits=hits,controls=controls)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
