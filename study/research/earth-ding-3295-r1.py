"""Compare visible positions with two possible Ding sources; do not double count a slot."""
from itertools import combinations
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


D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
EARTH=set('丑辰未戌')


def earth(w):
    return known(w) and set(w)<=EARTH


NAMES='一二三四初中末'
CITED={'丁丑1':'初末','丁未1':'一三初','癸未1':'一二三四','癸丑7':'一三初末','丁丑7':'中末'}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in CITED:
            continue
        assert len(set(t.values()))==1
        w=t['S']
        ding=D['ding'](k)
        s=u+w
        rows[k]=dict(word=s,ding=ding,cited=CITED[k],
                     decan=''.join(p for p,c in zip(NAMES,s) if c==ding),
                     home=''.join(p for p,c in zip(NAMES,s) if c=='未'),
                     both=''.join(p for p,c in zip(NAMES,s) if c in '未'+ding))
    consistent={}
    for field in ['decan','home','both']:
        matches={}
        for i in range(1,8):
            for subset in combinations(NAMES,i):
                hit=[k for k,r in rows.items()
                     if len(set(r[field]).intersection(subset))==len(r['cited'])]
                matches[''.join(subset)]=hit
        score=max(map(len,matches.values()))
        consistent[field]=dict(max=score,best={m:v for m,v in matches.items() if len(v)==score})
    return dict(rows=rows,uniform=consistent)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
