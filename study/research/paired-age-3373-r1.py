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


def audit():
    k,b,u,x,t=next(e for e in entries() if e[0]=='丁卯6')
    good={}
    for mode in ('fixed','xun'):
        rows={}
        for y in range(60):
            m=annual(y,33,'男',mode=='xun')
            f=annual(y,31,'女',mode=='xun')
            if f[1]+m[1]==x:
                rows[cycle(y)]=[m[0],f[0]]
        good[mode]=rows
    return dict(base=b,up=u,tables=t,models={p:gods(k,x,p) for p in 'ABC'},good=good,
                hours={z:top(k,z) for z in '卯辰巳午未申'})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
