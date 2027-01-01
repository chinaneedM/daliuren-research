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



def locations(k,b,u,w):
    return dict(upper=set(w)<=set(u),literal=set(w)<=set(u+k[1]),
                homed=set(w)<=set(u+b),equal=set(w)==set(u),
                distinct=len(set(w))==3,closed=all(top(k,a)==c for a,c in zip(w,w[1:]+w[0])))

def audit():
    totals={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            p=locations(k,b,u,w)
            if n=='S' and (p['homed'] or p['closed']):
                rows[k]=dict(word=w,u=u,b=b,**p)
            for label in ['upper','literal','homed','equal','closed']:
                if p[label]:
                    c[label]+=1
                    c[label+'3']+=int(p['distinct'])
            c['upperOpen']+=int(p['upper'] and not p['closed'])
            c['closedMissing']+=int(p['closed'] and not p['upper'])
            c['needDay']+=int(p['literal'] and not p['upper'])
            c['needHome']+=int(p['homed'] and not p['literal'])
    return dict(totals=totals,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
