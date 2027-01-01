"""Separate all-in, none-in, partial ties and the heavenly general's location."""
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

C=runpy.run_path(str(Path(__file__).with_name('wife-signs-3251-r1.py')))['candidates']


def audit():
    out={}
    for k,b,u,xy,t in entries():
        w=t['S']
        for v in C(k,u,w):
            def signature(scope):
                return ''.join(str(int(bool(set(x)&set(scope)))) for x in v['marks'])
            mark=v['code']
            f=v['target']
            seat=move(f,int(k[2:])-1)
            mode={'111':'全入','000':'全外'}.get(mark,'单入' if mark.count('1')==1 else '双入')
            out[k+v['phase']]=[mark,signature('1234'),signature('567'),mode,f,seat,
                               E['flags'](k,f)['mask'],u,w,v['seen']]
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
