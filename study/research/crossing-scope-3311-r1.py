"""Vary the first transfer's seat and the portal deity without assuming a single definition."""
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
    stats={}
    rows={}
    night={}
    for k,b,u,x,t in entries():
        for a,g in zip(x,gods(k,x)[1]):
            if a in '卯酉' and g in '阴六':
                night[k]=dict(up=u,pair=a+g,readings=t)
        for n,w in t.items():
            if not known(w):
                continue
            for time,g in zip('昼夜',gods(k,w)):
                a=w[0]
                upper=a in x
                locus=''.join(l for l,z in zip('干支',x) if z==a)
                broad=a in '卯酉' and g[0] in '阴六'
                narrow=broad and upper
                four=middle(w) and k[1] in M
                c=stats.setdefault(n,Counter())
                tests=dict(portal=broad,direct=narrow,both=narrow and four,
                           four=four,union=narrow or four,
                           withoutMiddle=narrow and not middle(w),
                           trine=narrow and set(w) in (set('巳酉丑'),set('亥卯未')),
                           pair=set(x)==set('卯酉'),twoGods=set(gods(k,x)['昼夜'.index(time)])==set('阴六'),
                           bothPairs=set(x)==set('卯酉') and set(gods(k,x)['昼夜'.index(time)])==set('阴六'),
                           strict=narrow and g[0]=='六' and g[-1]=='后')
                for f,v in tests.items():
                    c[f]+=int(v)
                if broad:
                    c['door'+a+g[0]]+=int(upper)
                    c['place'+(locus or '外')]+=1
                    row=rows.setdefault(k+time,{})
                    row[n]=[w,g,locus,four]
    return dict(stats=stats,rows=rows,night=night)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
