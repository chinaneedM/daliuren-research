"""Bifa 21. Read the Fuyin mentions literally before trying a geometric substitute."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

G=runpy.run_path(str(Path(__file__).with_name('six-edges-3178-r1.py')))
r=S['relations']


def cross():
    return {k:v for k,v in G['audit']().items() if v['cross'] and v['dist']}

X=runpy.run_path(str(Path(__file__).with_name('fuyin-xing-3062-r1.py')))['X']


def pair(a,b):
    i,j=Z.index(a),Z.index(b)
    return ''.join(n for n,p in [('合',(i+j)%12==1),('害',(i+j)%12==7),
        ('冲',(i-j)%12==6),('刑',X[a]==b or X[b]==a)] if p)


def audit():
    rows={}
    keys=set(cross())|{k[:2]+'1' for k in cross()}|{'丁丑2','己丑2'}
    for k,xy,v in S['plates']():
        if k not in keys:
            continue
        h,b=S['shift'](xy[0],int(k[2:])-1),k[1]
        x,y=xy
        rows[k]=dict(base=h+b,xy=xy,lower=pair(h,b),upper=pair(x,y),
                     lateral=[pair(h,y),pair(b,x)],own=[pair(h,x),pair(b,y)],
                     mask=E['flags'](k,xy)['mask'])
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
