"""Test which end feeds which, and whether the first receives the attributed role."""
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


TARGET={'辛酉8':['未子巳'],'甲辰3':['戌申午','戌午申','寅子戌'],'庚午3':['午辰寅','寅子戌']}


def role(g,x):
    if r(x,g)=='生':
        return '生'
    if r(g,x)=='克':
        return '财'
    if r(x,g)=='克':
        return '鬼'
    return '泄' if r(g,x)=='生' else '同'


def audit():
    examples={}
    books={}
    for k,b,u,xy,t in entries():
        if k in TARGET:
            trials={}
            for w in TARGET[k]:
                trials[w]=dict(first=role(k[0],w[0]),last=role(k[0],w[2]),
                               helps=r(w[2],w[0])=='生',mask=E['flags'](k,w)['mask'],
                               follows=E['flags'](k,w)['seats'][1:]==w[:2],gods=gods(k,w))
            examples[k]=dict(up=u,tables=t,trials=trials)
        for n,w in t.items():
            if known(w) and r(w[2],w[0])=='生':
                books.setdefault(n,{}).setdefault(role(k[0],w[0]),[]).append(k)
    return dict(examples=examples,books=books)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
