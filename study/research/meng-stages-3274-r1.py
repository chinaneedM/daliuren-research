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

M='寅巳申亥'


def audit():
    ring={}
    for d in range(12):
        table={}
        for a in M:
            seat=move(a,-d)
            table[a]=dict(seat=seat,stage=S['stage'](a,seat),relation=r(a,seat))
            assert S['stage'](a,seat)==S['STAGE'][(3-d)%12]
        ring[str(d)]=table
    cases={}
    for k,b,u,x,t in entries():
        if k in ('甲寅10','丙申10'):
            w=t['S']
            cases[k]=dict(lessons=L['Q']['analyze'](k)['lessons'],trans=t,
                          gods=gods(k,u),transGods=gods(k,w),
                          flags=E['flags'](k,w),links=[r(a,b) for a,b in zip(w,w[1:]+k[0])])
    return dict(ring=ring,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
