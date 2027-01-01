"""Bifa 2. Endpoints and return to the four lessons are different queries."""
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

groups=('申子辰','寅午戌','亥卯未','巳酉丑')


def audit():
    books=L['X']['tables']()
    ends={}
    heart={}
    out={n:{} for n in books}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        base=S['shift'](xy[0],int(k[2:])-1)
        h=S['shift'](b,-S['ST'].index(g))
        tail=S['shift'](h,9)
        if xy in (tail+h,h+tail):
            ends[k]=dict(xy=xy,base=base,first=h,last=tail)
        up=''.join(p[0] for p in L['Q']['analyze'](k)['lessons'])
        if b in up:
            heart[k]=dict(up=up,distinct=len(set(up)))
        tri=next((t for t in groups if base!=b and base in t and b in t),None)
        named=k[:2] in ['丁卯','丁亥','己卯','己亥'] and xy[0] in '卯亥'
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            fits=set(w)<=set(up)
            if fits or named or set(w)<=set(up+base+b):
                out[n][k]=dict(up=up,w=w,base=base,unique=len(set(up)),fits=fits,
                               distinct=len(set(w)),tri=tri,same=bool(tri and set(w)==set(tri)),named=named,
                               tie=''.join(c for c,ok in zip('干支',[xy[1]==base,xy[0]==b]) if ok))
    return dict(endpoints=ends,books=out,heart=heart)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
