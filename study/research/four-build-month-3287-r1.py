"""Bind hour to month and displacement before enumerating the three free labels."""
from collections import Counter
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


M=runpy.run_path(str(Path(__file__).with_name('four-build-order-3286-r1.py')))


def permitted(s,day,d,c):
    labels=set(s)
    if day not in labels:
        return set()
    return {y+m+day+h for m in labels for h in [Z[(c-Z.index(m)-d)%12]]
            if h in labels for y in labels}


def audit():
    result={}
    for c in (1,2):
        hist={}
        byTable={}
        small={}
        def add(tag,rows):
            bins=hist.setdefault(tag,[0]*4)
            for f in rows:
                bins[len(set(f))-1]+=1
        for k,b,u,x,t in entries():
            d=1-int(k[2:])
            domains=M['P']['domains'](k,b,u,t['S'])
            a,l,h,w,g=[permitted(s,k[1],d,c) for s in domains.values()]
            p={f for f in l if M['fits'](k,u,f)}
            exact={f for f in p if '1234' in M['fits'](k,u,f)}
            for tag,rows in [('上',a),('课',l),('寄',h),('传',w),('合看',g),('上且传',a&w),
                             ('课且传',l&w),('分课',p),('顺课',exact),('上且回还',a if set(t['S'])<=set(u) else set())]:
                add(tag,rows)
            if exact or any(len(set(f))==4 for f in a):
                small[k]={'ordered':sorted(exact),'fourUpper':sorted(f for f in a if len(set(f))==4)}
            for n,v in t.items():
                z=byTable.setdefault(n,[0]*5)
                if not known(v):
                    continue
                r=permitted(v,k[1],d,c)
                for i,value in enumerate([1,len(r),len(a&r),len(l&r),len(a) if set(v)<=set(u) else 0]):
                    z[i]+=value
        result[str(c)]=dict(hist=hist,tables=byTable,examples=small)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
