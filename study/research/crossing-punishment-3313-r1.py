"""Punishment and break between indexed slots, with and without self-punishment."""
from collections import Counter
from itertools import combinations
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

pair=runpy.run_path(str(Path(__file__).with_name('trine-conflicts-3299-r1.py')))['pair']


def marks(s,edges):
    a={f'{i+1}{j+1}':pair(s[i],s[j]) for i,j in edges}
    f=''.join(a.values())
    return dict(edges=a,pun='刑' in f,br='破' in f,opp='冲' in f,both='刑' in f and '破' in f,
                mutual='子' in s and '卯' in s,linked=any(r(x,y)=='生' or r(y,x)=='生'
                                                        for x,y in combinations(s,2)))


def audit():
    rows={}
    counts={}
    parentChild={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not middle(w) or k[1] not in M:
                continue
            tests={'transfer':marks(w,combinations(range(3),2)),
                   'adjacent':marks(w,[(0,1),(1,2)]),
                   'day':marks(k[1]+w,combinations(range(4),2)),
                   'lessons':marks(k[1]+u[2:]+w,combinations(range(6),2))}
            feeds=''.join(x for x in w if r(x,k[0])=='生')
            born=''.join(x for x in w if r(k[0],x)=='生')
            q=parentChild.setdefault(n,Counter())
            q[('父' if feeds else '-')+('子' if born else '-')]+=1
            v=rows.setdefault(k,dict(w=w,parent=feeds,child=born,scope=k[1]+u[2:]+w,tables='',checks=tests))
            v['tables']+=n
            for field,a in tests.items():
                c=counts.setdefault(n,{}).setdefault(field,Counter())
                for p in ['pun','br','opp','both','linked']:
                    c[p]+=int(a[p])
                if field!='adjacent':
                    c['distinctPun']+=int(a['mutual'])
    return dict(stats=counts,kin=parentChild,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
