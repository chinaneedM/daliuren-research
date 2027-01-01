"""Distinguish decan stem on a sky branch, its seat, and alternative hour stems."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

ST=S['ST']


def hidden(k,p):
    j=(Z.index(p)-Z.index(k[1])+ST.index(k[0]))%12
    return ST[j] if j<10 else '-'


def hits(p,g):
    return p!='-' and S['relations'](p,g)=='克'


def audit():
    tiger={}
    dual={}
    alt={}
    t=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        d=int(k[2:])-1
        hs=hidden(k,y)
        hour=ST[(2*ST.index(g)+Z.index(y))%10]
        if hits(x,g) and hits(hs,g):
            dual[k]=dict(xy=xy,hidden=hs,void=v,hour=hour)
        if hits(x,g) and hits(hour,g):
            alt[k]=xy
        for i,h in enumerate('昼夜'):
            p,_=E['T']['mount'](k,i,'A','白')
            seat=S['shift'](p,d)
            q=hidden(k,p)
            if hits(q,g) or k+h in ('甲子5昼','甲子7昼','甲子9昼','乙丑4昼','戊辰11夜'):
                tiger[k+h]=dict(xy=xy,branch=p,seat=seat,hidden=q,ground=hidden(k,seat),
                                attack=hits(q,g),direct=hits(p,g),seat_empty=seat in v,
                                words={n:m[k] for n,m in t.items()})
    return dict(tiger=tiger,dual=dual,alt=alt)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
