"""Keep the noble's heaven sign distinct from its seat, before any relocation."""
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
    out={}
    for k,b,u,x,t in entries():
        d=1-int(k[2:])
        for p in 'ABC':
            q=out.setdefault(p,dict(allDays=Counter(),signed={},earth={}))
            for i,y in enumerate(L['PROFILES'][p].split()[L['ST'].index(k[0])]):
                ground=move(y,-d)
                label=k+'昼夜'[i]
                q['allDays']['examined']+=1
                q['allDays']['onHeaven']+=int(y in '辰戌')
                if ground in '辰戌':
                    q['allDays']['onGround']+=1
                    if d%3==0:
                        q['allDays']['onGroundStep3']+=1
                        q['signed'][label]=[y,ground,t['S']]
                if earth(t['S']):
                    q['earth'][label]=dict(sky=y,ground=ground,
                         position=ground in EARTH,above=y in EARTH,displacement=d%12)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
