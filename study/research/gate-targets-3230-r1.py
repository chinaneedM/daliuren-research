"""Fit stated contact positions, retaining the rejected fixed-direction interpretations."""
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

CASES={'甲申2':(0,0,'子亥戌'),'丁卯2':(1,0,'丑子亥'),
       '辛卯3':(0,2,'丑亥酉'),'乙未11':(1,0,'申戌子'),'辛巳3':(0,2,'丑亥酉')}


def audit():
    out={}
    scope={}
    for k,base,up,xy,t in entries():
        w0=t['F']
        if known(w0):
            for slot,m in enumerate(xy):
                def offset(c):
                    return (Z.index(c)-Z.index(m)+6)%12-6
                positions=[offset(x) for x in w0]
                tests={'初逆':positions[0]==-1,'初顺':positions[0]==1,'末逆':positions[2]==-1,'末顺':positions[2]==1}
                if any(tests.values()):
                    scope[k+'干支'[slot]]=dict(upper=m,w=w0,hits=[p for p,h in tests.items() if h])
        if k not in CASES:
            continue
        i,j,w=CASES[k]
        a=E['flags'](k,w)
        def dist(c,x):
            return (Z.index(x)-Z.index(c)+6)%12-6
        offsets={f+g:dist(c,x) for f,c in [('本',base[i]),('上',xy[i])]
                 for g,x in [('神',w[j]),('座',a['seats'][j])]}
        out[k]=dict(base=base,up=up,target='干支'[i],index=j+1,w=w,mask=a['mask'],
                    seats=a['seats'],offsets=offsets,tables=t,
                    sameMark=''.join(str(h+1) for h,x in enumerate(w) if abs(dist(x,xy[i]))==1))
    trials={p+str(d):[k for k,v in out.items() if v['offsets'][p] not in ([1,-1] if d==0 else [d])]
            for p in ['本神','本座','上神','上座'] for d in [-1,1,0]}
    return dict(rows=out,misses=trials,scope=scope)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
