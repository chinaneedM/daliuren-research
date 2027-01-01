"""Bifa 47 and 48. Distinguish coincident seat, stem and house."""
from pathlib import Path
from collections import Counter
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
Z=S['Z']


def audit():
    result={}
    for profile,pairs in A['L']['PROFILES'].items():
        rows={}
        prison=Counter()
        conflict={}
        broad=Counter()
        spirits=Counter()
        for k,xy,void in S['plates']():
            g,b=k[:2]
            for i,h in enumerate('昼夜'):
                noble=pairs.split()[S['ST'].index(g)][i]
                seat=S['shift'](noble,int(k[2:])-1)
                at=('身' if noble==xy[0] else '')+('宅' if noble==xy[1] else '')
                if seat in '辰戌':
                    prison[at or '余']+=1
                    tag=('身' if g in '乙辛' else '')+('宅' if b in '辰戌' else '')
                    broad[tag or '余']+=1
                    if tag!=at:
                        conflict[k+h]=dict(tag=tag,seat=seat,noble=noble,xy=xy)
                rel=S['relations'](noble,g)
                if rel=='克':
                    spirits[at or '余']+=1
                if xy[0]!=noble:
                    continue
                code=g+h
                record=dict(j=int(k[2:]),noble=noble,seat=seat,relation=rel,stage=S['stage'](g,noble),
                            stage_alt=S['stage'](g,noble,'寅'))
                if rows.setdefault(code,record)!=record:
                    raise ValueError(k)
        result[profile]=dict(broad=dict(broad),conflict=conflict,prison=dict(prison),spirits=dict(spirits),rows=rows)
    observed={}
    for k,xy,void in S['plates']():
        if k in ('乙丑9','乙丑11','乙亥11','乙未11','乙卯9','乙卯11','戊戌4','庚戌10','丙辰6',
                 '乙丑5','辛未5','戊辰4','戊辰10','甲戌4','甲戌10'):
            p=A['noble'](k[0])
            observed[k]=dict(xy=xy,nobles=p,seats=A['R']['voids'](k,p)['seats'])
    result['observed']=observed
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
