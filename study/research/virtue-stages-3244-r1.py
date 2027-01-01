"""Do not force the Yi-day example into elemental birth or literal twelve-stage death."""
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

ST='甲乙丙丁戊己庚辛壬癸'


def rank(stage):
    return {'生':'新','墓':'故'}.get(stage,'待')


def audit():
    stages={}
    view={}
    for g in ST:
        i=ST.index(g)
        d=g if i%2==0 else ST[(i+5)%10]
        a={}
        for x in Z:
            own,de=S['stage'](g,x),S['stage'](d,x)
            a[x]=dict(own=own,de=de,ownRead=rank(own),deRead=rank(de),
                      feedsDe=r(x,d)=='生',yin=Z.index(x)%2==1)
        stages[g]=dict(virtue=d,positions=a)
    for k,b,u,xy,t in entries():
        if k[0]!='乙' or xy[0] not in '辰未丑巳':
            continue
        view[k]=dict(up=u,above=xy[0],tables=t,
                     agrees=''.join(n for n,w in t.items() if w.startswith(xy[0])),
                     readable=''.join(n for n,w in t.items() if known(w)))
    return dict(stages=stages,examples=view)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
