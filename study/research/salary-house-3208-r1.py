"""Bifa 8. Salary on the day branch is unique before transmissions and void filters."""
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


def audit():
    books=L['X']['tables']()
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        u=LU[g]
        if xy[1]!=u:
            continue
        flags=''
        if S['stage'](u,b)=='墓':
            flags+='墓'
        if r(b,u)=='克':
            flags+='克'
        if r(u,b)=='生':
            flags+='脱'
        out[k]=dict(xy=xy,u=u,flags=flags,dayTomb=S['stage'](g,b)=='墓',
                    gods=gods(k,u),mask=E['flags'](k,u)['mask'],words={n:t[k] for n,t in books.items()})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
