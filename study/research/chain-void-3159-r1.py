"""Bifa 31. Tag oriented chains and all four void states without discarding reversals."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

def feed(u,v):
    return S['relations'](u,v)=='生'


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    cited={}
    for k,xy,v in S['plates']():
        if (k=='辛丑11' or xy[0]=='寅' and k[:2]=='辛酉' or xy[0]=='卯' and k[:2]=='癸未'
            or xy[0]=='午' and k[:2] in '甲子 壬申 壬辰 甲申 壬寅 壬子 壬戌'.split()
            or xy[0]=='申' and k[0]=='丙'):
            cited[k]=dict(xy=xy,words={n:t[k] for n,t in books.items()})
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            for d,r in [('正',w),('逆',w[::-1])]:
                if feed(r[0],r[1]) and feed(r[1],r[2]) and feed(r[2],k[0]):
                    out[n][k]=dict(w=w,route=d,mask=E['flags'](k,w)['mask'],
                                   seats=E['flags'](k,w)['seats'],target=r[2],
                                   aligned=E['flags'](k,w)['seats'][1:]==w[:2])
    return dict(books=out,cited=cited)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
