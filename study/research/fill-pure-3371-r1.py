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


def missing(w):
    if any(z not in Z for z in w):
        return None
    parity={Z.index(z)%2 for z in w}
    if len(parity)!=1:
        return None
    return ''.join(z for z in Z[parity.pop()::2] if z not in w)


def top(k,z):
    return move(z,1-int(k[2:]))

EX={'甲辰3':('戌申午','午'),'癸卯9':('酉丑巳','未')}


def audit():
    rows={}
    options={}
    for k,b,u,x,t in entries():
        if k in EX:
            w,y=EX[k]
            z=top(k,y)
            a=missing(u+w)
            options[k]=[i for i in range(512) if missing(''.join(c for j,c in enumerate(b+u+w) if (1<<j)&i))==z]
            rows[k]=dict(base=b,up=u,text=w,need=a,year=y,above=z,require=seat(k,a),
                         tables=t,gaps={p:missing(u+v) for p,v in t.items() if known(v)})
        if k[0]=='癸' and u[0]=='巳':
            w=EX['癸卯9'][0]
            a=missing(u+w)
            rows.setdefault(k,{}).update(tryDay=dict(up=u,gap=a,fits=a=='亥',same=[p for p,v in t.items() if v==w]))
    return dict(rows=rows,options=options,both=sorted(set.intersection(*map(set,options.values()))))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
