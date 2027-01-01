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
    counts=Counter()
    for k,b,u,x,t in entries():
        tomb=''.join(TOMB[PH[z]] for z in k[:2])
        lower=''.join(seat(k,z) for z in b)
        if lower==tomb:
            counts['sit']+=1
        if x!=tomb:
            continue
        counts['cover']+=1
        a=E['flags'](k,x)
        rev=k[:2]+str((1-int(k[2:]))%12+1)
        assert ''.join(seat(rev,z) for z in b)==tomb
        same=bool(len(set(x))==1)
        counts['same']+=int(same)
        counts['twoUpper']+=int(all(int(i)&1 for i in a['mask']))
        counts['twoEither']+=int('0' not in a['mask'])
        hits={}
        for p in 'ABC':
            ok=[]
            for i,gs in enumerate(gods(k,x,p)):
                if all(z in a['void'] or g=='空' for z,g in zip(x,gs)):
                    ok.append('昼夜'[i])
                    counts[p]+=1
            hits[p]=ok
        rows[k]=dict(base=b,tomb=tomb,reverse=rev,reverseUp=''.join(top(rev,y) for y in b),
                     currentSeat=lower,flag=a,gods=gods(k,x),hits=hits)
    return dict(rows=rows,counts=counts)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
