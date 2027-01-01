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


def interior(pair):
    a,b=pair
    if (Z.index(b)-Z.index(a))%12>6:
        a,b=b,a
    n=(Z.index(b)-Z.index(a))%12
    return ''.join(move(a,i) for i in range(1,n))


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k not in ('乙亥12','己卯12','丁卯12','壬辰12'):
            continue
        w=t['S']
        parts={}
        for group,key in [('upper',x),('lower',b)]:
            s=interior(key)
            a=''.join(z for z in s if z not in w)
            parts[group]=dict(pair=key,inside=s,gap=a,seat=''.join(seat(k,z) for z in a))
        out[k]=dict(base=b,up=u,tables=t,parts=parts,
                    locations={y:top(k,y) for y in '卯辰午未'},gains={y:r(k[0],y) for y in '辰午未'})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
