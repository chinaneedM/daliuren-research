"""Cuiyan. Test coverage under coincident stem and branch and the named triples."""
from pathlib import Path
import runpy
import json

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
L=A['L']


def audit():
    tables=L['X']['tables']()
    same={}
    both={}
    checks={}
    for k,xy,v in S['plates']():
        pair=A['noble'](k[0])
        if set(xy)<=set(pair):
            result=same if xy[0]==xy[1] else both
            result[k]=dict(xy=xy,pair=pair,void=v)
        first=k[0]+k[2:]
        if first in ('丙3','丁11','乙5'):
            pos=xy[0]+S['shift'](xy[0],1-int(k[2:]))
            checks[k]=dict(upper=pos,xy=xy,books={n:t[k] for n,t in tables.items()})
    return dict(same=same,both=both,checks=checks)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
