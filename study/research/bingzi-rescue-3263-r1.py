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

C=runpy.run_path(str(Path(__file__).with_name('harm-use-3262-r1.py')))


def audit():
    k,b,u,x,t=next(a for a in entries() if a[0]=='丙子6')
    m=L['Q']['analyze'](k)
    assert move('申',7)=='卯'
    variants={}
    for f in m['eligible']:
        w=''.join(move(f,7*i) for i in range(3))
        variants[f]=dict(w=w,positions=[i+1 for i,c in enumerate(u) if c==f],
                         tags=C['classify'](b,x,w),mask=E['flags'](k,w)['mask'],
                         initialOverDay=r(f,k[0]),lastToDay=r(w[-1],k[0]),
                         houseToFirst=r(x[1],f),endLink=r(f,w[-1]),generals=gods(k,w))
    return dict(key=k,base=b,upper=u,top=x,records=t,depth=m,variants=variants,
                lessonGenerals=gods(k,u),hourToGeneral={z:move(z,7) for z in Z})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
