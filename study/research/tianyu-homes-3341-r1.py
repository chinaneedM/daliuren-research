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

PHASES='木火土金水'


def audit():
    rows={}
    for k,b,u,x,t in entries():
        ph=PH[k[0]]
        start=BIRTH[ph]
        z=seat(k,'辰')
        i=(Z.index(z)-Z.index(start))%12
        if i%4:
            continue
        view={}
        for n,w in t.items():
            if not known(w):
                view[n]=None
                continue
            y=seat(k,w[0])
            view[n]=dict(first=w[0],lower=y,tomb=w[0]==TOMB[ph],enemy=r(y,w[0])=='克',
                         tombAny=TOMB[ph] in w,season=''.join(s for s,g in zip('春夏秋冬','甲丙庚壬')
                                                        if r(g,w[0]) in ['克','受克']))
        rows[k]=dict(group='孟仲季'[i//4],gang=z,element=PH[z],relation=r(z,k[0]),up=u,tables=t,view=view)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
