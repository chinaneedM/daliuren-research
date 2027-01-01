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



DAYS='戊子 戊午 壬子 壬午 乙卯 乙酉 己卯 己酉 辛卯 辛酉'.split()
TITLES={'己卯3':3472,'己卯7':3548,'壬午11':4366,'乙酉4':4922,'辛卯10':6297,
        '乙卯3':11123,'戊午5':11862,'戊午6':11885}


def chosen():
    for k,b,u,x,t in entries():
        if k[:2] in DAYS:
            yield k,b,u,x,t


# local readings and controls. The column labelled chen is the phrase under test.
READ={
    '戊寅11':(3395,'辰','辰午申'),
    '己卯3':(3479,'丑','丑亥酉'),
    '己卯6':(3537,'戌',''),
    '己卯12':(3663,'辰',''),
    '乙亥12':(2799,'巳',''),
    '乙卯3':(11127,'丑','丑亥酉'),
    '辛卯3':(6177,'亥','亥酉未')
}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in READ:
            continue
        line,a,target=READ[k]
        y=seat(k,a)
        rows[k]=dict(line=line,base=b,up=u,upper=a,seat=y,isChen=y=='辰',isDayBranch=y==k[1],
                     tables=t,target=target,match=[p for p,w in t.items() if w==target] if target else [],
                     flags=E['flags'](k,target) if target else None,
                     gods={p:gods(k,target,p) for p in 'ABC'} if target else {},
                     generalBranch=top(k,'子'))
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
