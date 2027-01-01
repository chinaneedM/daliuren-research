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

from itertools import combinations
SEASONS=set('辰戌丑未')


def audit():
    totals={}
    rows={}
    for k,b,u,x,t in entries():
        g=k[0]
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            if not set(w)<=SEASONS:
                continue
            c['allEarth']+=1
            c['broadTomb']+=int(TOMB[PH[g]]==w[0])
            if len(set(w))<3:
                continue
            c['distinct']+=1
            f=w[0]
            if TOMB[PH[g]]!=f:
                continue
            c['tomb']+=1
            c['alsoGhost']+=int(hit(f,g))
            gs=gods(k,f)
            ding=move(k[1],3-'甲乙丙丁戊己庚辛壬癸'.index(g))
            c['noDing']+=int(ding not in w)
            c['earthDay']+=int(g in '戊己')
            months=[]
            for i in range(12):
                horse=move('午',2*i)
                if horse in w or ding in w:
                    continue
                hour=seat(k,move('亥',-i))
                j=gs[int(hour not in '卯辰巳午未申')]
                months.append([i+1,hour,j])
                c['narrow']+=1
                c['narrowTwo']+=int(j in '蛇白')
            if n=='S':
                rows[k]=dict(up=u,triple=w,gs=gs,seat=seat(k,f),ding=ding,months=months)
            for j in gs:
                c[j]+=1
                c['two']+=int(j in '蛇白')
                c['local']+=int(j in '蛇白勾阴')
                c['six']+=int(j in '蛇朱勾空白玄')
    distribution={}
    for n,v in totals.items():
        distribution[n]=dict(sorted(Counter(sum(v[g] for g in grp) for grp in combinations(HOME,4)).items()))
        distribution[n]={str(k):q for k,q in distribution[n].items()}
    return dict(totals=totals,rows=rows,distribution=distribution)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
