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


def down(a,b,x,y):
    return r(a,y)==r(b,x)=='克'


def up(a,b,x,y):
    return r(y,a)==r(x,b)=='克'

TEXT='甲子午 甲午酉 甲戌亥 甲辰亥 乙亥午 戊辰子 壬辰子 辛丑子 庚戌子 丁卯丑 乙酉寅 辛酉卯 癸卯辰 己卯辰 丙午申 辛巳申 丁亥巳 乙巳酉 癸未亥'.split()


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if not down(*k[:2],*x):
            continue
        token=k[:2]+x[0]
        rows[k]=dict(token=token,base=b,lessons=u,distinct=len(set(u)),xy=x,
                     printed=token in TEXT,home=down(*b,*x),distinctSeats=b[0]!=b[1])
    assert sorted(TEXT)==sorted(v['token'] for v in rows.values() if v['printed'])
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
