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

from collections import Counter


def audit():
    src=Path(__file__).resolve().parents[1]/'data'
    a=json.loads((src/'lodge-stages-3192-r1.json').read_text(encoding='utf-8'))['books']
    b=json.loads((src/'meng-four-3275-r1.json').read_text(encoding='utf-8'))
    comp={}
    for n,v in a.items():
        rows=b[n]['rows']
        assert set(v)==set(rows)
        for k,q in v.items():
            w,stage,kind,seats=rows[k]
            assert (q['w'],q['stages'],q['seats'])==(w,stage*3,seats)
        c=Counter((q['stages'][0],q['distinct']) for q in v.values())
        comp[n]={x+str(i):count for (x,i),count in c.items()}
    tables=L['X']['tables']()
    return dict(counts=comp,keys=sum(map(len,a.values())),
                yisi={n:t['乙巳7'] for n,t in tables.items()})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
