"""Distinguish upper positions, literal lessons, homed stems and transmissions."""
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


CASES={'乙巳5':'子申巳酉巳','癸酉5':'巳丑酉巳丑','甲子2':'戌丑子丑子'}


def domains(k,b,u,w):
    return {'上':u,'课':u+k[1],'寄':u+b,'传':w,'上或传合看':u+w}


def audit():
    cases={}
    for k,b,u,x,t in entries():
        if k not in CASES:
            continue
        assert len(set(t.values()))==1
        w=t['S']
        four=CASES[k][:4]
        assert move(four[3],1-int(k[2:]))==CASES[k][-1]
        low=k[0]+u[0]+k[1]+u[2]
        assert set(u+low)&set(Z)==set(u+k[1])
        loc={z:[str(i+1)+side for i,pair in enumerate(zip(u,low))
                for side,v in zip('上下',pair) if v==z] for z in four}
        cases[k]=dict(four=four,lessons=[a+b for a,b in zip(u,low)],locations=loc,
                      transmission=w,byDomain={name:set(four)<=set(s)
                      for name,s in domains(k,b,u,w).items()},returning=set(w)<=set(u),
                      generals=gods(k,w))
    bounds={}
    for k,b,u,x,t in entries():
        for name,s in domains(k,b,u,t['S']).items():
            row=bounds.setdefault(name,[0,0,0])
            if k[1] not in s:
                continue
            n=len(set(s))
            row[0]+=1
            row[1]+=n**3
            row[2]+=(n-1)*(n-2)*(n-3)
    return dict(cases=cases,bounds=bounds)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
