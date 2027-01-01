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



DOORS='卯酉'


def check(k,w):
    z=k[1]
    f=w[0]
    g=seat(k,f)
    return dict(day=z in DOORS,first=f in DOORS,below=g in DOORS,word=w,seat=g,
                anyDoor=any(a in DOORS for a in w),sameFirst=f==z,sameBelow=g==z)


def code(v):
    return ''.join(str(int(v[i])) for i in ['day','first','below'])

from collections import Counter


def audit():
    totals={}
    selected={}
    for k,b,u,x,t in entries():
        for a,w in t.items():
            d=totals.setdefault(a,Counter())
            if not known(w):
                d['missing']+=1
                continue
            v=check(k,w)
            d[code(v)]+=1
            if v['first'] and v['below']:
                assert k[2:] in ('1','7')
            if v['day']:
                d['literal']+=int(v['sameFirst'])
                d['onDay']+=int(v['sameBelow'])
                d['inAndOn']+=int(v['below'] and v['anyDoor'])
                d['anyYear']+=12 if v['below'] else 2
            if a=='S' and (v['day'] or v['below']):
                selected[k]=v
    return dict(totals=totals,selected=selected)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
