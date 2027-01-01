"""Bifa 6. Do the lower positions generate all the upper ones?"""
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

M=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))


def entries():
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        up=''.join(e[0] for e in L['Q']['analyze'](k)['lessons'])
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            typ,p=M['label'](w)
            z='寅巳辰申亥'['木火土金水'.index(p)] if p else None
            yield n,k,xy,up,w,typ,z


def audit():
    out={n:{} for n in L['X']['tables']()}
    for n,k,xy,up,w,typ,z in entries():
        low=k[0]+up[0]+k[1]+up[2]
        a=''.join(str(int(r(x,y)=='生')) for x,y in zip(low,up))
        if a.count('1')<3:
            continue
        seats=E['flags'](k,w)['seats']
        b=''.join(str(int(r(x,y)=='生')) for x,y in zip(seats,w))
        order=''.join(str(int(r(x,y)=='生')) for x,y in zip(w,w[1:]))
        out[n][k]=dict(low=low,up=up,w=w,seats=seats,a=a,b=b,order=order,
                       missing=''.join(c for c in Z[1::2] if c not in up+w),
                       other=''.join(c for c in Z[::2] if c in up+w))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
