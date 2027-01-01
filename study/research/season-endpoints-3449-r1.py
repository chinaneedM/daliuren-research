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


def pattern(w,gs,s):
    a,b=qi(s,w[0]),qi(s,w[2])
    if a in '旺相' and b in '囚死' and gs[0] in GOOD and gs[2] not in GOOD:
        return '顺逆'
    if a in '休囚' and b in '旺相' and gs[0] not in GOOD and gs[2] in GOOD:
        return '逆顺'
    return ''


def audit():
    rows={}
    tally=Counter()
    for k,b,u,x,t in entries():
        w=t['S']
        for i,gs in enumerate(gods(k,w)):
            for s in SEASONS:
                a=pattern(w,gs,s)
                c=pattern(''.join(HOME[g] for g in gs),gs,s)
                tally[(a or '空')+(c or '空')]+=1
                if a or c:
                    rows[k+w+'昼夜'[i]+PH[s]]=dict(gs=gs,upper=a,own=c,
                        state=qi(s,w[0])+qi(s,w[2]),control=r(w[0],w[2]))
    return dict(rows=rows,tally=dict(tally))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
