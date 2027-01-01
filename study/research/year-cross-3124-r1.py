"""Test direction, opposition and successive attacks in year-seat examples."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    for m in Z:
        for f in Z:
            for d in range(12):
                x,y=S['shift'](m,d),S['shift'](f,d)
                rel=S['relations']
                def hit(a,b):
                    return rel(a,b)=='克'
                flags=[hit(m,y) and hit(f,x),hit(y,m) and hit(x,f),
                       hit(x,y) or hit(y,x),hit(m,f) or hit(f,m),
                       S['shift'](m,6)==f,hit(f,m) and hit(m,y) and hit(y,x)]
                name=m+f+str((12-d)%12+1)
                rows[name]=x+y+''.join(str(int(v)) for v in flags)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
