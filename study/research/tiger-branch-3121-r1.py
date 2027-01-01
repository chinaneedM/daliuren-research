"""Bifa 62. Keep subject of tomb, subject of attack and hour apart."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
T=E['T']


def scan(earth='申'):
    rows={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        y=xy[1]
        for i,j in enumerate(T['D']['A']['gods'](k,y)):
            if j not in '蛇白':
                continue
            s=S['stage'](g,y,earth)=='墓'
            z=S['stage'](b,y,earth)=='墓'
            a=S['relations'](y,b)=='克'
            rows[k+'昼夜'[i]]=dict(top=y,general=j,stem=s,branch=z,attack=a,door=s and b in '卯酉',
                               month_possible=((b in '卯辰巳午未申')==(i==0)))
    return rows


def audit():
    out={}
    for earth in ['申','寅']:
        rows=scan(earth)
        counts={}
        for generals in ('蛇','白','蛇白'):
            for mode in ('stem','branch','either','attack','door'):
                keys=[k for k,r in rows.items() if r['general'] in generals and
                      ((r['stem'] or r['branch']) if mode=='either' else r[mode])]
                counts[generals+'_'+mode]=dict(slots=len(keys),charts=len(set(k[:-1] for k in keys)),
                  days=len(set(k[:2] for k in keys)),attacks=sum(rows[k]['attack'] for k in keys),
                  no_month=sum(not rows[k]['month_possible'] for k in keys))
        out[earth]=dict(rows=rows,counts=counts)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
