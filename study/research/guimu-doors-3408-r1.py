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

FOUR=('丁卯','丁酉','癸卯','癸酉')
STEM=dict(zip('甲乙丙丁戊己庚辛壬癸','未戌戌丑戌丑丑辰辰未'))
DOORS='卯酉'


def audit():
    stats={}
    rows={}
    for k,b,u,x,t in entries():
        for scheme,z in [('stem',TOMB[PH[k[0]]]),('branch',TOMB[PH[k[1]]]),('ten',STEM[k[0]])]:
            y=seat(k,z)
            if y not in DOORS:
                continue
            for i,g in enumerate(gods(k,z)):
                c=stats.setdefault(scheme,Counter())
                c['door']+=1
                if g not in '蛇白':
                    continue
                at=k[1]==y
                f=t['S'][0]==z
                special=k[:2] in FOUR
                cond=dict(snakeTiger=True,same=at,first=f,sameFirst=at and f,
                          four=special,fourSame=special and at,fourFirst=special and f,
                          fourBoth=special and at and f,doorDay=k[1] in DOORS)
                c.update({n:int(v) for n,v in cond.items()})
                tag=k+'昼夜'[i]
                rows.setdefault(tag,{})[scheme]=dict(z=z,y=y,g=g,age=dict(
                    male=next(a for a in range(1,13) if move('寅',a-1)==y),
                    female=next(a for a in range(1,13) if move('申',1-a)==y)),
                    first=[n for n,w in t.items() if known(w) and w[0]==z],triple=t['S'])
    return dict(stats=stats,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
