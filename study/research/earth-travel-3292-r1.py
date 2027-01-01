"""Separate Ding, heavenly horse, post horse, seasonal names and repeated earth."""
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


D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))


def audit():
    cases={}
    summary={}
    for k,b,u,x,t in entries():
        ding=D['ding'](k)
        post=D['post'](k[1])
        for n,w in t.items():
            if not known(w) or not set(w)<=set('辰戌丑未'):
                continue
            assert post not in w
            months=[m for m in range(1,13) if D['horse'](m) in w]
            initial=[m for m in months if D['horse'](m)==w[0]]
            v=cases.setdefault(k,dict(up=u,ding=ding,post=post,tables={}))
            v['tables'][n]=dict(w=w,dingPlaces=[i+1 for i,a in enumerate(w) if a==ding],
                                horse=months,horseInitial=initial)
            row=summary.setdefault(n,Counter())
            row['earth']+=1
            row['distinct']+=int(len(set(w))==3)
            row['ding']+=int(ding in w)
            row['postInLessons']+=int(post in u)
            for m in range(1,13):
                row['D' if ding in w else '-','H' if m in months else '-']+=1
                row['first']+=int(ding==w[0] or m in initial)
    stats={n:{''.join(key):value for key,value in row.items()} for n,row in summary.items()}
    return dict(stats=stats,rows=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
