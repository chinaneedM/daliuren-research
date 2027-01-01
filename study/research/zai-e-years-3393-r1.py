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

from collections import Counter


def audit():
    years={y:dict(病符=move(y,-1),丧门=move(y,2),吊客=move(y,-2),岁虎=move(y,-4),岁墓=move(y,-5)) for y in Z}
    assert all(len(set(v.values()))==5 for v in years.values())
    doubles=[]
    totals=Counter()
    yihai={}
    for k,b,u,x,t in entries():
        f=t['S'][0]
        h=seat(k,f)
        for y,seq in years.items():
            loss={seq['丧门'],seq['吊客']}
            if loss==set(x):
                doubles.append([k,y,x,f,f in loss])
            if seq['病符']==x[1] and r(x[1],k[1])=='克':
                totals['old']+=1
                totals['oldFirst']+=int(x[1]==f)
            if seq['岁虎']!=f:
                continue
            totals['yearFirst']+=1
            for i,z in enumerate(gods(k,f)):
                if z!='白':
                    continue
                totals['general']+=1
                totals['onDay']+=int(h in b)
                if k.startswith('乙亥') and y=='亥':
                    yihai[k+('昼夜'[i])]=dict(up=u,triple=t['S'],on=h)
    return dict(years=years,doubles=doubles,totals=totals,yihai=yihai)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
