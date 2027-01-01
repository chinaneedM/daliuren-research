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

annual=runpy.run_path(str(Path(__file__).with_name('paired-age-3373-r1.py')))['annual']


def audit():
    k,b,u,x,t=next(e for e in entries() if e[0]=='甲子9')
    comparisons={}
    for pair in ['子寅','辰午','午辰','寅子']:
        a,m=pair
        p,q=top(k,a),top(k,m)
        comparisons[pair]=dict(above=p+q,lowerHits=down(a,m,p,q),upperHits=up(a,m,p,q),
                               lowVsCourse=down(a,m,*x),fromAbove=up(a,m,*x))
    ages={}
    for mode in ['fixed','xun']:
        result={}
        for y in range(60):
            male,ma=annual(y,35,'男',mode=='xun')
            female,fa=annual(y,31,'女',mode=='xun')
            result[str(y)]=dict(born=male+female,matches=ma+fa=='子寅',asLives=male[1]+female[1]=='午辰')
        ages[mode]=result
    return dict(base=b,up=u,tables=t,readings=comparisons,ages=ages)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
