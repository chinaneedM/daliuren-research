"""Boundary contact and crossing. Keep the named marker distinct from the first exterior sign."""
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



def arc(pair):
    for a,b in [pair,pair[::-1]]:
        d=(Z.index(b)-Z.index(a))%12
        if 0<d<6:
            return ''.join(move(a,i) for i in range(1,d))
    return ''


def describe(pair,w):
    inside=arc(pair)
    if not inside or w[0] not in inside:
        return None
    code=''.join('中' if x in inside else '界' if x in pair else '外' for x in w)
    return dict(inside=inside,code=code,gap=''.join(x for x in inside if x not in w),
                boundary=''.join(x for x in w if x in pair))


def audit():
    examples={}
    out={}
    for k,b,u,xy,t in entries():
        if k in ('庚子2','戊子12','甲子2','丙寅12'):
            w=t['F']
            examples[k]=dict(base=b,upper=xy,words=t,upperRead=describe(xy,w),lowerRead=describe(b,w),
                             mask=E['flags'](k,w)['mask'],generals=gods(k,'巳亥午'))
        for n,w in t.items():
            if not known(w) or not any(move(w[0],d)==w[1] and move(w[1],d)==w[2] for d in (-1,1)):
                continue
            v=describe(xy,w)
            if v:
                out.setdefault(n,{})[k]=dict(upper=xy,w=w,**v)
    return dict(examples=examples,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
