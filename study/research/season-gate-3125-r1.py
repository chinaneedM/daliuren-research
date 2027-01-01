"""Bifa 65. Locate all lesson positions for a stem tomb used as first."""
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
        m=next(x for x in Z if S['stage'](g,x)=='墓')
        z=L['Q']['analyze'](k)
        positions=''.join(str(i+1) for i,s in enumerate(z['lessons']) if s[0]==m)
        words={n:r[k] for n,r in t.items()}
        used={n:(s[0]==m if L['X']['D']['kind'](s)=='三支' else None) for n,s in words.items()}
        if g=='甲' or positions or any(used.values()):
            rows[k]=dict(xy=xy,tomb=m,season='春夏秋冬'['丑辰未戌'.index(m)],
                         ding=m==S['shift'](b,3-S['ST'].index(g)),void=m in v,
                         lessons=z['lessons'],positions=positions,layer=z['layer'],
                         eligible=z['eligible'],direction=z['positions'],words=words,first=used)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
