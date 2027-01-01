"""Bifa 40. Require both real generals on the same plate, not a branch pair."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    out={}
    for k,xy,v in S['plates']():
        for j,w in enumerate(E['T']['D']['A']['gods'](k,xy)):
            if set(w)==set('后六'):
                out[k+'昼夜'[j]]=dict(xy=xy,gods=w,mask=E['flags'](k,xy)['mask'],
                           mates=(Z.index(xy[0])+Z.index(xy[1]))%12==1)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
