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

OBS={'甲寅':'寅酉','甲申':'亥午','壬辰':'辰巳'}


def audit():
    out={}
    for k,b,u,x,t in entries():
        if k[:2] not in OBS:
            continue
        j,h=OBS[k[:2]]
        if move(h,1-int(k[2:]))!=j:
            continue
        a=L['Q']['analyze'](k)
        low=''.join(z[0] for z in a['lessons'] if r(z[1],z[0])=='克')
        high=''.join(z[0] for z in a['lessons'] if r(z[0],z[1])=='克')
        raw=low or high
        parity='甲乙丙丁戊己庚辛壬癸'.index(k[0])%2
        eligible=set(z for z in raw if Z.index(z)%2==parity)
        assert len(eligible)==1 and eligible==set(a['eligible'])
        chosen=eligible.pop()
        def chain(z):
            return ''.join(move(z,(1-int(k[2:]))*i) for i in range(3))
        out[k]=dict(generalHour=j+h,lessons=a['lessons'],lower=low,upper=high,compared=chain(chosen),
                    firstListed=chain(raw[0]),tables=t)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
