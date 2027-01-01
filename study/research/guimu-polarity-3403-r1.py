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

G='甲乙丙丁戊己庚辛壬癸'
TEXT=dict(zip(G,['申','酉','子','亥','寅','卯','午','巳','辰戌','丑未']))


def same(a,b):
    return (G+Z).index(a)%2==Z.index(b)%2


def audit():
    assert all(set(z for z in Z if hit(z,a) and same(a,z))==set(TEXT[a]) for a in G)
    totals={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            f=w[0]
            res={}
            for i,role in enumerate(('stem','branch')):
                a=k[i]
                z=TOMB[PH[a]]
                ghost=hit(f,a)
                strict=ghost and same(a,f)
                tomb=f==z
                direct=x[i]==f
                for s,v in [('ghost',ghost),('like',strict),('tomb',tomb),('both',ghost and tomb),
                            ('sameBoth',strict and tomb),('direct',ghost and tomb and direct),
                            ('sameDirect',strict and tomb and direct)]:
                    c[role+s]+=int(v)
                res[role]=dict(tomb=tomb,ghost=ghost,like=strict,direct=direct)
            if n=='S' and any(v['tomb'] and v['ghost'] for v in res.values()):
                rows[k]=dict(up=u,triple=w,**res)
    return dict(ghost=TEXT,totals=totals,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
