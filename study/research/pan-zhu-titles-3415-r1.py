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

LABELS={"丁卯9":[966,"回环"],"庚午3":[1575,"回环"],"癸酉5":[2241,"回还"],"癸酉9":[2323,"盘珠"],"丁亥9":[5501,"回环"],"戊子6":[5669,"循环"],"癸卯3":[8751,"循环"],"丁未9":[9812,"回环"]}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in LABELS:
            continue
        variants={}
        for n,w in t.items():
            if not known(w):
                continue
            if w not in variants:
                variants[w]=dict(tables=[],scope=locations(k,b,u,w),generals=gods(k,w),
                                 void=E['flags'](k,w),missing=''.join(z for z in w if z not in u))
            variants[w]['tables'].append(n)
        rows[k]=dict(line=LABELS[k],b=b,u=u,words=variants)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
