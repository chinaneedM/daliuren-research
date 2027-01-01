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

TRI={'润下':'申子辰','炎上':'寅午戌','曲直':'亥卯未','从革':'巳酉丑'}
SIDE=dict(zip(TRI,['亥子丑','巳午未','寅卯辰','申酉戌']))


def type_of(w,groups=TRI):
    return next((n for n,z in groups.items() if set(w)==set(z)),'')


def order(w,g):
    return ('+' if w in g*2 else '-')+str(g.index(w[0]))



def meng(w):
    return known(w) and set(w)<=set('寅巳申亥')



pair=runpy.run_path(str(Path(__file__).with_name('trine-conflicts-3299-r1.py')))['pair']


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k[0]!='丙' and k[1]!='寅':
            continue
        for w in sorted(set(t.values())):
            if not meng(w):
                continue
            for test,key in [('丙','亥申'),('寅','巳申')]:
                if test not in k:
                    continue
                rows[test+k+w]=dict(tables=[n for n in t if t[n]==w],up=u,day=k[:2],w=w,
                    first=w[0] in key,both=set(key)<=set(w),both_up=set(key)<=set(u+w),
                    on=w[0]+seat(k,w[0]),link=pair(*key),
                    at=[z+seat(k,z) for z in w],relations=[r(z,k[0]) for z in w],
                    g=gods(k,w),gu=gods(k,u))
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
