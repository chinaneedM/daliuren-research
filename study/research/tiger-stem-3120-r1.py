"""Bifa 61. Test all stem tombs, attacks, and Yi days with Wei tiger."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
T=E['T']


def audit():
    tomb={}
    ghost={}
    yi={}
    for k,xy,v in S['plates']():
        g=k[0]
        x=xy[0]
        ding=S['shift'](k[1],3-S['ST'].index(g))
        for i,h in enumerate('昼夜'):
            p,turn=T['mount'](k,i,'A','白')
            seat=S['shift'](p,int(k[2:])-1)
            if p==x:
                entry=dict(x=x,ding=ding,empty=x in v,turn=turn)
                if S['stage'](g,x)=='墓':
                    tomb[k+h]=entry
                if S['relations'](x,g)=='克':
                    ghost[k+h]=entry
            if g=='乙' and p=='未':
                yi[k+h]=dict(seat=seat,turn=turn,stem=x)
    return dict(tomb=tomb,ghost=ghost,yi=yi)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
