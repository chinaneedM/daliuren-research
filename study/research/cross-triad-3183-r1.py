"""Bifa 21. Crossed harmony before and after trine, Ding, and the void filters."""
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
M=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
U=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))


def audit():
    out={}
    plates=cross()
    for n,t in L['X']['tables']().items():
        rows={}
        for k,v in plates.items():
            w=t[k]
            kind=L['X']['D']['kind'](w)
            z=M['ding'](k)
            item=dict(xy=v['xy'],w=w,ding=z,upper=E['flags'](k,v['xy'])['mask'])
            if kind=='三支':
                item.update(triad=U['label'](w)[0]=='合',first=w[0]==z,
                            mask=E['flags'](k,w)['mask'],p=M['positions'](v['xy']+w,z))
            rows[k]=item
        out[n]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
