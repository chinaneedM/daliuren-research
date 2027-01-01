"""Bifa 46. Invert the whole-day condition without assuming contiguous daylight."""
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
Z=A['S']['Z']
ST=A['S']['ST']
FORWARD='亥子丑寅卯辰'
DAY='卯辰巳午未申'


def seats(pair,m):
    return [''.join(Z[(Z.index(g)+i-Z.index(m))%12] for i in range(12)) for g in pair]


def schedule(pair,m,day=DAY,forward=FORWARD):
    rows=seats(pair,m)
    selected=''.join(rows[0 if t in day else 1][i] for i,t in enumerate(Z))
    return dict(seats=selected,signs=''.join('顺' if s in forward else '逆' for s in selected))


def infer(pair,m,forward=FORWARD):
    rows=seats(pair,m)
    results=[]
    for mask in range(4096):
        if all(rows[(mask>>i)&1][i] in forward for i in range(12)):
            results.append(''.join(z for i,z in enumerate(Z) if not (mask>>i)&1))
    return results


def audit():
    orders={}
    for name,pairs in A['L']['PROFILES'].items():
        d={}
        for g,pair in zip(ST,pairs.split()):
            for m in Z:
                r=schedule(pair,m)
                if len(set(r['signs']))==1:
                    d[g+m]=r
        orders[name]=d
    crossed={}
    for g in ST:
        pair=A['noble'](g)
        crossed[g]={}
        for j in range(1,13):
            day,night=[Z[(Z.index(x)+j-1)%12] for x in pair]
            if day not in DAY and night in DAY:
                crossed[g][str(j)]=day+night
    sensitivity={}
    for i in range(12):
        fw=(Z+Z)[i:i+6]
        day,=infer('丑未','巳',fw)
        sensitivity[fw]=dict(day=day,example='酉' not in day and '卯' in day)
    rows={p:infer(p,'巳') for p in ['丑未','未丑','子申','亥酉','午寅','巳卯']}
    near={day:schedule('丑未','巳',day) for day in ('卯辰巳午未申','辰巳午未申','卯辰巳午未申酉')}
    void={}
    for k,xy,v in A['S']['plates']():
        if k[0] in '甲戊庚' and k[2:]=='1':
            void[k[:2]]=''.join(c for c in '丑未' if c in v)
    return dict(orders=orders,crossed=crossed,choices=rows,sensitivity=sensitivity,near=near,void=void)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
