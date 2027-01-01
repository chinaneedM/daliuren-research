"""Derive all-earth triples without importing any transmission table."""
import json
import runpy
from pathlib import Path

A=runpy.run_path(str(Path(__file__).with_name('outside-first-3234-r1.py')))
J=runpy.run_path(str(Path(__file__).with_name('trine-proof-3290-r1.py')))
E=set('辰戌丑未')
attack=A['attacks']


def still(g,b):
    # Direct stem-home conquest on Yi/Gui, otherwise follow the day parity.
    a=A['H'][g]
    first=a if (A['G'].index(g)%2==0 or attack(a,g) or attack(g,a)) else b
    if first not in E:
        return None
    if first=='辰':
        return '辰'+b+{'丑':'戌','未':'丑'}[b] if b in E else None
    if first=='戌':
        # No actual first Xu (Xin is yin and the day branch cannot be Xu).
        raise ValueError(g+b)
    return '丑戌未' if first=='丑' else '未丑戌'


def audit():
    matches={}
    pool={}
    n={'伏':0,'另取':0,'非三步':0,'无土候选':0,'比后无土':0,'涉害失土':0,'取土':0}
    for i in range(60):
        g,b=A['G'][i%10],A['Z'][i%12]
        day=g+b
        for j in range(1,13):
            k=day+str(j)
            if j==1:
                n['伏']+=1
                w=still(g,b)
                if w:
                    matches[k]=w
                continue
            path,u,w=A['select'](i,j)
            if w:
                n['另取']+=1
                assert not set(w)<=E
                continue
            if (1-j)%3:
                n['非三步']+=1
                continue
            low=g+u[0]+b+u[2]
            raw=([x for x,y in zip(u,low) if attack(y,x)] or
                 [x for x,y in zip(u,low) if attack(x,y)] or
                 [x for x in u[1:] if attack(x,g)] or
                 [x for x in u[1:] if attack(g,x)])
            assert raw
            if not E.intersection(raw):
                n['无土候选']+=1
                continue
            a=J['generate'](g,b,1-j)
            assert set(raw)==set(a['pool'])
            pool[k]=a
            if not E.intersection(a['keep']):
                n['比后无土']+=1
            elif a['w'][0] not in E:
                n['涉害失土']+=1
            else:
                assert set(a['w'])<=E
                n['取土']+=1
                matches[k]=a['w']
    return dict(counts=n,rows=pool,earth=matches)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
