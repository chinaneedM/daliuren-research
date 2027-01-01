"""Bifa 22. Compare both solutions six steps apart and the reversed upper-harm pattern."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']



def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        h=S['shift'](xy[0],int(k[2:])-1)
        a=(Z.index(b)+Z.index(h))%12
        u=sum(Z.index(z) for z in xy)%12
        if (a,u) not in [(7,1),(1,7),(1,1),(7,7)]:
            continue
        out[k]=dict(diagonal=(Z.index(h)+Z.index(xy[1]))%12,lower=a,upper=u,xy=xy,ground=h+b,void=E['flags'](k,xy),
                    generals=E['T']['D']['A']['gods'](k,xy))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
