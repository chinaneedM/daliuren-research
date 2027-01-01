"""Bifa 63-64. Separate straight, crossed and reversed attacks."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def beats(a,b):
    return S['relations'](a,b)=='克'


def audit():
    rows={}
    tables=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        a=beats(x,g) and beats(y,b)
        c=beats(y,g) and beats(x,b)
        d=beats(g,y) and beats(b,x)
        if a or c or d or (g+b=='辛丑' and S['shift']('酉',int(k[2:])-1)=='巳'):
            z=L['Q']['analyze'](k)
            rows[k]=dict(xy=xy,direct=a,cross=c,reverse=d,void=v,
                         tops=''.join(q[0] for q in z['lessons']),
                         lower=S['relations'](g,b),upper=S['relations'](x,y),
                         xg=S['relations'](x,g),yb=S['relations'](y,b),
                         primary=z['layer'],words={n:t[k] for n,t in tables.items()})
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
