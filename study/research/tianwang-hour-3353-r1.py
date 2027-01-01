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


def plate(name,j,h):
    return name+str(1+(Z.index(h)-Z.index(j))%12)


def guest(j):
    return move(j,5 if Z.index(j)%2 else -3)

INPUT={'庚辰':'午','甲寅':'酉','庚子':'午','乙酉':'酉'}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        name=k[:2]
        if name not in INPUT:
            continue
        h=INPUT[name]
        j=move(h,1-int(k[2:]))
        tests={}
        for n,w in t.items():
            if not known(w):
                tests[n]=None
                continue
            tests[n]=dict(both=r(h,k[0])==r(w[0],k[0])=='克',same=h==w[0],
                          final=r(w[2],w[0])=='克',middle=r(w[1],w[0])=='克')
        rows[k]=dict(j=j,h=h,up=u,tables=t,tests=tests)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
