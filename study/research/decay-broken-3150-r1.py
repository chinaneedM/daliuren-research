"""Bifa 36. Cross two seats, two stage subjects, and three earth conventions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    result={}
    for earth in '申寅亥':
        rows={}
        for k,xy,v in S['plates']():
            g,b=k[:2]
            x,y=xy
            broken='酉巳丑'[(Z.index(b)-2)%3]
            marks=''.join(str(int(S['stage'](u,z,earth)=='败')) for u,z in [(g,x),(b,y),(g,y),(b,x)])
            if marks[:2]=='11' or (x==broken and '1' in marks[::3]) or (y==broken and '1' in marks[1:3]):
                rows[k]=dict(xy=xy,broken=broken,marks=marks,gods=E['T']['D']['A']['gods'](k,xy))
        result[earth]=rows
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
