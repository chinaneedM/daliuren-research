"""Bifa 11. Who sends the attack, who intercepts it?"""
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
    hidden={n:{} for n in out}
    for n,k,xy,up,w,typ,z in entries():
        g=k[0]
        direct=r(w[0],g)=='克'
        whole=bool(z and r(z,g)=='克')
        if not direct and all(r(u,g)=='克' for u in w[1:]):
            rat=S['ST'][(2*S['ST'].index(g)+Z.index(w[0]))%10]
            idx=(Z.index(w[0])-Z.index(k[1])+S['ST'].index(g))%12
            dec=S['ST'][idx] if idx<10 else '-'
            hidden[n][k]=dict(w=w,xy=xy,rat=rat,dec=dec,ratGhost=r(rat,g)=='克',
                              decGhost=dec!='-' and r(dec,g)=='克',shield=r(xy[0],w[1])=='克',
                              top=gods(k,xy))
        if not (direct or whole):
            continue
        pos=''.join(str(i+1) for i,c in enumerate(up) if c==w[0])
        rescue=''.join(str(i+1) for i,c in enumerate(xy) if r(c,z if whole else w[0])=='克')
        if not rescue:
            continue
        out[n][k]=dict(w=w,up=up,pos=pos,typ=typ,direct=direct,whole=whole,rescue=rescue,
                       gods=gods(k,w),top=gods(k,xy),mask=E['flags'](k,w)['mask'],
                       topMask=E['flags'](k,xy)['mask'])
    return dict(visible=out,hidden=hidden)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
