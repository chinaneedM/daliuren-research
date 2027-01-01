"""Check the daily Ding branch, its general, its seat and its actual transmission."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    t=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        ding=S['shift'](b,3-S['ST'].index(g))
        for i,h in enumerate('昼夜'):
            p,turn=E['T']['mount'](k,i,'A','白')
            if p!=ding and S['stage'](g,p)!='墓' and not (S['relations'](p,g)=='克' and p in v):
                continue
            rows[k+h]=dict(tiger=p,seat=S['shift'](p,int(k[2:])-1),turn=turn,ding=ding==p,
                           tomb=S['stage'](g,p)=='墓',void=p in v,ghost=S['relations'](p,g)=='克',
                           pos=[a for a,x in zip('干支',xy) if p==x],
                           words={n:y[k] for n,y in t.items()} if p==ding else {})
    return dict(rows=rows,xin=L['Q']['analyze']('辛卯3'),
                gods=E['T']['D']['A']['gods']('辛卯3','亥酉未丑'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
