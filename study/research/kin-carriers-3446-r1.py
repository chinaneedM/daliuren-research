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




STEMS='甲乙丙丁戊己庚辛壬癸'
LU=dict(zip(STEMS,'寅卯巳午巳午申酉亥子'))


def audit():
    pos={g:[a for a in Z if sum(g in MAT[q][a]['roles'] for q in DAYS)>=3]
         for g in STEMS}
    rows={}
    paths=['']
    for med,g,actual in zip('申巳亥寅巳','庚丙壬甲戊','卯戌未未?'):
        h=STEMS[(STEMS.index(g)+5)%10]
        family=MAT[day(g)]
        inst={a:family[a]['roles'].get(h) for a in pos[h]}
        rows[g]=dict(mediator=med,target=actual,partner=h,source=pos[g],
                     hidden=inst,wife=[a for a in inst if inst[a]=='妻'],
                     lodge=L['Q']['HOMES'][h],lu=LU[h],
                     six=Z[(1-Z.index(med))%12],
                     both=[a for a in pos[h] if Z.index(a)%2 and PH[a]==PH[h]])
        if actual!='?':
            paths=[p+a for p in paths for a in pos[h]]
    assert len(paths)==len(set(paths))
    collisions={}
    for a in Z:
        choices={g:rows[g]['hidden'] for g in rows if a in pos[g]}
        if choices:
            collisions[a]=choices
    return dict(pos=pos,rows=rows,paths=paths,collisions=collisions)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
