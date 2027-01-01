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

def audit():
    rows={}
    totals={}
    months=[]
    for i in range(12):
        f=move('未',-3*i)
        months.append(dict(month=i+1,f=f,year=move(f,-2)))
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            f=w[0]
            for v in months:
                if f!=v['f']:
                    continue
                h=seat(k,move('亥',1-v['month']))
                g=gods(k,f)[int(h not in '卯辰巳午未申')]
                direct=f in x
                c['first']+=1
                c['direct']+=int(direct)
                c['tiger']+=int(g=='白')
                c['both']+=int(g=='白' and direct)
                c['bothStem']+=int(g=='白' and x[0]==f)
                c['bothBranch']+=int(g=='白' and x[1]==f)
                if g=='白' and n=='S':
                    rows.setdefault(k,[]).append(dict(upper=u,triple=w,on=seat(k,f),
                                                    hour=h,month=v['month'],year=v['year'],direct=direct))
    return dict(months=months,totals=totals,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
