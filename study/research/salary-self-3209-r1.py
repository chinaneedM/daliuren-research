"""Bifa 7. Hold the branch of salary fixed. Does the general distinguish the days?"""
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

LU=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))['LU']
ding=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))['ding']


def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x=xy[0]
        if x!=LU[g]:
            continue
        idx=(Z.index(x)-Z.index(b)+S['ST'].index(g))%12
        out[k]=dict(xy=xy,stage=S['stage'](g,x),mask=E['flags'](k,x)['mask'],
                    generals=gods(k,x),stem=S['ST'][idx] if idx<10 else '-',ding=ding(k))
    return dict(plates=out,cases=E['probe']([k for k in out if k.endswith('2')]))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
