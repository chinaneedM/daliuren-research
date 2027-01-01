"""Infer candidate days from the written general, ground and derivate generals."""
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


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k[2:]!='6':
            continue
        hour=L['ST'][(2*L['ST'].index(k[0])+3)%10]+'卯'
        for n,w in t.items():
            if not known(w):
                continue
            for p in 'ABC':
                g=gods(k,w,p)[0]
                v=out.setdefault(n,{}).setdefault(p,dict(xu=[],generals=[],joint=[],hour=[],stem=[]))
                if w[0]=='戌':
                    v['xu'].append(k)
                if g=='勾后空':
                    v['generals'].append(k)
                    if w[0]=='戌':
                        v['joint'].append(k)
                        if hour=='辛卯':
                            v['hour'].append(k)
                        if k[0]=='辛':
                            v['stem'].append(k)
    return dict(d=7,gang=move('辰',-7),tables=out,lessons=L['Q']['analyze']('辛卯6'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
