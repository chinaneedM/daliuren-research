"""Locate a named crossing on board, lesson, use or transfer; constrain formal build pairs."""
from collections import Counter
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
    models={}
    for d in [0,3,6,9]:
        for c in [1,2]:
            rows={}
            for m in range(12):
                j=(c-m)%12
                h=(j-d)%12
                if Z[h] in M:
                    rows[Z[m]]=Z[j]+Z[h]
                    assert Z[j] in M and Z[m] not in M
            models[str(d)+'/'+str(c)]=rows
    stats={}
    out={}
    for k,b,u,x,t in entries():
        d=(1-int(k[2:]))%12
        if k[1] not in M or d%3:
            continue
        a={9:'午',3:'酉',6:'反',0:'伏'}[d]
        for n,w in t.items():
            c=stats.setdefault(n,{}).setdefault(a,Counter())
            c['board']+=1
            if not middle(w):
                continue
            c['transfers']+=1
            if d not in (9,3):
                continue
            seats=''.join(move(z,-d) for z in w)
            assert move(a,-d)==('酉' if a=='午' else '午')
            row=out.setdefault(k,dict(up=u,w=w,seats=seats,upper=a,tables=''))
            row['tables']+=n
            for field,value in [('lesson',a in u),('initial',a==w[0]),('any',a in w),
                                ('lessonNotAny',a in u and a not in w),('both',a in u and a==w[0])]:
                c[field]+=int(value)
    return dict(stats=stats,rows=out,monthToGeneralHour=models)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
