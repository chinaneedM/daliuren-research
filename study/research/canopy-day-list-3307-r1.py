"""Recover the list before depth comparison; independently choose from every Wu candidate."""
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

LIST='甲子 癸酉 丙子 戊子 丁酉 庚子 己酉 壬子 辛酉'.split()
J=runpy.run_path(str(Path(__file__).with_name('trine-proof-3290-r1.py')))


def audit():
    tables={}
    derived={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            p=tables.setdefault(n,dict(full=[],reverse=[],reverseFull=[]))
            if w=='午卯子':
                p['full'].append(k)
                if k.endswith('7'):
                    p['reverseFull'].append(k)
            if w=='午子午':
                p['reverse'].append(k)
        if k[2:] not in ['4','7']:
            continue
        a=J['move'](k[0],1-int(k[2:]))
        c=J['move'](k[1],1-int(k[2:]))
        d=1-int(k[2:])
        up=a+J['move'](a,d)+c+J['move'](c,d)
        assert up==u
        if '午' not in up:
            continue
        v=J['generate'](k[0],k[1],d)
        assert v['regular'] and v['path'] in ('贼','克')
        derived[k]=dict(calculated=v,tables=t)
    days=[k[:2] for k,y in derived.items() if k.endswith('4') and '午' in y['calculated']['pool']]
    return dict(listed=LIST,before=days,derived=derived,tables=tables)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
