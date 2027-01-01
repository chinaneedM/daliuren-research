"""First/last endpoints with coincident anchors preserved as a separate case."""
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



def side(x,xy):
    return ''.join(s for s,c in zip('干支',xy) if x==c) or '他'


def audit():
    control={}
    books={}
    for k,b,u,xy,t in entries():
        if k in ('丁酉2','丁亥11','癸未12','己酉2'):
            control[k]=dict(base=b,up=u,upper=xy,tables=t,q=L['Q']['analyze'](k))
        for n,w in t.items():
            if not known(w):
                continue
            a,z=side(w[0],xy),side(w[-1],xy)
            record=books.setdefault(n,dict(pairs={},double=[],outside=[],middle=[],not_return=[]))
            record['pairs'].setdefault(a+'→'+z,[]).append(k)
            if xy[0]==xy[1] and w[0]==w[-1]==xy[0]:
                record['double'].append(k)
            if z=='支' and a=='他' and w[0] not in u:
                record['outside'].append(k)
            if (a=='支' and w[1]==xy[0] or a=='干' and w[1]==xy[1]) and w[-1]!=w[1]:
                record['middle'].append(k)
            if (a,z) in [('干','支'),('支','干')] and w[1] not in u:
                record['not_return'].append(k)
    return dict(controls=control,books=books)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
