"""Terminal deities: derive the admissible rotations, then check genuine readings."""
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
    admissible={}
    for sign in (1,-1):
        for d in range(12):
            G='贵蛇朱六勾青空白常玄阴后'
            for i in (3,11):
                g=''.join(G[(i+step*sign*d)%12] for step in range(3))
                if end(g):
                    admissible.setdefault(str(sign*d%12),set()).add(g)
    stats={}
    hits={}
    for k,b,u,x,t in entries():
        d=1-int(k[2:])
        for n,w in t.items():
            c=stats.setdefault(n,Counter())
            if not known(w):
                continue
            c['examined']+=2
            for at,g in zip('昼夜',gods(k,w)):
                if not end(g):
                    continue
                h=hits.setdefault(k+at,{})
                h[n]=dict(w=w,g=g,regular=regular(w,d))
                c[end(g)]+=1
                c[g]+=1
                c['portal']+=int(w[0] in '卯酉')
                c['regular']+=int(regular(w,d))
                if regular(w,d):
                    assert d%12 in [2,4,8,10]
                    assert g[1] in '白蛇'
    return dict(rotations={k:sorted(v) for k,v in admissible.items()},stats=stats,rows=hits)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
