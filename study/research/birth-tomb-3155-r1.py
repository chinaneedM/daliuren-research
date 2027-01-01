"""Bifa 33. Measure the direction, step eligibility, and tomb convention separately."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

def audit():
    books=L['X']['tables']()
    out={}
    for earth in '申寅':
        rows={}
        for k,xy,v in S['plates']():
            for n,b in books.items():
                w=b[k]
                if L['X']['D']['kind'](w)!='三支':
                    continue
                route=''.join(S['stage'](k[0],a,earth) for a in w[::2])
                if route in ['生墓','墓生']:
                    step=1-int(k[2:])
                    r=rows.setdefault(k,dict(xy=xy,route=route,words={}))
                    r['words'][n]=dict(w=w,aligned=all(S['shift'](a,step)==z for a,z in zip(w,w[1:])),
                                        mask=E['flags'](k,w)['mask'])
        out[earth]=rows
    return dict(rows=out,cases=E['probe'](['甲辰2','甲子4','乙未9','乙丑3','丙寅5','壬子11','壬寅11']))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
