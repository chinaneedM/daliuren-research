"""Bifa 35 and 34. Own and crossed drains, and the underside of both hosts."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']


def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        under=E['flags'](k,S['shift'](x,int(k[2:])-1)+b)['seats']
        u,w=under
        a=r(g,x)==r(b,y)=='生'
        c=r(g,y)==r(b,x)=='生'
        both=r(x,g)==r(y,b)=='生'
        births=S['stage'](g,x)==S['stage'](b,y)=='生'
        if a or c or births or both or k=='庚子4':
            out[k]=dict(xy=xy,under=under,direct=a,cross=c,both=both,births=births,
                        same=r(g,b)=='同',base=[r(u,g),r(w,b)],stages=S['stage'](g,x)+S['stage'](b,y))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
