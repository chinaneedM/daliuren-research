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


def audit():
    out={}
    for k,b,u,x,t in entries():
        label=TITLE.get(k,'')
        ph=PH[k[0]]
        gang=seat(k,'辰')
        start=BIRTH[ph]
        stemIndex='甲乙丙丁戊己庚辛壬癸'.index(k[0])
        sign=1 if stemIndex%2==0 else -1
        alternate=move('寅卯巳午巳午申酉亥子'[stemIndex],-3*sign)
        if not ('天狱' in label or gang in (start,alternate)):
            continue
        w=t['S']
        tomb=TOMB[ph]
        z=w[0]
        out[k]=dict(title='天狱' in label,gang=gang,birth=start,tied=gang==start,
                    alternate=alternate,altTie=gang==alternate,altTomb=move(alternate,8*sign),
                    altInside=move(alternate,8*sign) in w,
                    group=gang in (start,move(start,4),move(start,8)),up=u,tables=t,
                    startAbove=u[0]==start,lower=seat(k,z),enemy=r(seat(k,z),z)=='克',
                    tomb=tomb,first=z==tomb,inside=tomb in w,day=r(k[0],z) in ('克','受克'),
                    seasons=''.join(s for s,g in zip('春夏秋冬','甲丙庚壬') if r(g,z) in ('克','受克')))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
