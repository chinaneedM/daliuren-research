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

M=set('寅巳申亥')


def audit():
    cases={}
    candidates=[]
    for k,b,u,x,t in entries():
        d=(1-int(k[2:]))%12
        if d%3!=1:
            continue
        w=move('酉',-d)+x
        if not set(w)<=M or k[0] not in '乙丁己辛癸':
            continue
        a=L['Q']['analyze'](k)
        direct=a['layer']
        remote=[z for z in u if r(k[0],z) in ('克','受克')]
        candidates.append([k,w,direct,remote,len(set(u))])
        if direct!='无' or remote or len(set(u))!=4:
            continue
        seats=E['flags'](k,w)['seats']
        cases[k]=dict(lessons=a['lessons'],formula=w,mask=E['flags'](k,w)['mask'],
                      seats=seats,stages=''.join(S['stage'](z,c) for z,c in zip(w,seats)),
                      topToBottom=[r(z,c) for z,c in zip(w,seats)],trans=t)
    return dict(cases=cases,candidates=candidates)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
