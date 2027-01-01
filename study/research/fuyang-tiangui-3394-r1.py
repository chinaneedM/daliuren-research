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

from collections import Counter
month=runpy.run_path(str(Path(__file__).with_name('soul-months-3363-r1.py')))['month']
TITLES={'己巳6':1435,'庚午10':1669,'辛未5':1785,'丙子9':2923}


def audit():
    rows={}
    c=Counter()
    for k,b,u,x,t in entries():
        w=t['S']
        c['firstMiddle']+=int(w[0] in M)
        c['firstDirect']+=int(w[0] in M and w[0] in x)
        c['anyMiddle']+=int(bool(set(w)&M))
        if k not in TITLES:
            continue
        choices={}
        for method in ('课经伏殃','伏殃'):
            mm=[month(i)[method] for i in range(1,13)]
            choices[method]=dict(first=[i for i,z in enumerate(mm,1) if w[0]==z],
                                  any=[i for i,z in enumerate(mm,1) if z in w],
                                  direct=[i for i,z in enumerate(mm,1) if w[0]==z and z in x])
        rows[k]=dict(line=TITLES[k],b=b,up=u,tables=t,firstSeat=seat(k,w[0]),choices=choices)
    return dict(rows=rows,totals=c)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
