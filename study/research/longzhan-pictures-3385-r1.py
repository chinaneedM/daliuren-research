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



DOORS='卯酉'


def check(k,w):
    z=k[1]
    f=w[0]
    g=seat(k,f)
    return dict(day=z in DOORS,first=f in DOORS,below=g in DOORS,word=w,seat=g,
                anyDoor=any(a in DOORS for a in w),sameFirst=f==z,sameBelow=g==z)


def code(v):
    return ''.join(str(int(v[i])) for i in ['day','first','below'])

CASES={
    '丁卯7':('戌辰','卯酉卯','常朱常','卯'),
    '乙卯12':('巳辰','辰巳午','勾青空','卯'),
    '丁卯6':('','戌巳子','','卯'),
    '乙卯11':('午辰','','','卯')
}


def audit():
    records={}
    for k,b,u,x,t in entries():
        if k not in CASES:
            continue
        jh,word,seq,y=CASES[k]
        if jh:
            assert top(k,jh[1])==jh[0]
        w=t['S']
        a=[k[0],u[0],k[1],u[2]]
        records[k]=dict(hourPair=jh,printed=word,printedGods=seq,up=u,tables=t,year=y,
                        lowerAttacks=[i+1 for i in range(4) if r(a[i],u[i])=='克'],
                        upperAttacks=[i+1 for i in range(4) if r(u[i],a[i])=='克'],
                        view=check(k,w),gauges={p:gods(k,w,p) for p in 'ABC'},yearAbove=top(k,y),
                        possible=[top(k,h)+h for h in Z])
    return records


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
