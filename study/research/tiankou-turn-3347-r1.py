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

TYPES={'寅':'金','午':'水','申':'火'}


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k[1] not in TYPES:
            continue
        day=k[1]
        prior=move(day,-1)
        d=1-int(k[2:])
        target=TYPES[day]
        tests={}
        for n,w in t.items():
            if not known(w):
                tests[n]=None
                continue
            tests[n]=dict(fits=PH[w[0]]==target,initial=w[0],any=target in [PH[z] for z in w])
        out[k]=dict(day=day,prior=prior,required=target,up=u,tables=t,tests=tests,
                    priorOverNew=x[1]==prior,newOverPrior=move(prior,d)==day,
                    overNew=x[1],overPrior=move(prior,d),generalIfMao=move('卯',d))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
