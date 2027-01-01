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

TITLE=runpy.run_path(str(Path(__file__).with_name('zhizhi-net-index-3355-r1.py')))['HITS']


def pair(a,b):
    return (Z.index(a)+Z.index(b))%12==1


def audit():
    rows={}
    for k,b,u,x,t in entries():
        left,right=b[0]+u[:2],b[1]+u[2:]
        sums=sum(map(Z.index,b))
        def triple(w):
            return len(set(w))==3 and len({Z.index(c)%4 for c in w})==1
        both=triple(left) and triple(right)
        sets=both and all(any(pair(a,c) for c in right) for a in left)
        exact=sets and pair(*b) and pair(x[0],u[3]) and pair(x[1],u[1])
        assert sets==(k[2:] in ('5','9') and sums%4==1)
        assert exact==(k[2:] in ('5','9') and sums%12==1)
        if sets:
            w=t['S']
            rows[k]=dict(left=left,right=right,exact=exact,word=w,net='罗网' in TITLE.get(k,''),
                         attack=r(w[0],k[0])=='克',support=r(x[1],w[0])=='生',
                         final=r(w[2],w[0])=='生',branchAttack=r(x[1],k[0])=='克',
                         ox=x[1]=='丑',matches=sorted(a+c for a in left for c in right if pair(a,c)))
    return dict(rows=rows,exact=[k for k,v in rows.items() if v['exact']],
                joint=[k for k,v in rows.items() if all(v[s] for s in ['attack','support','final'])],
                nets=[k for k,v in rows.items() if v['net']])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
