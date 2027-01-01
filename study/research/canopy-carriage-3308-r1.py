"""Separate six stems, month horse, carrier branch, seasonal carriage and void seats."""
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

POINTERS=runpy.run_path(str(Path(__file__).with_name('middle-pointers-3304-r1.py')))['OBS']
D=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))


def audit():
    months={}
    for m in range(1,13):
        months[str(m)]=dict(horse=D['horse'](m),seasonal='丑辰未戌'[(m-1)//3],
                             build=Z[(m+1)%12],current=Z[-m%12],prior=Z[(1-m)%12])
    exact={}
    other={}
    for k,b,u,x,t in entries():
        w=t['S']
        line,tags=POINTERS.get(k,(0,''))
        if w!='午卯子' and not ('高盖' in tags or '轩盖' in tags):
            continue
        start=move(k[1],-L['ST'].index(k[0]))
        qi='丑亥亥子子丑'[Z.index(start)//2]
        mask=E['flags'](k,w)
        positions=lambda a: ''.join(p for p,c in zip('初中末',w) if c==a)
        god={time:dict(word=v,carriers=''.join(c for c,g in zip(w,v) if g in '青常'))
             for time,v in zip('昼夜',gods(k,w))}
        rec=dict(up=u,w=w,line=line,tags=tags,start=start,yi=positions(start),
                 wonder=qi,qi=positions(qi),
                 dayWonder=positions('午巳辰卯寅丑未申酉戌'[L['ST'].index(k[0])]),mask=mask['mask'],void=mask['void'],
                 generals=god,classes=''.join(n for n,v in t.items() if v==w))
        (exact if w=='午卯子' else other)[k]=rec
    return dict(months=months,exact=exact,other=other)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
