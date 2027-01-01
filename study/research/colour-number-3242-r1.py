"""Reconstruct the printed upper and lower numbers and isolate competing arithmetic."""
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
    k='甲子4'
    q=L['Q']['analyze'](k)
    a={x:9-i%6 for i,x in enumerate(Z)}
    allpairs={x+y:a[x]*a[y] for x in Z for y in Z}
    cases={}
    for key,b,u,xy,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            pair=w[0]+move(w[0],int(key[2:])-1)
            if allpairs[pair]==54:
                cases.setdefault(n,{})[key]=pair
    mounts=E['T']['D']['A']['L']
    field='午卯子午酉申亥寅卯辰巳午子未丑亥戌酉申'
    g='蛇勾白蛇阴后常青勾六朱蛇白贵空常玄阴后'
    # The upper row of the four lessons is read here in the printed 4,3,2,1 order.
    p=allpairs['午酉']
    return dict(q=q,variants={n:v[k] for n,v in L['X']['tables']().items()},
                numbers=a,product54=[s for s,v in allpairs.items() if v==p],
                cases=cases,field=field,expected=g,profiles=gods(k,field),
                matches=[x for x in Z if mounts['mounts'](k,field,x)['word']==g],
                values=dict(raw=p,twice=p*2,advance=p*10,both=p*20,half=p//2,otherHalf=24//2))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
