"""Check four builds separately in upper gods, transmissions and expanded sets."""
from itertools import product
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



def free(target):
    hits=[]
    for h,b,d in product(Z,Z,range(12)):
        u=move(h,d)+move(h,d*2)+move(b,d)+move(b,d*2)
        if set(target+b)<=set(u):
            hits.append([h,b,d,u])
    return hits


def audit():
    examples={}
    real=[]
    for k,b,u,x,t in entries():
        if set('子申酉'+b[1])<=set(u):
            real.append(k)
        if k not in ('乙巳5','甲子2','辛亥2','戊子6','戊子8'):
            continue
        assert len(set(t.values()))==1
        w=t['S']
        row=dict(up=u,transmission=w,returning=set(w)<=set(u))
        if k in ('乙巳5','甲子2'):
            year,month,hour,general='子申酉巳' if k=='乙巳5' else '戌丑丑子'
            assert move(hour,1-int(k[2:]))==general
            four=year+month+b[1]+hour
            row.update(builds=four,general=general,
                       missing={label:''.join(c for c in dict.fromkeys(four) if c not in domain)
                                for label,domain in [('上',u),('传',w),('上与日支',u+b[1]),('上与传',u+w)]})
        examples[k]=row
    return dict(examples=examples,actual=real,free=free('子申酉'),control=free('戌丑丑'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
