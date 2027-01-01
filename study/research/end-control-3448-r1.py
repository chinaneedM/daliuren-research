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


def arrow(a,b):
    return '初' if hit(a,b) else '末' if hit(b,a) else '无'


def audit():
    rows={}
    for k,b,u,x,t in entries():
        for w in sorted(set(t.values())):
            if not known(w):
                continue
            for i,gs in enumerate(gods(k,w)):
                if gs[0] in GOOD or gs[2] not in GOOD:
                    continue
                a,c=w[0],w[2]
                rows[k+w+'昼夜'[i]]=dict(table=[n for n in t if t[n]==w],
                    gs=gs,upper=arrow(a,c),own=arrow(HOME[gs[0]],HOME[gs[2]]),
                    ground=arrow(seat(k,a),seat(k,c)),day=[hit(a,k[0]),hit(c,k[0])],
                    up=u)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
