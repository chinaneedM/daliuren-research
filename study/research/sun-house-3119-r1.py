"""Bifa 60 and 39. Month general and occupied hour must turn together."""
from pathlib import Path
from collections import Counter
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
T=E['T']
Z=S['Z']
DAY='卯辰巳午未申'


def audit():
    seats={h:Counter() for h in '昼夜'}
    houses={}
    controls={}
    count=Counter()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        d=int(k[2:])-1
        y=xy[1]
        for i,h in enumerate('昼夜'):
            wu,_=T['mount'](k,i,'A','玄')
            seat=S['shift'](wu,d)
            seats[h][seat]+=1
            if k in ('壬申7','辛亥12'):
                controls[k+h]=dict(xy=xy,wu=wu,seat=seat,void=v)
        for month in Z:
            hour=S['shift'](month,d)
            i=int(hour not in DAY)
            j=T['D']['A']['gods'](k,month)[i]
            if j=='玄':
                count['wu_hour_'+hour]+=1
            if month!=y:
                continue
            if hour!=b:
                raise ValueError(k)
            r=dict(xy=xy,hour=hour,period='昼夜'[i],general=j,empty=month in v,
                   relation=S['relations'](month,b),tomb=S['stage'](b,y)=='墓')
            count['house']+=1
            if not i:
                count['day']+=1
                if j=='贵':
                    count['noble']+=1
                    if r['relation']=='生':
                        count['feed']+=1
                        count['empty_feed']+=int(r['empty'])
            if j=='贵' or r['tomb']:
                houses[k]=r
    return dict(seats=seats,controls=controls,count=count,houses=houses)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
