"""Bifa 1. Earth and heaven have different centres but adjacency is equivariant."""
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

LU=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))['LU']


def centre(a,b):
    if S['shift'](a,2)==b:
        return S['shift'](a,1)
    if S['shift'](b,2)==a:
        return S['shift'](b,1)
    return ''


def audit():
    books=L['X']['tables']()
    frames={}
    paths={n:{} for n in books}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        j=int(k[2:])-1
        base=S['shift'](xy[0],j)
        low=centre(base,b)
        high=centre(*xy)
        if low:
            frames[k]=dict(xy=xy,base=base,low=low,high=high,pair=pair(k),
                           both=set(pair(k))==set(xy),salary=high==LU[g],
                           onNoble=high in pair(k))
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            seats=E['flags'](k,w)['seats']
            a,c=centre(w[0],w[2]),centre(seats[0],seats[2])
            hand=''.join(p for p,z in zip('干支',base+b) if z==c)
            facing=bool(c and seats[0]==S['shift'](c,1))
            if not hand and not (a and set(w[::2])==set(pair(k))) and k not in ('庚午3','庚午11','庚午12'):
                continue
            paths[n][k]=dict(w=w,xy=xy,seats=seats,hand=hand,forward=facing,
                             high=a,low=c,mid=[centre(*u) for u in (seats[:2],seats[1:])],
                             noble=set(w[::2])==set(pair(k)),top=gods(k,xy),gods=gods(k,w),
                             theft=[r(y,x)=='克' for x,y in zip(w,seats)])
    return dict(frames=frames,paths=paths)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
