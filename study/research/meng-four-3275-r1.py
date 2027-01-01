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

M=set('寅巳申亥')
fwd='寅巳申 巳申亥 申亥寅 亥寅巳'.split()
rev=[''.join(reversed(x)) for x in fwd]


def audit():
    out={}
    for k,b,u,x,t in entries():
        d=(1-int(k[2:]))%12
        for n,w in t.items():
            a=out.setdefault(n,dict(counts=Counter(),rows={},off=[],aliases=[]))
            if not known(w):
                a['counts']['缺']+=1
                continue
            if not set(w)<=M:
                continue
            stage=S['stage'](w[0],move(w[0],-d))
            kind='顺' if w in fwd else '逆' if w in rev else '余'
            a['counts'].update(['见',stage,kind])
            if len(set(w))==3:
                a['counts']['异支']+=1
            if d%3:
                a['off'].append(k)
            if (kind=='顺')!=(d==3) or (kind=='逆')!=(d==9):
                a['aliases'].append(k)
            a['rows'][k]=[w,stage,kind,E['flags'](k,w)['seats']]
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
