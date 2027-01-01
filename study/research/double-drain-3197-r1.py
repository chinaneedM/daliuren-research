"""Bifa 15. Separate double generation, Dark Warrior and Sky."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']


def audit():
    out={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        x=xy[0]
        if r(k[0],x)!='生':
            continue
        for j,h in enumerate(gods(k,x)):
            mode='双生' if r(x,HOME[h])=='生' else ''
            mode+=dict(玄='盗',空='空').get(h,'')
            if not mode:
                continue
            rec=dict(xy=xy,general=h,mode=mode,gate=x==k[1],words={})
            for n,t in books.items():
                w=t[k]
                if L['X']['D']['kind'](w)=='三支':
                    rec['words'][n]=dict(w=w,gods=gods(k,w)[j],mask=E['flags'](k,w)['mask'])
            out[k+'昼夜'[j]]=rec
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
