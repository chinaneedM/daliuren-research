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


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)



def top(k,z):
    return move(z,1-int(k[2:]))



from collections import Counter


def hit(a,b):
    return r(a,b)=='克'


def code(k,w,gs):
    ground=''.join(seat(k,z) for z in w)
    upper=''.join(HOME[g] for g in gs)
    return {key:''.join(str(int(hit(a,b))) for a,b in zip(s,t))
            for key,s,t in [('lower',ground,w),('outer',upper,w),('inner',w,upper)]}

EXAMPLES={'己巳':'巳申寅','丙子':'子未寅','辛酉':'未子巳'}


def audit():
    totals={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            c=totals.setdefault(n,Counter())
            if not known(w):
                continue
            a,m,e=w
            f=hit(a,m) and hit(m,e) and hit(e,k[0])
            rev=hit(e,m) and hit(m,a) and hit(a,k[0])
            assist=r(e,a)=='生' and hit(a,k[0])
            assert not (f and rev)
            c['forward']+=int(f)
            c['reverse']+=int(rev)
            c['assist']+=int(assist)
            c['both']+=int(assist and (f or rev))
            if n=='S' and (f or rev or assist):
                rows[k]=dict(triple=w,forward=f,reverse=rev,assist=assist)
    examples={}
    for k,b,u,x,t in entries():
        if k[:2] not in EXAMPLES:
            continue
        w=EXAMPLES[k[:2]]
        if w not in t.values():
            continue
        examples[k]=dict(up=u,base=b,tables=t,match=[n for n,v in t.items() if v==w],
                         gods={p:gods(k,w,p) for p in 'ABC'},
                         ground=''.join(seat(k,j) for j in w))
    return dict(rows=rows,totals=totals,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
