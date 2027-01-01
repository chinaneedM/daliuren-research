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
    examples={}
    grid=Counter()
    for k,b,u,x,t in entries():
        if k[0] not in '戊己':
            continue
        assert r(k[0],'申')=='生'
        if k in ('己巳10','戊寅10','戊子11','己未12'):
            w=t['S']
            examples[k]=dict(base=b,up=u,trans=t,flags=E['flags'](k,w),
                       gods=gods(k,w),shen=gods(k,'申'),place=E['flags'](k,'申'),
                       fromSeat=r(E['flags'](k,'申')['seats'],'申'))
        if '申' in t['S']:
            grid['传见']+=1
            if '申' in x:
                grid['兼上']+=1
            if gods(k,'申')[1]=='贵':
                grid['夜贵']+=1
            if '申' in x and gods(k,'申')[1]=='贵':
                grid['兼上夜贵']+=1
    return dict(examples=examples,grid=dict(grid))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
