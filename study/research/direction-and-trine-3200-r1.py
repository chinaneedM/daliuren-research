"""Bifa 13 and 14. Compare separate branches, direction, trine and decan scope."""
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


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    days={}
    for k,xy,v in S['plates']():
        g=k[0]
        cash=''.join(x for x in Z if r(g,x)=='克')
        pair=E['flags'](k,xy)['void']
        if set(cash)==set(pair):
            up=''.join(p[0] for p in L['Q']['analyze'](k)['lessons'])
            days[k]=dict(xy=xy,cash=cash,up=up,words={n:t[k] for n,t in books.items()},mask=E['flags'](k,up)['mask'])
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            mode,phase=M['label'](w)
            if phase is None:
                continue
            z='寅巳辰申亥'['木火土金水'.index(phase)]
            rel=r(g,z)
            if rel not in ('克','受克'):
                continue
            out[n][k]=dict(w=w,xy=xy,mode=mode,phase=phase,group=rel,
                           each=[r(g,x) for x in w],mask=E['flags'](k,w)['mask'])
    return dict(days=days,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
