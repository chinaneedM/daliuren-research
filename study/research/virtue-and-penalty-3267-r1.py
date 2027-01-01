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

from itertools import permutations,product
from collections import Counter

A=['寅午戌','申子辰','巳酉丑','亥卯未']
B=['巳午未','寅卯辰','申酉戌','亥子丑']
D=dict(zip('甲乙丙丁戊己庚辛壬癸','寅申巳亥巳寅申巳亥巳'))
P=dict(zip(''.join(A),''.join(B)))
# Day, hour, virtue seat, punishment seat
CASES=[('甲戌','辰','未','子'),('己巳','卯','亥','巳'),('庚子','戌','未','寅')]


def solve(day,h,v,p):
    a=D[day[0]]
    b=P[day[1]]
    ds=[d for d in range(12) if move(v,d)==a and move(p,d)==b]
    return dict(virtue=a,penalty=b,delta=ds,general=[move(h,d) for d in ds],
                relation=r(a,b),seats=v+p,seatRelation=r(v,p),
                seatToVirtue=r(v,a),seatToPenalty=r(p,b))


def audit():
    examples={k:solve(k,h,v,p) for k,h,v,p in CASES}
    rev=[]
    candidates=Counter()
    for assignment in product(*(permutations(b) for b in B)):
        f=dict(zip(''.join(A),sum(assignment,())))
        cnt=sum(move(p,(Z.index(D[k[0]])-Z.index(v))%12)==f[k[1]] for k,h,v,p in CASES)
        candidates[str(cnt)]+=1
        if cnt==3:
            rev.append(''.join(f[z] for z in Z))
    domains={}
    for k,b,u,x,t in entries():
        if k[2:]!='1':
            continue
        v,p=D[k[0]],P[k[1]]
        domains[k[:2]]=[v,p,r(v,p),v==p]
    return dict(cases=examples,profile=domains,agreement=dict(candidates),surviving=rev)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
