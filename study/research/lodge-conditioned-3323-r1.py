"""Condition the conflicting rows on a single sexagenary sequence per month."""
from pathlib import Path
import runpy
import json
from datetime import date,timedelta
C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))

R=runpy.run_path(str(Path(__file__).with_name('double-season-3320-r1.py')))
B=runpy.run_path(str(Path(__file__).with_name('lodge-bounds-3322-r1.py')))
D=B['D']
NAMES=['甲乙丙丁戊己庚辛壬癸'[i%10]+R['Z'][i%12] for i in range(60)]


def audit():
    lists={p:s.split() for p,s in R['LONG'].items()}
    S=R['audit']()['S']
    strict={'午':['午酉'],'酉':['酉午'],'子':['子卯','子酉'],'卯':['卯酉']}
    policies={'listed':lists}
    for tag in ['literal','twoWays','computed']:
        choices={}
        for p in lists:
            good={k[:2] for pair,days in S['pairs'].items() if pair[0]==p
                  and (tag!='literal' or pair in strict[p]) for k in days}
            choices[p]=sorted(good if tag=='computed' else good.intersection(lists[p]))
        policies[tag]=choices
    targets=D['targets']()
    out={}
    clashes=B['audit']()
    for tag,choices in policies.items():
        conflicts={}
        n=0
        for m in range(1,13):
            for i,first in enumerate(NAMES):
                name=lambda d:NAMES[(i+d-1)%60]
                active={(d,p) for a,d,p in targets if a==m and name(d) in choices[p]}
                n+=len(active)
                if not active:
                    continue
                bad=[[d,p,name(d),e,q,name(e)] for d,p,e,q,_ in clashes[str(m)]['pairs']
                      if (d,p) in active and (e,q) in active]
                best=B['optimize'](active,range(28),[0,1])['score']
                if best<len(active):
                    conflicts[f'{m}-{first}']=dict(count=len(active),best=best,pairs=bad)
        out[tag]=dict(choices=choices,items=n,conflicts=conflicts)
    examples={}
    tables={k:t for k,b,u,x,t in R['entries']()}
    for first,days in [('1999-07-13',(24,26)),('2008-07-03',(24,27))]:
        start=date.fromisoformat(first)
        base=C['cycle'](C['jdn'](start)+49)
        tag='6-'+base
        pairs=out['literal']['conflicts'][tag]['pairs']
        assert len(pairs)==1
        for d,h,ab in zip(days,'酉卯',['子卯','酉午']):
            t=start+timedelta(days=d-1)
            day=C['cycle'](C['jdn'](t)+49)
            assert day==C['cycle']((t-date(2000,1,7)).days)
            delta=(R['Z'].index('午')-R['Z'].index(h))%12
            k=day+str(1+(-delta)%12)
            assert (6,d,ab[0]) in targets and day in policies['literal'][ab[0]]
            assert R['move'](ab[0],-delta)==ab[1] and tables[k]['S'][0]==ab[0]
            examples[t.isoformat()]=dict(start=base,lunarDay=d,key=k,hour=h,required=ab,
                                         gang=R['move']('辰',-delta),tables=tables[k])
    return dict(filters=out,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
