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

def audit():
    totals={}
    examples={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            f=w[0]
            y=seat(k,f)
            role='兄财鬼子父'[[PH[f]==PH[k[0]],hit(k[0],f),hit(f,k[0]),
                          r(k[0],f)=='生',r(f,k[0])=='生'].index(True)]
            for i,gs in enumerate(gods(k,w)):
                d=code(k,w,gs)
                clamps=d['outer'][0]==d['lower'][0]=='1'
                if not clamps:
                    continue
                c[role]+=1
                c['all']+=1
                if f+y=='午亥':
                    c[gs[0]]+=1
                if n=='S':
                    examples[k+'昼夜'[i]]=dict(role=role,triple=w,on=y,gods=gs,code=d)
    return dict(totals=totals,rows=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
