"""Bifa 52. Locate hidden generals using all seats, independent of the four lessons."""
from pathlib import Path
import runpy
import json
from collections import Counter

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
Z=A['S']['Z']
T=A['T']
S=A['S']
SIX='蛇朱勾空白玄'
SEATS='子丑卯巳午申'


def audit():
    counts=Counter()
    examples={}
    for k,xy,void in S['plates']():
        if k[1] not in '子丑':
            continue
        seat=lambda z:S['shift'](z,int(k[2:])-1)
        graves=''.join(map(seat,'辰戌丑未'))
        sunk=set(graves)==set('寅巳申亥')
        for i,h in enumerate('昼夜'):
            pair=A['noble'](k[0])
            q=seat(pair[i])
            laid=''.join(seat(T['mount'](k,i,'A',g)[0]) for g in SIX)
            hidden=laid==SEATS
            if hidden!=(q=='亥'):
                raise ValueError(k)
            counts['兼' if hidden and sunk else '藏' if hidden else '没' if sunk else '无']+=1
            if hidden or sunk:
                key=k[0]+k[2:]+h
                examples[key]=dict(noble=pair[i],seat=q,laid=laid,graves=graves,
                                   hidden=hidden,sunk=sunk,calendar=[])
                for month in '寅巳申亥':
                    hour=seat(month)
                    if (hour in '卯辰巳午未申')==(i==0):
                        examples[key]['calendar'].append(month+hour)
    return dict(counts=dict(counts),cases=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
