"""Distinguish uniform movement, a trine, and a free triple."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

ST=S['ST']
TARGETS=['乙丙丁','甲戊庚']


def classify(w):
    for target in TARGETS:
        if set(w)==set(target):
            return target


def ordinary(k,w):
    return ''.join(S['shift'](x,1-int(k[2:])) for x in w[:-1])==w[1:]


def decan(k,w):
    a=S['shift'](k[1],-ST.index(k[0]))
    return ''.join((ST+'--')[(Z.index(x)-Z.index(a))%12] for x in w)


def wu(g,w):
    return ''.join(ST[(2*ST.index(g)+Z.index(x))%10] for x in w)


def audit():
    possible={}
    for label in ['旬']+list(ST):
        rows={}
        for start in Z:
            for d in range(12):
                w=''.join(S['shift'](start,d*i) for i in range(3))
                f=decan('甲子',w) if label=='旬' else wu(label,w)
                if classify(f):
                    rows[w]=dict(move=d,stems=f)
        possible[label]=rows
    actual={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支':
                continue
            a,b=decan(k,w),wu(k[0],w)
            if classify(a) or classify(b):
                rows[k]=dict(word=w,decan=a,wu=b,uniform=ordinary(k,w))
        actual[n]=rows
    return dict(possible=possible,actual=actual)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
