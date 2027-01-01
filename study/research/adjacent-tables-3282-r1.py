"""Scan every table independently of the adjacent generator, then compare."""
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


A=runpy.run_path(str(Path(__file__).with_name('adjacent-proof-3281-r1.py')))
CARDINAL='寅卯辰 巳午未 申酉戌 亥子丑'.split()


def audit():
    gen=A['audit']()
    result={}
    for label,t in L['X']['tables']().items():
        cases={}
        failures={}
        for k,w in t.items():
            for j,d in [(12,1),(2,-1)]:
                if not known(w) or w[1:]!=move(w[0],d)+move(w[0],d*2):
                    continue
                cases[k]=dict(w=w,step=d,oneQuarter=w[::d] in CARDINAL)
            if k[2:] in gen:
                ref=gen[k[2:]]['rows'][k]['w']
                if ref!=w:
                    failures[k]=dict(recorded=w,reference=ref,readable=known(w))
        result[label]=dict(scanned=len(t),hits=cases,differences=failures)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
