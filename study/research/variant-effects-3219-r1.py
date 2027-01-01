"""Which predicates change across the actually legible readings? No emendations."""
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

from collections import Counter
from itertools import combinations

M=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))
LU=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))['LU']
N='KTDFSY'


def fields(k,up,w,mask,top):
    g=k[0]
    m=''.join(mask[Z.index(c)] for c in w)
    step=all(top[Z.index(a)]==b for a,b in zip(w,w[1:]))
    mode,phase=M['label'](w)
    return dict(first=w[0],middle=w[1],last=w[-1],symbols=''.join(sorted(set(w))),
                mask=m,initialVoid=m[0]!='0',anyVoid=m!='000',fullVoid='0' not in m,
                follows=step,inside=w[0] in up,returned=set(w)<=set(up),salary=LU[g] in w,
                phase=phase,mode=mode,initialGhost=r(w[0],g)=='克',
                initialWealth=r(g,w[0])=='克',complete=len(set(up+w))==6 and
                len({Z.index(c)%2 for c in up+w})==1,
                feeds=all(r(a,b)=='生' for a,b in zip(w,w[1:])))


def audit():
    v=json.loads((Path(__file__).resolve().parents[1]/'data/six-independent-3218-r1.json').read_text(encoding='utf8'))
    rows={}
    equality=Counter()
    changed=Counter()
    timing=Counter()
    for k,(up,top,mask,day,night,*words) in v['rows'].items():
        distinct=list(dict.fromkeys(w for w in words if set(w)<=set(Z)))
        for i,j in combinations(range(6),2):
            if words[i] in distinct and words[j] in distinct:
                equality[N[i]+N[j]+('同' if words[i]==words[j] else '异')]+=1
        if len(distinct)<2:
            continue
        assert len(distinct)==2
        left,right=[fields(k,up,w,mask,top) for w in distinct]
        diff=[name for name in left if left[name]!=right[name]]
        changed.update(diff)
        pos=''.join(c for c,x,y in zip('初中末',*distinct) if x!=y)
        timing[pos]+=1
        rows[k]=dict(up=up,forms={w:''.join(n for n,v in zip(N,words) if v==w) for w in distinct},
                     missing={n:w for n,w in zip(N,words) if w not in distinct},different=pos,
                     diff=diff,fields=dict(zip(distinct,[left,right])))
    return dict(pairs=dict(equality),timing=dict(timing),changed=dict(changed),rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
