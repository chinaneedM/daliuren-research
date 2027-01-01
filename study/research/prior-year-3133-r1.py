"""Old year over house. Solve for the year instead of selecting a convenient year."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    rows={}
    months={}
    for i in range(12):
        months[str(i+1)]=dict(ghost='酉午卯子'[i%4],live=Z[i],dead=Z[(i+6)%12])
    for k,xy,v in S['plates']():
        y=xy[1]
        b=S['relations'](y,k[1])
        g=S['relations'](y,k[0])
        gods=E['T']['D']['A']['gods'](k,y)
        if b=='克':
            rows[k]=dict(top=y,year=S['shift'](y,1),to_stem=g,gods=gods,
                         ghost=[m for m,r in months.items() if r['ghost']==y],
                         live=Z.index(y)+1,dead=(Z.index(y)+6)%12+1)
    return dict(months=months,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
