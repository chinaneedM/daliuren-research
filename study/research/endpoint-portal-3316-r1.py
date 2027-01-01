"""Intersect two readings of each name on the same day, displacement and noble choice."""
from collections import Counter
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

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M


def end(g):
    return {'六后':'狡童','后六':'泆女'}.get(g[::2],'')


def regular(w,d):
    return all(move(a,d)==b for a,b in zip(w,w[1:]))


def audit():
    stats={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            for time,g in zip('昼夜',gods(k,w)):
                four=middle(w) and k[1] in M
                gate=w[0] in '卯酉' and w[0] in x and g[0] in '阴六'
                first=w[0] in '卯酉' and g[0] in '后六'
                terminal=bool(end(g))
                c=stats.setdefault(n,Counter())
                tests=dict(first=first,pair=terminal,firstPair=first and terminal,
                           fourFirst=four and first,fourPair=four and terminal,
                           gateFirst=gate and first,gatePair=gate and terminal,
                           all=gate and four and first and terminal,
                           three=gate and four and first)
                for f,value in tests.items():
                    c[f]+=int(value)
                if first and (four or gate or terminal):
                    rows.setdefault(k+time,{})[n]=dict(w=w,g=g,place=w[0] in x,four=four,
                                                      gate=gate,endpoint=end(g))
    return dict(stats=stats,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
