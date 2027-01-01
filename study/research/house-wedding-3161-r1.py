"""Bifa 29. Check the exact direction and the role of the lower branch."""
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
        x,y=xy
        home=S['shift'](x,int(k[2:])-1)
        if S['relations'](g,b)=='克' and (x==b or y==home):
            out[k]=dict(xy=xy,home=home,branchOnStem=x==b,stemOnBranch=y==home,
                        toUpper=S['relations'](b,y),mask=E['flags'](k,xy)['mask'])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
