"""Bifa 23–24. First and last branch roles. Contrast geometric witnesses and books."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def routes(xy,w):
    return ('支' if w[0]+w[2]==xy[::-1] else '')+('干' if w[0]+w[2]==xy else '')


def audit():
    books=L['X']['tables']()
    out={n:{} for n in books}
    possible={}
    for k,xy,v in S['plates']():
        d=1-int(k[2:])
        x,y=xy
        h=S['shift'](x,-d)
        p=''.join(a for a,z,t in [('支',y,x),('干',x,y)] if S['shift'](z,2*d)==t)
        if p:
            possible[k]=p
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            u=routes(xy,w)
            if u:
                out[n][k]=dict(xy=xy,home=h,w=w,route=u,expected=p,
                    normal=all(S['shift'](a,d)==b for a,b in zip(w,w[1:])),
                    cross=(Z.index(x)+Z.index(k[1]))%12==1 and x!=y,
                    mask=E['flags'](k,w)['mask'])
    return dict(possible=possible,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
