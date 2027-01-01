"""Record presence by candidate type, positions and actual spirit. No forced choice in partial ties."""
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



def candidates(k,u,w):
    allg=gods(k,Z)
    field=u+w
    for clock,arr in zip('昼夜',allg):
        target=Z[arr.index('后')]
        wealth=''.join(x for x in Z if r(k[0],x)=='克')
        marks=[]
        for s in [target,wealth,'子']:
            marks.append(''.join(str(i+1) for i,x in enumerate(field) if x in s))
        code=''.join('1' if x else '0' for x in marks)
        seen=''.join(x for x in Z if x in field and x in target+wealth+'子')
        yield dict(phase=clock,target=target,wealth=wealth,marks=marks,code=code,seen=seen)


def audit():
    out={}
    control={}
    for k,b,u,xy,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            a=out.setdefault(n,dict(hist={},twoBranches={},singleSpirit={},changed=[]))
            d,y=candidates(k,u,w)
            for v in [d,y]:
                code=v['code']
                a['hist'][code]=a['hist'].get(code,0)+1
                if code.count('1')==2:
                    dest=a['singleSpirit'] if len(v['seen'])==1 else a['twoBranches']
                    dest[code]=dest.get(code,0)+1
            if d['code']!=y['code']:
                a['changed'].append(k)
            if n=='S' and (k in ('癸卯10','甲子4','甲子6') or
                    any(v['code'].count('1')>=2 and len(v['seen'])==1 for v in [d,y])):
                control[k]=dict(up=u,w=w,phases=[d,y])
    return dict(books=out,controls=control)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
