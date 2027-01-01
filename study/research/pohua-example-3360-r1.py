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

MONTHS=[
    ['巳午',193,194],['午未',208,209],['未申',223,224],['申酉',237,238],
    ['酉戌',252,253],['戌亥',266,268],['亥子',281,269],['子丑',282,283],
    ['丑寅',297,298],['寅卯',311,313],['卯辰',326,327],['辰巳',341,342]
]
CASES={'甲戌5':[2,'寅','午'],'壬戌2':[6,'未','戌'],'癸巳4':[1,'寅','戌']}
PROFILES=E['T']['D']['A']['L']['PROFILES']


def tiger(k,p,i):
    return Z[gods(k,Z,p)[i].index('白')]


def take(k,p,i):
    return PROFILES[p].split()['甲乙丙丁戊己庚辛壬癸'.index(k[0])][i]


def jia(k,h):
    return move(h,1-int(k[2:]))


def audit():
    for n,(w,_,_) in enumerate(MONTHS):
        assert w==move('巳',n)+move('午',n)
    rows={}
    for k,b,u,x,t in entries():
        if k not in CASES:
            continue
        month,h,z=CASES[k]
        y=seat(k,z)
        a,c=MONTHS[month-1][0]
        pairs=[k[0]+u[0],u[0]+u[1],k[1]+u[2],u[2]+u[3]]
        rows[k]=dict(month=month,hour=h,base=b,tables=t,lessons=pairs,up=u,upper=z,lower=y,
                     branchPlaces=[i+1 for i,w in enumerate(u) if w==z],
                     triplePlaces=[i+1 for i,w in enumerate(t['S']) if w==z],
                     upperDeath=z==a,lowerDeath=y==a,upperQi=z==c,lowerQi=y==c,
                     overStem=y==b[0],overBranch=y==b[1],first=t['S'][0]==z,
                     relation=r(z,y),literal=r(z,k[0]) if y==b[0] else r(z,y),
                     death=a,qi=c,tomb=TOMB[PH[k[0]]],net=move(b[0],1),
                     generals={p:gods(k,t['S'],p) for p in PROFILES})
    return dict(months=MONTHS,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
