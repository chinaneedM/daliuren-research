"""Bifa 66. Distinguish the branch tomb as wealth from occupying the branch."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    t=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        m=next(x for x in Z if S['stage'](b,x)=='墓')
        wealth=S['relations'](g,m)=='克'
        door=b in '卯酉'
        if not (wealth or door):
            continue
        seat=S['shift'](m,int(k[2:])-1)
        first={}
        for n,r in t.items():
            w=r[k]
            if L['X']['D']['kind'](w)!='三支':
                first[n]=None
            else:
                first[n]=w[0]+S['shift'](w[0],int(k[2:])-1)
        rows[k]=dict(xy=xy,tomb=m,seat=seat,wealth=wealth,door=door,first=first)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
