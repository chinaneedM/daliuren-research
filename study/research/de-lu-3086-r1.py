"""Bifa 87,90,95. The seat of virtue, stipend and daily post horse."""
import json
import runpy
from pathlib import Path

P=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
S=P['W']['S']
DE=dict(zip(S['ST'],'寅申巳亥巳寅申巳亥巳'))
LU=dict(zip(S['ST'],'寅卯巳午巳午申酉亥子'))


def audit():
    out={}
    for k,xy,void in S['plates']():
        g,b=k[:2]
        tags=DE[g]+LU[g]+P['post'](b)
        seats=''.join(S['shift'](c,int(k[2:])-1) for c in tags)
        stages=''.join(S['stage'](c,u) for c,u in zip(tags,seats))
        if '绝' in stages or stages=='墓墓墓' or k[2:] in ('6','7'):
            out[k]=dict(tags=tags,seats=seats,stages=stages,
                        stem_stage=S['stage'](g,seats[1]),empty=tags[1] in void)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
