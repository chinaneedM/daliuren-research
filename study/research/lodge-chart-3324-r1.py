"""Read supplied palace, ground/year, date and transmission predicates separately."""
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

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
CASES=[
    ('丙午4','卯午',9,3,'卯','卯','蛇阴白'),
    ('己卯4','酉子',3,15,'酉','卯','勾蛇阴'),
    ('壬子10','午卯',1,14,'亥','午',''),
    ('壬子10','午卯',6,2,'午','午',''),
    ('己酉10','亥申',1,22,'亥','卯',''),
    ('庚戌6','卯申',9,14,'卯','戌','')]


def audit():
    index={k:(u,t) for k,b,u,x,t in entries()}
    out=[]
    for k,jh,m,d,sun,moon,label in CASES:
        u,t=index[k]
        w=t['S']
        shift=1-int(k[2:])
        assert move(jh[1],shift)==jh[0]
        def read(z):
            seat=move(z,-shift)
            return dict(z=z,seat=seat,cardinal=seat in M,initial=w[0]==z,any=z in w)
        variants={}
        for name,h in [('straight',''),('six',P['HOLD']),('five','奎井张翼氐')]:
            lodge,z=P['predict'](h)[m,d]
            variants[name]=dict(lodge=lodge,**read(z))
        out.append(dict(k=k,month=m,day=d,generalHour=jh,up=u,w=w,tables=t,gang=move('辰',-shift),
                        sun=read(sun),moon=read(moon),computed=variants,plateLabel=label,
                        sameGeneral=sun==jh[0],matches={p:['昼夜'[i] for i,g in enumerate(gods(k,w,p))
                                                     if g==label] for p in 'ABC'}))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
