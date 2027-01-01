
from datetime import date,timedelta
from fractions import Fraction as F
from pathlib import Path
import json
import runpy

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
cycle=C['cycle']
jdn=C['jdn']


def qi(y,k,variable=False):
    n=y-1281
    yr=F('365.2425')-(F(n,1000000) if variable else 0)
    return (F('55.0600')+yr*(n+F(k,24)))%60


def offsets(y,variable):
    # Difference in days from Renxu midnight; choose the closest sexagenary cycle.
    x=(qi(y,2,variable)-58+30)%60-30
    step=(qi(y,3,variable)-qi(y,2,variable))%60
    return [x-step,x,x+step]


NEW={1548:'02-20',1560:'02-06',1572:'01-25',1584:'02-12',1596:'01-29'}
REF={"1548":"https://ctext.org/date.pl?entityid=419830&if=gb&remap=gb&year=26","1560":"https://ctext.org/date.pl?day=&entityid=419830&if=gb&month=&year=g56","1572":"https://ctext.org/date.pl?entityid=559794&if=gb&year=6","1584":"https://ctext.org/date.pl?day=&entityid=136592&if=gb&month=&remap=gb&year=11","1596":"https://ctext.org/date.pl?day=&entityid=136592&if=en&month=&year=g32"}


def audit():
    assert qi(1608,0)==F('29.3575') and qi(1608,3)==F('15.0128125')
    rows={}
    for y in range(1368,1645):
        if cycle(y-1984)[1]!='申':
            continue
        t=date(y,1,20)
        dt=t+timedelta(days=(58-jdn(t)-49+30)%60-30)
        assert cycle(jdn(dt)+49)==cycle((dt-date(2000,1,7)).days)=='壬戌'
        models={}
        for mode in ('datong','shoushi'):
            a,b,c=offsets(y,mode=='shoushi')
            assert -30<=b<30
            win=lambda p,q: 'full' if p<=F(9,24) and q>=F(11,24) else (
                'partial' if p<F(11,24) and q>F(9,24) else 'none')
            models[mode]=dict(offsets=[round(float(i),6) for i in (a,b,c)],
                              termMonth=win(a,c),both=win(b,c))
        births=[[u,u+3,y-u,y-u-2] for u in range(y-84,y-3) if cycle(u-1984)=='戊子']
        assert all(cycle(v-1984)=='辛卯' and m%12==8 and w%12==6 for u,v,m,w in births)
        lunar={}
        if y in NEW:
            first=date.fromisoformat(str(y)+'-'+NEW[y])
            lunar=dict(first=str(first),daysBefore=(first-dt).days,source=REF[str(y)])
        rows[str(y)]=dict(lunar=lunar,date=dt.isoformat(),year=cycle(y-1984),birthPairs=births,models=models)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
