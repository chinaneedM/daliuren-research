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


def complete(n):
    return (144,23,2,0)[n]


def audit():
    out={}
    for n in range(4):
        assert complete(n)==sum(set(Z[:n])<=set(a+b) for a in Z for b in Z)
    for k,b,u,x,t in entries():
        if k not in ('甲子9','辛未3','丙午11') and t['S'][0]!='辰':
            continue
        w=t['S']
        sides={'vol3':x[0]+w,'vol6':u,'plusBranch':x+w}
        cases={}
        for name,s in sides.items():
            total=Counter()
            for sun in Z:
                for moon in Z:
                    target=set('辰'+sun+moon)
                    for a in (0,1):
                        if a and len(target)!=3:
                            continue
                        z='different' if a else 'all'
                        total[z+'Inputs']+=1
                        missing=target-set(s)
                        total[z+'Fixed']+=int(not missing)
                        total[z+'Possible']+=int(len(missing)<=2)
                        total[z+'Pairs']+=complete(len(missing))
            cases[name]=dict(fixed=s,totals=total,siHours=seat(k,'巳'),
                siNeeds=''.join(z for z in '辰巳' if z not in s),
                siYearsOnly=complete(len(set('辰巳')-set(s))))
        out[k]=cases
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
