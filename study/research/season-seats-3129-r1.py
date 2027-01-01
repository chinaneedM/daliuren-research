"""Month attributes and general-on-seat conditions. No clinical claims."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    t=L['X']['tables']()
    months={}
    for i in range(12):
        a,b=Z[i],Z[(i+6)%12]
        months[str(i+1)]=dict(live=a,dead=b,relation=S['relations'](a,b))
    feast={}
    shen={}
    wu={}
    basin={}
    other={}
    for k,xy,v in S['plates']():
        d=int(k[2:])-1
        def gens(x):
            return E['T']['D']['A']['gods'](k,x)
        if k[0] in '壬癸' and xy[1]=='未':
            feast[k]=dict(xy=xy,gods=gens('未'),ding=S['shift'](k[1],3-S['ST'].index(k[0])),
                          words={n:r[k] for n,r in t.items()})
        if d in (9,5) or k[0]=='庚' and d in (10,9,11):
            other[k]=dict(xy=xy,words={n:r[k] for n,r in t.items()},gods=gens('申'),
                          shen_seat=S['shift']('申',d),you_seat=S['shift']('酉',d))
        if d==7:
            shen[k]=dict(gods=gens('申'),relation=S['relations']('申',k[0]))
        if k[0]=='戊' and k[1]=='辰':
            wu[k]=[list(E['T']['mount'](k,i,'A','玄')) for i in (0,1)]
        if k[1]==Z[S['ST'].index(k[0])]:
            for tub in '辰未戌丑':
                x=S['shift'](tub,-d)
                basin[k+tub]=x+''.join(gens(tub))
    return dict(months=months,feast=feast,shen=shen,wu=wu,basin=basin,other=other)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
