"""The set 寅午戌 versus a prescribed order. Replay every possible fire triad."""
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



def audit():
    control={}
    out={}
    for k,b,u,xy,t in entries():
        if k[:2]=='丙午':
            control[k]=dict(up=u,tables=t,q=L['Q']['analyze'](k))
        for n,w in t.items():
            if set(w)==set('寅午戌'):
                out.setdefault(n,{}).setdefault(w,[]).append(k)
    return dict(bingwu=control,books=out,
                readings={w:dict(mask=E['flags']('丙午5',w)['mask'],gods=gods('丙午5',w),
                                 stages=[S['stage']('丙',x) for x in w])
                          for w in ['寅午戌','戌午寅']})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
