"""Check daily stipend, its seat and decan tail independently."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

LU=dict(zip(S['ST'],'寅卯巳午巳午申酉亥子'))


def audit():
    data={}
    for k,xy,v in S['plates']():
        g=k[0]
        tail=S['shift'](k[1],9-S['ST'].index(g))
        p=LU[g]
        seat=S['shift'](p,int(k[2:])-1)
        if p==tail or p in v or S['stage'](p,seat)=='绝':
            data[k]=dict(lu=p,seat=seat,empty=p in v,tail=p==tail,
                         attack=S['relations'](seat,p)=='克',end=S['stage'](p,seat)=='绝',
                         gods=E['T']['D']['A']['gods'](k,p))
    return data


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
