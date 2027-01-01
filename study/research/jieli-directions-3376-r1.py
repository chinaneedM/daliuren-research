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

FIELDS=[["庚午11",1684,"芜淫"],["辛未4",1766,"芜淫"],["辛未10",1867,"芜淫"],["乙亥4",2697,"芜淫"],["壬午12",4389,"芜淫"],["癸未3",4458,"解离"],["癸巳2",6595,"解离"],["丁酉3",7493,"芜淫"],["庚子8",8230,"芜淫"],["辛丑8",8406,"芜淫"],["辛丑9",8421,"芜淫"],["辛丑11",8451,"芜淫"],["癸卯6",8812,"芜淫"],["庚戌6",10288,"芜淫"],["壬戌10",12906,"芜淫"]]


def audit():
    rows={}
    for k,b,u,x,t in entries():
        for target,line,label in FIELDS:
            if target!=k:
                continue
            rows[k]=dict(line=line,label=label,base=b,xy=x,lessons=u,distinct=len(set(u)),
                         lowerHits=down(*k[:2],*x),upperHits=up(*k[:2],*x),
                         first=r(k[0],x[1]),second=r(k[1],x[0]),word=t['S'])
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
