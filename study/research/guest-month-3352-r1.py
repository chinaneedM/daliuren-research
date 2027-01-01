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


def plate(name,j,h):
    return name+str(1+(Z.index(h)-Z.index(j))%12)


def guest(j):
    return move(j,5 if Z.index(j)%2 else -3)

Q=runpy.run_path(str(Path(__file__).with_name('tianyu-seasons-3338-r1.py')))
MARKS={'六月':{'劫':'申','灾':'酉'},'十一月':{'劫':'巳','灾':'午'}}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in ('乙酉9','乙酉4'):
            continue
        w=t['S']
        readings={}
        for profile in 'ABC':
            pair=[]
            for i,g in enumerate(gods(k,Z,profile)):
                dragon=Z[g.index('青')]
                pair.append(dict(triple=gods(k,w,profile)[i],up=gods(k,u,profile)[i],
                                 dragon=dragon,below=seat(k,dragon),onMetalTomb=dragon==TOMB['金'],
                                 aboveMetalTomb=seat(k,dragon)==TOMB['金']))
            readings[profile]=pair
        where={z:dict(seat=seat(k,z),inUp=z in u,inTriple=z in w,initial=z==w[0],
                      atHour=z=='酉',overHour=seat(k,z)=='酉') for z in Z}
        states={s:{z:Q['state'](a,z) for z in '申酉辰丑'} for s,a in zip('春夏秋冬土','甲丙庚壬戊')}
        rows[k]=dict(w=w,up=u,locations=where,readings=readings,states=states,
                     markers={m:{a:where[z] for a,z in pair.items()} for m,pair in MARKS.items()})
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
