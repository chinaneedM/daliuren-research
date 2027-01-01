"""Bifa 96. Identify the day/night order per stem without choosing a profile first."""
from itertools import product
import json
import runpy
from pathlib import Path

D=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))
L=D['P']['W']['L']
S=D['S']
Z=S['Z']
ST=S['ST']
# tuple of ten-day block, stems, day or night. Omitted items are not negatives.
CONSTRAINTS=[(2,'辛',0),(2,'甲戊庚',1),(3,'壬癸',0),(4,'辛',1),(5,'甲戊庚乙己',0)]
PAIRS=L['PROFILES']['A'].split()


def violations(order,subset=CONSTRAINTS):
    failed=[]
    for block,gs,night in subset:
        for g in gs:
            gap='戌亥 申酉 午未 辰巳 寅卯 子丑'.split()[block]
            if order[ST.index(g)][night] not in gap:
                failed.append(str(block)+g+'昼夜'[night])
    return failed


def dragon_check(order,g,j,h):
    noble=order[ST.index(g)][h]
    seat=S['shift'](noble,j-1)
    return S['shift'](noble,5 if seat in '亥子丑寅卯辰' else -5)=='寅'


def audit():
    survivors=[]
    both=[]
    for order in product(*[(s,s[::-1]) for s in PAIRS]):
        if not violations(order):
            survivors.append(' '.join(order))
            if dragon_check(order,'丙',4,1) and dragon_check(order,'丁',6,1):
                both.append(' '.join(order))
    sensitivity={}
    for absent in ((),(0,1),(0,1,2),(4,)):
        conditions=[c for i,c in enumerate(CONSTRAINTS) if i not in absent]
        count=sum(not violations(order,conditions) and dragon_check(order,'丙',4,1)
                  and dragon_check(order,'丁',6,1)
                  for order in product(*[(s,s[::-1]) for s in PAIRS]))
        sensitivity[str(absent)]=count
    rows={}
    for k,xy,v in S['plates']():
        if k[2:]!='1':
            continue
        g,b=k[:2]
        rows[k[:2]]=dict(void=v,lu=D['LU'][g] in v,de=D['DE'][g] in v,
                         noble={p:''.join(h for h,c in zip('昼夜',order.split()[ST.index(g)]) if c in v)
                                for p,order in L['PROFILES'].items()})
    return dict(sensitivity=sensitivity,survivors=survivors,both=both,rows=rows,
                mismatch={p:violations(order.split()) for p,order in L['PROFILES'].items()})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
