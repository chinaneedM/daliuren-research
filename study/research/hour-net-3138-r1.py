"""Bifa 39. Hold a plate constant, solve for all compatible hour-month pairs."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def hit(x,g):
    return S['relations'](x,g)=='克'


def audit():
    tables=L['X']['tables']()
    cases={}
    counts={}
    for n,t in tables.items():
        slots=[]
        for k,xy,v in S['plates']():
            g=k[0]
            w=t[k]
            if L['X']['D']['kind'](w)!='三支' or not hit(w[0],g):
                continue
            flags=[hit(u,w[0]) for u in w[1:]]
            for hour in Z:
                if hit(hour,g):
                    month=S['shift'](hour,1-int(k[2:]))
                    slots.append((k,hour==w[0],month==w[0],*flags))
        counts[n]=dict(charts=len(set(s[0] for s in slots)),hours=len(slots),
                       identical=sum(s[1] for s in slots),as_month=sum(s[2] for s in slots),
                       middle=sum(s[3] for s in slots),last=sum(s[4] for s in slots),
                       either=sum(any(s[3:]) for s in slots))
    for k,xy,v in S['plates']():
        if k not in ('庚辰3','甲寅6','乙酉9','庚子8','甲申8','乙巳10'):
            continue
        cases[k]=dict(xy=xy,lessons=L['Q']['analyze'](k)['lessons'],
                      pairs=[a+S['shift'](a,1-int(k[2:])) for a in Z if hit(a,k[0])],
                      words={n:t[k] for n,t in tables.items()})
    diff={}
    for k,xy,v in S['plates']():
        s,y=tables['S'][k],tables['Y'][k]
        def signature(w):
            return [hit(w[0],k[0]),hit(w[1],w[0]),hit(w[2],w[0])]
        if (signature(s)[0] or signature(y)[0]) and signature(s)!=signature(y):
            diff[k]=[s,y]
    return dict(cases=cases,counts=counts,diff=diff)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
