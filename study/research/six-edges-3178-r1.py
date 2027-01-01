"""Bifa 22. Distinguish edges: lower, upper, individual and crossed."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']



def audit():
    rows={}
    for k,xy,v in S['plates']():
        b=k[1]
        x,y=xy
        h=S['shift'](x,int(k[2:])-1)
        def mate(a,b):
            return (Z.index(a)+Z.index(b))%12==1
        dist=(Z.index(b)-Z.index(h))%12
        p=dict(upper=mate(x,y),lower=mate(h,b),own=mate(x,h) and mate(y,b),
               cross=mate(x,b) and mate(y,h),first=x==b,second=y==h,
               harm=(Z.index(h)+Z.index(b))%12==7,dist=dist)
        if not (p['upper'] or p['lower'] or p['cross'] or p['own']):
            continue
        rows[k]=dict(xy=xy,base=h+b,**p)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
