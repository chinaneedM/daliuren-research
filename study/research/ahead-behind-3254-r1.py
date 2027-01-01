"""A named spirit in the Geng-Chen pair versus the stem palace and the first upper."""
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



def offset(a,b):
    return (Z.index(a)-Z.index(b)+6)%12-6


def audit():
    out={}
    for k,b,u,xy,t in entries():
        if k[:2]!='庚辰':
            continue
        seat=move('午',int(k[2:])-1)
        out[k]=dict(up=u,base=b[0],seat=seat,words=t,
                    noonToHome=offset('午',b[0]),noonToUpper=offset('午',u[0]),
                    seatToHome=offset(seat,b[0]),seatToUpper=offset(seat,u[0]))
    others=[]
    for d in range(12):
        for g in Z:
            for x in Z:
                top=move(g,d)
                seat=move(x,-d)
                if offset(x,top)!=offset(seat,g):
                    others.append([d,g,x])
    return dict(gengchen=out,failures=others)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
