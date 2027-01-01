"""Bifa 72. Recover annual and monthly labels only after fixing positions."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    pair={}
    signs={}
    gates={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        for i in (-2,2):
            year=S['shift'](x,-i)
            if S['shift'](year,-i)==y:
                pair[k]=dict(year=year,xy=xy,first='丧' if i==2 else '吊')
        for j,p in enumerate(E['T']['D']['A']['gods'](k,xy)):
            if '常' in p:
                u=xy[p.index('常')]
                signs[k+'昼夜'[j]]=dict(xy=xy,gods=p,month=(Z.index(u)+6)%12+1,
                         to_g=S['relations'](u,g),to_b=S['relations'](u,b),void=v,
                         ding=S['shift'](b,3-S['ST'].index(g)),cap='辰丑戌未'[Z.index(b)%4])
            if b in '卯酉' and p[1]=='蛇' and S['stage'](g,y)=='墓':
                gates[k+'昼夜'[j]]=dict(tomb=y,year=S['shift'](y,5),month=(10-Z.index(y))%12+1)
    control={}
    for k in ('己亥2','己亥8','辛亥2'):
        y=S['shift']('亥',1-int(k[2:]))
        control[k]=dict(y=y,gods=E['T']['D']['A']['gods'](k,y),month=(Z.index(y)+6)%12+1)
    return dict(pair=pair,signs=signs,gates=gates,control=control)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
