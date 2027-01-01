"""Bifa 19–20. Structural lunar month labels only. No outcome predictions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']


def tai(a,earth='子'):
    return next(x for x in Z if S['stage'](a,x,{'子':'寅','午':'申'}[earth])=='胎')


def audit():
    books=L['X']['tables']()
    out={}
    for earth in '子午':
        rows={}
        for k,xy,v in S['plates']():
            g=k[0]
            a=tai(g,earth)
            if xy[0]!=a:
                continue
            z=Z.index(a)
            first={}
            for n,t in books.items():
                w=t[k]
                first[n]=w[0] if L['X']['D']['kind'](w)=='三支' else '-'
            rows[k]=dict(xy=xy,role=r(g,a),birth=z+1,death=(z+6)%12+1,
                    mask=E['flags'](k,a)['mask'],first=first)
        out[earth]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
