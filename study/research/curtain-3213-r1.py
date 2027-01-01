"""Bifa 3. Invert the time before testing the curtain branch."""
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

def pair(k):
    return ''.join(Z[u.index('贵')] for u in gods(k,Z))


def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        first=S['shift'](b,-S['ST'].index(g))
        for i,t in enumerate('昼夜'):
            active=pair(k)[i]
            h=pair(k)[1-i]
            if h!=xy[0]:
                continue
            rec=dict(pair=active+h,head=first,match=h==first,mask=E['flags'](k,h)['mask'],
                     stage=S['stage'](g,h),ghost=r(h,g)=='克')
            out[k+t]=rec
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
