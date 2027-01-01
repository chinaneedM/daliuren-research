"""Test the only surviving wealth, and the placement-independent constraint."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))
r=S['relations']


def audit():
    pools={g:[] for g in S['ST']}
    for g in pools:
        for u,phase in M['GROUPS']['合'].items():
            z='寅巳辰申亥'['木火土金水'.index(phase)]
            if r(z,g)=='克':
                pools[g]=[u,''.join(x for x in u if r(g,x)=='克')]
    books=L['X']['tables']()
    out={n:{} for n in books}
    for k,xy,v in S['plates']():
        g=k[0]
        if not pools[g]:
            continue
        u,wealth=pools[g]
        for n,t in books.items():
            w=t[k]
            if set(w)!=set(u):
                continue
            m=E['flags'](k,w)['mask']
            real=''.join(x for x,f in zip(w,m) if f=='0')
            out[n][k]=dict(w=w,xy=xy,wealth=wealth,mask=m,real=real,
                           strict=len(real)==1 and real==wealth,middle=w[1]==wealth,
                           controls=r(xy[0],u[1])=='克',
                           xyMask=E['flags'](k,xy)['mask'])
    return dict(pools=pools,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
