"""Candidate time readings under alternate reference points. Do not split diameters arbitrarily."""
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



def time(s,x,y):
    d=(Z.index(x)-Z.index(y))%12
    if d in (0,6):
        return '同' if d==0 else '冲'
    return '来' if (s in '甲丙戊庚壬')==(d<6) else '往'


def audit():
    out={}
    jia={}
    for k,b,u,xy,t in entries():
        if k[0]=='甲':
            q=L['Q']['analyze'](k)
            if q['raw']:
                mode=q['layer']
                possible=q['eligible']
            elif k[2:]=='1':
                mode,possible='伏吟',u[0]
            elif xy[0]==xy[1]:
                mode,possible='八专',move(u[0],2)
            else:
                mode='遥'
                possible=''.join(dict.fromkeys(x for x in u[1:] if r(x,'甲')=='克'))
                assert possible=='申'
            assert not set(possible)&set('亥卯未')
            jia[k]=dict(up=u,raw=q['raw'],mode=mode,possible=possible,top=xy,
                         exceptions={n:w for n,w in t.items() if known(w) and w[0] not in possible})
        for n,w in t.items():
            if not known(w):
                continue
            p=out.setdefault(n,dict(cross={},jia={},different=[]))
            a,c=[time(k[0],w[0],v) for v in [b[0],xy[0]]]
            p['cross'][a+c]=p['cross'].get(a+c,0)+1
            if {a,c}=={'来','往'}:
                p['different'].append(k)
            if k[0]=='甲' and w[0] in '亥卯未':
                p['jia'][k]=dict(up=u,base=b[0],w=w,byBase=a,byUpper=c,
                                 onStem=xy[0]==w[0],onBranch=xy[1]==w[0])
    return dict(books=out,jia=jia)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
