"""Bifa 17–18. A three-branch run is wholly void on both axes only on an aligned boundary."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']



def audit():
    out={}
    for n,t in L['X']['tables']().items():
        rows={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支':
                continue
            step=next((d for d in [1,-1] if all(S['shift'](a,d)==b for a,b in zip(w,w[1:]))),0)
            if not step:
                continue
            v=E['flags'](k,w)
            rows[k]=dict(w=w,xy=L['tops'](k),step=step,mask=v['mask'],void=v['void'],
                         full='0' not in v['mask'],aligned=step==(1-int(k[2:])+6)%12-6)
        out[n]=rows
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
