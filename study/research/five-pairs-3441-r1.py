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



from itertools import permutations

YANG='甲丙戊庚壬'
YIN='乙丁己辛癸'
SOURCE=['甲己','乙庚','丙辛','丁壬','戊癸']


def audit():
    choices=[]
    for cols in permutations(YANG):
        edge=[r(a,b) for a,b in zip(cols,YIN)]
        choices.append(dict(male=''.join(cols),strict=edge.count('克'),
                            either=sum(v in ('克','受克') for v in edge)))
    cases={}
    for pair,phase,season,example in zip(SOURCE,'土金水木火',['六月','春','秋','夏','立冬'],
                                        ['果青','花白','枣叶赤','桑紫','草黄']):
        a=next(s for s in pair if s in YANG)
        b=next(s for s in pair if s in YIN)
        home=YANG[YIN.index(b)]
        cases[pair]=dict(upper=a,lower=b,home=home,dominance=r(a,b),returning=season,
            example=example,partner=PH[a],own=PH[b],transformation=phase,equals=PH[a]==phase)
    return dict(cases=cases,by_hits=dict(sorted(Counter(str(q['strict']) for q in choices).items())),
        every_target=[q['male'] for q in choices if q['strict']==5],
        either_way=[q['male'] for q in choices if q['either']==5])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
