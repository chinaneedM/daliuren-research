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



def side(gs,sky='B'):
    return ''.join('N' if g=='贵' else sky if g=='空' else 'F' if g in '蛇朱六勾青' else 'B' for g in gs)


def noble(k,i,p='A'):
    return Z[gods(k,Z,p)[i].index('贵')]


def state(k,u,i,p='A'):
    z=noble(k,i,p)
    y=seat(k,z)
    gs=gods(k,u,p)[i]
    return dict(noble=z,on=y,door=y in '卯酉',generals=gs,six=side(gs),five=side(gs,'N'))


TYPES=['FFFF','BBBB','FBFB','BFBF']


def audit():
    rows={}
    for k,b,u,x,t in entries():
        for i in range(2):
            a=state(k,u,i)
            if a['door']:
                a.update(up=u,triple=t['S'],repeated=len(set(u))<4)
                rows[k+'昼夜'[i]]=a
    counts={}
    for mode in ('six','five'):
        c=Counter()
        for k,v in rows.items():
            p=v[mode]
            c[p if p in TYPES else 'other']+=1
            c['n']+=int('N' in p)
            c['split']+=int('N' not in p and p not in TYPES)
            c['firstPairSplit']+=int(set(p[::2])==set('FB'))
            c['secondPairSplit']+=int(set(p[1::2])==set('FB'))
        counts[mode]=c
    return dict(counts=counts,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
