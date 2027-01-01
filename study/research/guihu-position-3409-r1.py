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

G='甲乙丙丁戊己庚辛壬癸'


def audit():
    totals={}
    rows={}
    allpos=Counter()
    for k,b,u,x,t in entries():
        g=k[0]
        z=TOMB[PH[g]]
        allpos['day']+=int(hit(top(k,z),g))
        selfGraves=[f for f in Z if hit(f,g) and seat(k,f)==TOMB[PH[f]]]
        allpos['self']+=int(bool(selfGraves))
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            f=w[0]
            if not hit(f,g):
                continue
            y=seat(k,f)
            same=G.index(g)%2==Z.index(f)%2
            at=y==z
            own=f in selfGraves
            flags=dict(anyTomb=y in '辰戌丑未',day=at,self=own,dayAndSelf=at and own,
                       sameDay=at and same,sameSelf=own and same,
                       both=at and f==z,ghostTomb=f==z)
            c.update({a:int(v) for a,v in flags.items()})
            if n=='S' and (flags['anyTomb'] or f==z):
                rows[k]=dict(z=z,own=TOMB[PH[f]],seat=y,up=u,triple=w,flags=flags)
    return dict(rows=rows,totals=totals,allpos=allpos)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
