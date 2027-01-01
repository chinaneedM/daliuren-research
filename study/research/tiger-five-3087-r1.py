"""Bifa 91. A tiger in the full ring need not be in the five positions."""
from pathlib import Path
import runpy
import json
from collections import Counter

R=runpy.run_path(str(Path(__file__).with_name('fan-void-3084-r1.py')))
W=R['W']
D=W['D']
L=W['L']
Z=W['Z']
S=W['S']


def mount(k,i,profile,general):
    target=L['PROFILES'][profile].split()[L['ST'].index(k[0])][i]
    seat=W['MOVE'](target,int(k[2:])-1)
    step=1 if seat in '亥子丑寅卯辰' else -1
    branch=W['MOVE'](target,step*'贵蛇朱六勾青空白常玄阴后'.index(general))
    if D['A']['gods'](k,branch,profile)[i]!=general:
        raise ValueError(k)
    return branch,'顺' if step==1 else '逆'


def cases(profile):
    for k,xy,void in S['plates']():
        for i,hour in enumerate('昼夜'):
            branch,direction=mount(k,i,profile,'白')
            if D['C'][D['G'][branch]]==D['G'][k[0]]:
                yield k,hour,xy,branch,direction


def audit():
    out={}
    tables=L['X']['tables']()
    for p in L['PROFILES']:
        hits=list(cases(p))
        rings=Counter()
        direct=Counter()
        for k,h,xy,b,d in hits:
            rings[k[0]+b+h+d]+=1
            if b==xy[0]:
                direct[k[0]+k[2:]+b+h]+=1
        five={}
        for n,t in tables.items():
            summary=Counter()
            missed=Counter()
            for k,h,xy,b,d in hits:
                if L['X']['D']['kind'](t[k])!='三支':
                    missed[k[0]]+=1
                    continue
                marks=R['P']['positions'](xy+t[k],b)
                summary[k[0]+h+(marks or '无')]+=1
            five[n]=dict(counts=dict(sorted(summary.items())),missing=dict(missed))
        out[p]=dict(rings=dict(rings),direct=dict(direct),five=five)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
