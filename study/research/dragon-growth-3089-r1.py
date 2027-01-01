"""Bifa 92. Monthly qi versus feeding the stem and the long-life position."""
import json
import runpy
from pathlib import Path

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
S=T['S']
EX={'丙':'4寅夜3','丁':'6寅夜3','戊':'10申昼9','己':'3巳昼6'}


def audit():
    out={}
    for p in T['L']['PROFILES']:
        rows={}
        for k,xy,void in S['plates']():
            for i,h in enumerate('昼夜'):
                z,d=T['mount'](k,i,p,'青')
                if z!=xy[0]:
                    continue
                month=S['Z'].index(z)+1
                ident=k[2:]+z+h+str(month)
                rows[k+h]=dict(z=z,month=month,empty=z in void,match=EX.get(k[0])==ident,
                        relation=S['relations'](z,k[0]),
                        stage=S['stage'](k[0],z),fire=S['stage'](k[0],z,'寅'),
                        seat=T['W']['MOVE'](z,int(k[2:])-1))
        out[p]=rows
    return out


def branch_feeding():
    return {k+h:xy[1] for k,xy,_ in S['plates']() for i,h in enumerate('昼夜')
            if T['mount'](k,i,'A','青')[0]==xy[1] and S['feeds'](xy[1],k[1])}


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
