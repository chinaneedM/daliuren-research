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

from collections import Counter


def audit():
    out={}
    for pair in ('申亥','亥申'):
        a,b=pair
        d=(Z.index(a)-Z.index(b))%12
        books={}
        at={}
        for k,base,u,x,t in entries():
            if int(k[2:])!=1+(-d)%12:
                continue
            pos=''.join('干支'[i] for i in (0,1) if base[i]==b)
            if pos:
                z=L['Q']['analyze'](k)
                at[k]=[pos,u,z['layer'],z['positions'],z['eligible']]
            for n,w in t.items():
                c=books.setdefault(n,dict(counts=Counter(),examples={}))
                if not known(w):
                    c['counts']['缺']+=1
                    continue
                tags=['读']
                if w[0]==a:
                    tags.append('用')
                if all(z in '寅申巳亥' for z in w):
                    tags.append('三孟位')
                    if len(set(w))==3:
                        tags.append('三孟异支')
                if pos:
                    tags.append('临')
                    if w[0]==a:
                        tags.append('临用')
                        c['examples'][k]=[base,x,w,E['flags'](k,w)['mask']]
                c['counts'].update(tags)
        out[pair]=dict(delta=d,hits=at,relation=r(a,b),books=books)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
