"""Bifa 32. A vermilion bird harming the stem may sit away from the stem."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

def audit():
    out={}
    for p in L['PROFILES']:
        data={}
        for k,xy,v in S['plates']():
            for i,h in enumerate('昼夜'):
                z,direction=E['T']['mount'](k,i,p,'朱')
                if S['relations'](z,k[0])=='克':
                    data[k+h]=dict(x=z,seat=S['shift'](z,int(k[2:])-1),turn=direction,
                                    on_stem=z==xy[0],on_branch=z==xy[1])
        out[p]=data
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
