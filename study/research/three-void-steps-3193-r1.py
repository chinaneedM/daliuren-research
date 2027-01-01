"""Bifa 18. Three successive decan voids versus one fixed void pair."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

shift=S['shift']


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支':
                continue
            a=E['flags'](k,w)
            windows=[''.join(shift(x,-2*i) for x in a['void']) for i in range(3)]
            if all(z in v for z,v in zip(w,windows)):
                rows[k]=dict(xy=L['tops'](k),w=w,windows=windows,seats=a['seats'],mask=a['mask'],
                             walk=all(shift(z,1-int(k[2:]))==b for z,b in zip(w,w[1:])))
        out[n]=rows
    auditkeys='甲辰3 甲申3 乙卯3 丁卯3 戊午3'.split()
    return dict(books=out,variants=E['probe'](auditkeys))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
