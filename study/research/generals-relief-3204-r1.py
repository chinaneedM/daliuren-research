"""Bifa 11. Separate the host of the threat from that of its remedy."""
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
        if not z:
            continue
        g,x=k[0],xy[0]
        wordGhost=r(z,g)=='克'
        byTop=wordGhost and r(z,x)=='生' and r(x,g)=='生'
        top=gods(k,xy)
        tags=[]
        gs=gods(k,w)
        for i,u in enumerate(gs):
            h=HOME[u[0]]
            uniform=all(r(HOME[a],h)=='同' for a in u)
            modes=[]
            if uniform:
                if wordGhost and r(z,h)=='生' and r(h,g)=='生':
                    modes.append('传将干')
                if r(h,g)=='克' and r(h,z)=='生' and r(z,g)=='生':
                    modes.append('将传干')
                if r(h,g)=='克' and r(g,z)=='生' and r(z,h)=='克':
                    modes.append('传制将')
            if (g=='乙' and x=='申' and top[i][0]=='贵' and w=='酉丑巳'
                    and u[0]=='蛇' and S['shift'](w[0],int(k[2:])-1)=='巳'):
                modes.append('乙贵德')
            tags.append(modes)
        if byTop or any(tags) or (k[0]=='壬' and x=='卯') or k=='庚午5':
            out[n][k]=dict(w=w,up=up,typ=typ,phase=S['E'][z],byTop=byTop,top=top,
                           tags=tags,gods=gs,mask=E['flags'](k,w)['mask'])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
