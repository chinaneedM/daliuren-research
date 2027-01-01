"""Bifa 34. Exact positions and two readings of the relationship of an earth general."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

D=E['T']['D']
HOME=dict(zip('贵蛇朱六勾青空白常玄阴后','丑巳午卯辰寅戌申未亥酉子'))
decan=runpy.run_path(str(Path(__file__).with_name('triple-progression-3142-r1.py')))['decan']


def audit():
    t=L['X']['tables']()
    cases=E['probe'](['癸亥4','癸卯6','壬寅3','壬子3','丙申10','庚辰4','戊午4']+
                     ['戊'+x+'1' for x in '子寅辰午申戌'])
    gold={}
    for k,xy,v in S['plates']():
        if k in cases:
            w=t['S'][k]
            cases[k].update(stems=decan(k,w),homes=[''.join(HOME[a] for a in y)
                             for y in D['A']['gods'](k,w)])
        if k[0]!='癸':
            continue
        for n,b in t.items():
            if set(b[k])!=set('巳酉丑'):
                continue
            a=gold.setdefault(k,dict(xy=xy,books={},profiles={}))
            a['books'][n]=b[k]
            a['profiles']={p:D['A']['gods'](k,'巳丑酉',p) for p in L['PROFILES']}
            a['allWords']={name:book[k] for name,book in t.items()}
            a['voids']={name:E['flags'](k,w)['mask'] for name,w in a['books'].items()}
            a['earth']=[''.join(S['relations'](HOME[g],x) for x in '辛癸' for g in seq)
                        for seq in a['profiles']['A']]
    return dict(cases=cases,gold=gold)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
