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


def missing(w):
    if any(z not in Z for z in w):
        return None
    parity={Z.index(z)%2 for z in w}
    if len(parity)!=1:
        return None
    return ''.join(z for z in Z[parity.pop()::2] if z not in w)


def top(k,z):
    return move(z,1-int(k[2:]))

cycle=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))['cycle']


def annual(y,a,side,xun):
    b=(y+1-a)%60
    start=cycle((b//10)*10 if xun else 0)[1]
    return [cycle(b),move(start,a+1 if side=='男' else -3-a)]


def joint(y,xun):
    result=[]
    for sex,branch in [('男','子'),('女','亥')]:
        rows=[]
        for a in range(1,61):
            b,z=annual(y,a,sex,xun)
            if b[1]==branch:
                rows.append([b,a,z])
        result.append(rows)
    return result


def pair(a,b):
    return (Z.index(a)+Z.index(b))%12==1


def audit():
    k,b,u,x,t=next(e for e in entries() if e[0]=='己亥11')
    def cross(a,c):
        hit=pair(a,top(k,c)) and pair(c,top(k,a))
        assert hit==((Z.index(a)+Z.index(c))%12==11)
        return hit
    combos={}
    for mode in ['fixed','xun']:
        good={}
        anyCross={}
        overlap={}
        man=set()
        woman=set()
        for y in range(60):
            m,f=joint(y,mode=='xun')
            if any(a[2]=='午' for a in m):
                man.add(cycle(y))
            if any(bf[2]=='巳' for bf in f):
                woman.add(cycle(y))
            for a in m:
                for bf in f:
                    if cross(a[2],bf[2]):
                        anyCross.setdefault(a[2]+bf[2],[]).append([cycle(y),a[:2],bf[:2]])
                        if a[2]+bf[2]=='午巳':
                            good.setdefault(cycle(y),[]).append([a,bf])
                        if a[2]=='午' or bf[2]=='巳':
                            overlap[cycle(y)]=[a,bf]
        assert set(good)==man&woman==set(overlap)
        combos[mode]=dict(good=good,male=sorted(man),female=sorted(woman),
                          otherCounts={a:len(v) for a,v in anyCross.items()},
                          examples={a:v[0] for a,v in anyCross.items()})
    return dict(base=b,up=u,models={p:gods(k,x,p) for p in 'ABC'},
                cross={a+c:cross(a,c) for a,c in ['子亥','午巳']},tops={i:top(k,i) for i in '子亥午巳'},combos=combos)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
