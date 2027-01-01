"""Bifa 21. Direction and referent must both be supplied for each interaction."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

G=runpy.run_path(str(Path(__file__).with_name('six-edges-3178-r1.py')))
r=S['relations']


def cross():
    return {k:v for k,v in G['audit']().items() if v['cross'] and v['dist']}


def audit():
    out={}
    for k,v in cross().items():
        x,y=v['xy']
        h,b=v['base']
        g=k[0]
        out[k]=dict(xy=x+y,base=h+b,
            direct=[r(g,x),r(b,y)],cross=[r(g,y),r(b,x)],
            lodge=[r(h,y),r(b,x)],local=[r(h,x),r(b,y)],
            birth={c:S['stage'](g,y,c)=='生' and S['stage'](b,x,c)=='生' for c in '申寅'})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
