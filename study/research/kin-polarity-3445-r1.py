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



MAT=runpy.run_path(str(Path(__file__).with_name('kinship-matrix-3247-r1.py')))['audit']()
DAYS=list(MAT)


def day(g):
    return next(q for q in DAYS if g in q)




DE=dict(zip('甲乙丙丁戊己庚辛壬癸','寅申巳亥巳寅申巳亥巳'))


def pair(a,b):
    i,j=Z.index(a),Z.index(b)
    return '六' if (i+j)%12==1 else '三' if (i-j)%12 in (4,8) else '无'


def audit():
    space={}
    rows={}
    for i,a in enumerate(Z):
        for j,b in enumerate(Z):
            space[a+b]=[not (i-j)%2,pair(a,b)]
    for k,b,u,x,t in entries():
        a=t['S'][0]
        z=seat(k,a)
        p=space[a+z][0]
        assert all(space[h+seat(k,h)][0]==p for h in Z)
        rows[k]=dict(first=a,ground=z,equal=p,virtue=a==DE[k[0]],
                     on_ground=pair(a,z),on_branch=pair(a,k[1]),on_home=pair(*b),
                     on_tops=pair(*x),on_stem=pair(a,b[0]))
    return dict(space=space,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
