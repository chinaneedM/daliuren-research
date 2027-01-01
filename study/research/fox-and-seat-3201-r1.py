"""Bifa 12. Day branch versus the fixed ground seat of the first lesson."""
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
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x=xy[0]
        q=r(g,x)
        if q not in ('受克','生'):
            continue
        seat=S['shift'](x,int(k[2:])-1)
        a=r(b,x)=='克'
        c=r(seat,x)=='克'
        if a or c:
            out[k]=dict(xy=xy,seat=seat,branch=a,ground=c,mode=q,mask=E['flags'](k,x)['mask'],
                        gods=gods(k,x),same=seat==b)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
