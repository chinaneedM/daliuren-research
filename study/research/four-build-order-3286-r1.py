"""Test ordered slots, distinct lesson assignments, and year-led full transmission cycles."""
from itertools import permutations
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


P=runpy.run_path(str(Path(__file__).with_name('four-lessons-scope-3285-r1.py')))


def fits(k,u,four):
    pairs=[a+b for a,b in zip(u,k[0]+u[0]+k[1]+u[2])]
    return [''.join(str(i+1) for i in order) for order in permutations(range(4))
            if all(c in pairs[i] for c,i in zip(four,order))]


def audit():
    perm={}
    cycles={}
    for k,b,u,x,t in entries():
        if k in P['CASES']:
            perm[k]=fits(k,u,P['CASES'][k][:4])
        for n,w in t.items():
            r=cycles.setdefault(n,{})
            if not known(w) or len(set(w))!=3 or k[1]!=w[2]:
                continue
            d=1-int(k[2:])
            four=w+w[0]
            general=move(w[0],d)
            value=(Z.index(general)+Z.index(w[1]))%12
            r[k]=dict(four=four,general=general,monthSum=value,
                      ordinary=move(w[0],d)==w[1] and move(w[1],d)==w[2],
                      cycle=move(w[2],d)==w[0],inUpper=set(w)<=set(u))
    return dict(assignments=perm,cycles=cycles)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
