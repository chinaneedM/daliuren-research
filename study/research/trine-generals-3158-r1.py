"""Bifa 31–32. The trine, member order, and the generals' order are independent fields."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']


def audit():
    out={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        if k[0] not in '丙癸':
            continue
        for n,t in books.items():
            w=t[k]
            if set(w)!=set('巳酉丑'):
                continue
            for i,h in enumerate('昼夜'):
                seq=E['T']['D']['A']['gods'](k,w)[i]
                row=dict(w=w,gods=seq,allEarth=all(S['relations'](HOME[a],'戊')=='同' for a in seq),
                         xy=xy,mask=E['flags'](k,w)['mask'])
                out.setdefault(n,{})[k+h]=row
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
