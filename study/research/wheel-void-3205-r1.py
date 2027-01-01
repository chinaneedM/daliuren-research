"""Bifa 10. Distinguish the wheel from its cutting tool."""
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


def audit():
    books=L['X']['tables']()
    out={}
    for k,xy,v in S['plates']():
        up=''.join(e[0] for e in L['Q']['analyze'](k)['lessons'])
        if '卯' not in up:
            continue
        seat=S['shift']('卯',int(k[2:])-1)
        if not(seat in '申酉' or k[0] in '庚辛' and xy[0]=='卯'):
            continue
        out[k]=dict(up=up,seat=seat,mask=E['flags'](k,'卯')['mask'],gods=gods(k,'卯'),
                    pos=''.join(str(j+1) for j,z in enumerate(up) if z=='卯'),
                    words={n:t[k] for n,t in books.items()})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
