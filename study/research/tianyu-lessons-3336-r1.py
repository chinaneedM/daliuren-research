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

OBS={'乙酉':('酉寅寅未','未子巳','寅','午'),'乙丑':('酉寅午亥','寅未子','酉','')}


def audit():
    result={}
    for k,b,u,x,t in entries():
        if k[:2] not in OBS:
            continue
        up,w,lower,hour=OBS[k[:2]]
        a=L['Q']['analyze'](k)
        actual=t['S']
        y=seat(k,actual[0])
        hit=dict(up=u==up,triple=w==actual,ground=seat(k,w[0])==lower,
                 gang=seat(k,'辰')=='亥')
        hit['edge']=''.join(move(z,1-int(k[2:])) for z in '申酉戌亥')=='丑寅卯辰'
        result[k]=dict(lessons=a['lessons'],raw=a['raw'],eligible=a['eligible'],up=u,tables=t,
             checks=hit,gang=seat(k,'辰'),seat=y,wei=seat(k,'未'),tomb=actual[0]=='未',
             lowerOvercomes=r(y,actual[0])=='克',generalIfNoon=move('午',1-int(k[2:])),
             hourIfSi=seat(k,'巳'),noonGiven=bool(hour))
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
