"""Bifa 11. Initial attacks, then feeds the last. Do not infer causality from the middle."""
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
    controls={n:{} for n in out}
    for n,k,xy,up,w,typ,z in entries():
        g=k[0]
        if g=='丙' and k[2:]=='6':
            controls[n][k]=dict(up=up,w=w,house=r(xy[1],'子')=='克')
        if r(w[0],g)!='克' or r(w[0],w[-1])!='生' or r(w[-1],g)!='生':
            continue
        out[n][k]=dict(w=w,up=up,mask=E['flags'](k,w)['mask'],st=S['stage'](g,w[-1]),
                       house=r(xy[1],w[0])=='克',middle=r(w[1],w[0])=='克',
                       starts=xy[0]==w[0],day=r(g,w[0]))
    implication={g:[a+b for a in Z for b in Z if r(a,g)=='克' and r(b,g)=='生' and r(a,b)!='生'] for g in S['ST']}
    return dict(books=out,controls=controls,counterexamples=implication)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
