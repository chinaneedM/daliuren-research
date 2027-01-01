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


NOTES={'辛未5':[1788,'先直后曲'],'己卯5':[3517,'先直后曲'],'丁巳5':[11594,'先直后曲'],
       '丁未9':[9820,'先曲后直'],'辛未9':[1856,'始难终易'],'壬申9':[2076,'始难终易'],
       '己卯9':[3598,'始难终易']}


def audit():
    q={'未亥':'直','亥未':'曲','卯亥':'先曲后直','卯未':'先直后曲'}
    rows={}
    for s in permutations('亥卯未'):
        w=''.join(s)
        d=(Z.index(w[1])-Z.index(w[0]))%12
        keys=[''.join([z,move(z,-d)]) for z in w]
        rows[w]=dict(d=d,seats=keys,stages=[q.get(key,'') for key in keys],
                     up_edges=[q.get(key,'') for key in keys[1:]],
                     tables={n:[] for n in 'KTDFSY'})
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if w in rows:
                assert [a+seat(k,a) for a in w]==rows[w]['seats']
                rows[w]['tables'][n].append(k)
    cases={}
    for k,(line,text) in NOTES.items():
        q={}
        for w,v in rows.items():
            ns=[n for n,keys in v['tables'].items() if k in keys]
            if ns:
                j=w.index('卯')
                q[w]=dict(tables=ns,position=j+1,seat=v['seats'][j],read=v['stages'][j])
        cases[k]=dict(line=line,note=text,variants=q)
    return dict(words=rows,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
