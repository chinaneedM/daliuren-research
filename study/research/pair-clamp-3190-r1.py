"""Bifa 19 and Juan 8. Strict or one-place gap on an arc between two markers."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

move=S['shift']


def arc(pair):
    for a,b in [pair,pair[::-1]]:
        for distance in (4,5):
            if move(a,distance)==b:
                return ''.join(move(a,i) for i in range(1,distance))
    return ''


def check(pair,w):
    interior=arc(pair)
    if not interior or len(set(w))!=3:
        return '-'
    if not any(move(w[0],d)==w[1] and move(w[1],d)==w[2] for d in (1,-1)):
        return '-'
    miss=''.join(x for x in interior if x not in w)
    if not miss:
        return '全'
    if len(miss)==1 and set(w)<=set(pair+interior):
        return ('端' if len(interior)==3 else '内')+miss
    return '-'


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,xy,v in S['plates']():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            base=move(xy[0],int(k[2:])-1)+k[1]
            a,b=check(xy,w),check(base,w)
            if arc(xy) and (a!='-' or b!='-'):
                rows[k]=dict(xy=xy,base=base,w=w,upper=a,lower=b,
                             step=all(move(x,1-int(k[2:]))==y for x,y in zip(w,w[1:])))
        out[n]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
