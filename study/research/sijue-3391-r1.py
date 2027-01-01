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
    results={}
    for soil,birth in [('水','申'),('火','寅')]:
        start=dict(BIRTH,土=birth)
        dead={p:move(z,7) for p,z in start.items()}
        end={p:move(z,9) for p,z in start.items()}
        counts={p:Counter() for p in 'K T D F S Y'.split()}
        rows={}
        for k,b,u,x,t in entries():
            first=dead[PH[k[0]]]
            y=end[PH[first]]
            if seat(k,first)!=y:
                continue
            rows[k]=dict(pair=first+y,lessons=u,positions=[j+1 for j,z in enumerate(u) if z==first],
                         tables=t)
            for p,w in t.items():
                counts[p]['atLesson']+=int(first in u)
                if not known(w):
                    counts[p]['missing']+=1
                else:
                    counts[p]['first']+=int(w[0]==first)
                    counts[p]['any']+=int(first in w)
                    counts[p]['firstWithoutLesson']+=int(first==w[0] and first not in u)
        results[soil]=dict(dead=dead,end=end,rows=rows,counts=counts)
    return results


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
