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

W='午辰寅'


def audit():
    out={}
    pool={}
    for k,b,u,x,t in entries():
        if u=='午辰戌申':
            pool[k]=[b,u]
        if k not in ('庚子3','庚午3'):
            continue
        G=L['Q']['analyze'](k)
        out[k]=dict(base=b,lessons=G['lessons'],depth=G['depths'],generals=gods(k,u),
                    transGenerals=gods(k,W),trans=t,flags=E['flags'](k,W),
                    slots=[i+1 for i,(a,z) in enumerate(zip(u,'午辰戌申')) if a!=z],
                    selfPunishment=k[1]==W[0])
    return dict(chart=out,upperMatches=pool)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
