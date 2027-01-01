"""Which reference can the third and fourth lessons share?"""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    special={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        y=xy[1]
        w=S['shift'](y,1-int(k[2:]))
        def ghost(a,b):
            return S['relations'](a,b)=='克'
        common=ghost(y,g) and ghost(w,g)
        branch=ghost(y,b) and ghost(w,b)
        local=ghost(y,b) and ghost(w,y)
        if common or branch or local:
            rows[k]=dict(upper=y+w,day=common,branch=branch,local=local,
                         mask=E['flags'](k,y+w)['mask'],same=(y==w))
        if ghost(y,g) and ghost(y,b):
            special[k]=dict(top=y,break_year=S['shift'](y,6))
    return dict(rows=rows,special=special,zhu=E['T']['D']['A']['gods']('丙辰11','午'))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
