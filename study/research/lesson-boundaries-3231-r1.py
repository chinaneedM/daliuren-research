"""Distinguish leaving the first and third uppers from leaving all four."""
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



def marks(w,p):
    return ''.join('内' if x in p else '外' for x in w)


def audit():
    control={}
    books={}
    for k,b,u,xy,t in entries():
        if k in ('庚午4','辛未4','丁亥11','丁酉2','辛亥2'):
            control[k]=dict(base=b,up=u,upper=xy,tables=t)
        for n,w in t.items():
            if not known(w):
                continue
            row=books.setdefault(n,{'four':{},'upper':{},'base':{},'conflict':[],'reentry':[],'other':[]})
            for name,target in [('four',u),('upper',xy),('base',b)]:
                code=marks(w,target)
                row[name][code]=row[name].get(code,0)+1
            if marks(w,u)=='内外内':
                if all(move(x,1-int(k[2:]))==y for x,y in zip(w,w[1:])):
                    assert w[0] in u[1::2] and w[0] not in xy
                    assert w[2] in xy and w[2] not in u[1::2]
                    row['reentry'].append(dict(key=k,up=u,w=w))
                else:
                    row['other'].append(k)
            if (w[0] in u and w[-1] not in u)!=(w[0] in xy and w[-1] not in xy):
                row['conflict'].append(k)
    return dict(controls=control,books=books)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
