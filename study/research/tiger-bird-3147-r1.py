"""Bifa 43. Compare fixed homes with active general names in both directions."""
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
        if not k.endswith('11'):
            continue
        for p in L['PROFILES']:
            for i,h in enumerate('昼夜'):
                r=E['T']['D']['A']['gods'](k,'申午辰',p)[i]
                out.setdefault(p,{})[k+h]=r
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
