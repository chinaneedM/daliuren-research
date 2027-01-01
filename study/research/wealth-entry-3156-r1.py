"""Bifa 32. Enumerate every path using a day-stem or first-lesson source."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

def hit(a,b):
    return S['relations'](a,b)=='克'


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            a,m,c=w
            f=hit(a,m) and hit(m,c)
            rev=hit(c,m) and hit(m,a)
            ground=E['flags'](k,w)['seats']
            attacked=all(hit(z,h) for z,h in zip(ground,w))
            if f or rev or attacked:
                out[n][k]=dict(xy=xy,w=w,ground=ground,f=f,r=rev,fd=f and hit(c,g),
                               rd=rev and hit(a,g),p=f and hit(g,a),q=f and hit(x,a),
                               ghost=hit(x,g),allThree=attacked,
                               allFive=attacked and hit(g,x) and hit(b,y))
    limits={}
    for d in range(12):
        for start in Z:
            w=''.join(S['shift'](start,i*d) for i in range(4))
            if all(hit(a,b) for a,b in zip(w,w[1:])):
                limits[w]=d
    return dict(books=out,runs=limits)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
