"""Bifa 21. Literal four centres versus layer-specific sanjiao conditions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

G=runpy.run_path(str(Path(__file__).with_name('six-edges-3178-r1.py')))
r=S['relations']


def cross():
    return {k:v for k,v in G['audit']().items() if v['cross'] and v['dist']}
MID=set('子午卯酉')
gods=E['T']['D']['A']['gods']


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,v in cross().items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支' or not set(w)<=MID:
                continue
            xy=v['xy']
            upper=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
            rows[k]=dict(w=w,xy=xy,distinct=len(set(w)),day=k[1] in MID,upper=upper,
                         hourPairs=[h+S['shift'](h,1-int(k[2:])) for h in '子卯午酉'],
                         walk=all(S['shift'](a,1-int(k[2:]))==b for a,b in zip(w,w[1:])),
                         branch=xy[1] in MID,allUpper=set(upper)<=MID,
                         gods=gods(k,w),types=[''.join(str(i) for i,z in enumerate(
                             ['阴六','后朱阴六','朱玄阴六'],1) if set(u)&set(z)) for u in gods(k,w)])
        out[n]=rows
    variants={w:dict(distinct=len(set(w)),mask=E['flags']('辛卯1',w)['mask'],
              gods=gods('辛卯1',w)) for w in ('卯子午','卯子卯')}
    geometry={k:dict(h=v['base'][0],xy=v['xy'],branch=v['xy'][1] in MID)
              for k,v in cross().items() if k[1] in MID}
    return dict(books=out,variants=variants,geometry=geometry)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
