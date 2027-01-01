"""Bifa 30. Use the opposite house on the ground and compare two monthly tables."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

def audit():
    months={}
    for i,(x,y,w) in enumerate(zip('丑寅卯辰巳午未申酉戌亥子','丑未寅申卯酉辰戌巳亥午子','戌酉申未午巳辰卯寅丑子亥'),1):
        months[str(i)]=dict(branch=x,taboo=y,aversion=w)
    tiger={}
    queen={}
    for k,xy,v in S['plates']():
        b=k[1]
        opposite=S['shift'](xy[1],6)
        for i,h in enumerate('昼夜'):
            if E['T']['mount'](k,i,'A','白')[0]==opposite:
                tiger[k+h]=dict(y=xy[1],**E['flags'](k,opposite))
            if E['T']['mount'](k,i,'A','后')[0]==xy[1] and S['relations'](xy[1],b)=='克':
                queen[k+h]=dict(y=xy[1],grave=S['stage'](b,xy[1])=='墓',
                                months=[m for m,r in months.items() if r['taboo']==r['aversion']==xy[1]])
    return dict(months=months,tiger=tiger,queen=queen)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
