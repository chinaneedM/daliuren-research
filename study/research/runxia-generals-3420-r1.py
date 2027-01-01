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



pair=runpy.run_path(str(Path(__file__).with_name('trine-conflicts-3299-r1.py')))['pair']


def audit():
    rows={}
    for k,b,u,x,t in entries():
        for w in set(t.values()):
            a=type_of(w)
            if not a:
                continue
            links={p+q:pair(c,z) for p,c in zip('干支',x) for q,z in zip('初中末',w)}
            joins=''.join(q for q in '初中末' if any('合' in links[p+q] for p in '干支'))
            gs={}
            for h,g in zip('昼夜',gods(k,w)):
                six='初中末'[g.index('六')] if '六' in g else ''
                gs[h]=dict(g=g,six=six,same=bool(six and six in joins),mid=g[1]=='六',
                           up=gods(k,u)['昼夜'.index(h)])
            rows[k+w]=dict(tables=[n for n in t if t[n]==w],tri=a,order=order(w,TRI[a]),
                            top=x,links=links,joins=joins,generals=gs)
    return dict(sorted(rows.items()))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
