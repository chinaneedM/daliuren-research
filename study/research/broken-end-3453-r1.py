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


def hit(a,b):
    return r(a,b)=='克'


def code(k,w,gs):
    ground=''.join(seat(k,z) for z in w)
    upper=''.join(HOME[g] for g in gs)
    return {key:''.join(str(int(hit(a,b))) for a,b in zip(s,t))
            for key,s,t in [('lower',ground,w),('outer',upper,w),('inner',w,upper)]}


GOOD=set('贵六青常阴后')
SEASONS='寅巳辰申亥'


def qi(a,z):
    return {'生':'相','克':'死','受生':'休','受克':'囚','同':'旺'}[r(a,z)]

P=runpy.run_path(str(Path(__file__).with_name('trine-pairs-3300-r1.py')))['P']


def audit():
    pair={a+P[a]:r(a,P[a]) for a in Z}
    rows={}
    for k,b,u,x,t in entries():
        for w in sorted(set(t.values())):
            if not known(w):
                continue
            a,m,c=w
            targets=dict(first=a,middle=m,day=k[1],base=b[0],seat=seat(k,c))
            end=[p for p,z in targets.items() if P[c]==z]
            if not end:
                continue
            rows[k+w]=dict(table=[n for n in t if t[n]==w],end=end,ground=seat(k,c),
                control=[p for p,z in dict(first=a,middle=m,stem=k[0],branch=k[1],
                       seat=seat(k,c)).items() if hit(z,c)],
                good=[g[0] in GOOD for g in gods(k,w)],gs=gods(k,w))
    return dict(pair=pair,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
