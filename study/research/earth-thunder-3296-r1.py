"""Test Lei on literal signs, attendant generals and their joint positions."""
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


D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
EARTH=set('丑辰未戌')


def earth(w):
    return known(w) and set(w)<=EARTH


def audit():
    tally={}
    block={}
    traces={}
    for k,b,u,x,t in entries():
        accepted=[n for n,w in t.items() if earth(w)]
        if not accepted:
            continue
        block[k]=dict(stem=k[0],up=u,readings={n:t[n] for n in accepted})
        for p in 'ABC':
            nobles=L['PROFILES'][p].split()[L['ST'].index(k[0])]
            assert not set(nobles)&EARTH
            for n in accepted:
                w=t[n]
                tally.setdefault(n,{}).setdefault(p,Counter())
                for g,word in zip(nobles,gods(k,u+w,p)):
                    assert not set(word[4:])&set('贵六空玄')
                    tally[n][p].update(word[4:])
            if 'S' not in accepted:
                continue
            v=traces.setdefault(p,{})
            for q,s in [('传',t['S']),('二上',x),('四上',u),('两座',b),('四上地座',''.join(move(c,int(k[2:])-1) for c in u))]:
                out=v.setdefault(q,dict(mao=[],liu=[],either=[],same=[]))
                upper={'两座':x,'四上地座':u}.get(q,s)
                for i,word in enumerate(gods(k,upper,p)):
                    key=k+'昼夜'[i]
                    if '卯' in s:
                        out['mao'].append(key)
                    if '六' in word:
                        out['liu'].append(key)
                    if '卯' in s or '六' in word:
                        out['either'].append(key)
                    if any(a+b=='卯六' for a,b in zip(s,word)):
                        out['same'].append(key)
    return dict(tally=tally,earth=block,traces=traces)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
