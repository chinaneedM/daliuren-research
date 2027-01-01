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


def down(a,b,x,y):
    return r(a,y)==r(b,x)=='克'


def up(a,b,x,y):
    return r(y,a)==r(x,b)=='克'


def kind(a,b):
    return {'受克':'克','受生':'生'}.get(r(a,b),r(a,b))


def audit():
    from collections import Counter
    counts=Counter()
    sample={}
    stamps={}
    for m in Z:
        for f in Z:
            for n in range(1,13):
                k='甲子'+str(n)
                x,y=top(k,m),top(k,f)
                literal=m+f
                cross=[m+y,x+f]
                first=kind(m,f)
                second=kind(m,y)+kind(x,f)
                counts[first+second]+=1
                if m+f+x+y in ('午子亥巳','酉亥寅辰','午子寅申'):
                    sample[m+f+x+y]=dict(literal=literal,cross=cross,relation=first+second,shift=(1-n)%12,
                                         onM=r(x,m),onF=r(f,y),hourWu=top(k,'午'))
    from itertools import product
    for choices in product('MF','mf','MF','mf'):
        pattern=''.join(choices)
        stamps[pattern]=[]
        for m,f,target in [('午','子','午子午子'),('酉','亥','酉辰寅亥')]:
            slots={'M':m,'F':move(m,5),'m':f,'f':move(f,5)}
            if ''.join(slots[s] for s in pattern)==target:
                stamps[pattern].append(m+f)
    return dict(counts=dict(sorted(counts.items())),sample=sample,stamps=stamps)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
