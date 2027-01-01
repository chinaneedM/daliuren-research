"""Bifa 28. Distinguish the branch, its rider, and the stem lodge."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
LIST='甲辰申 甲戌申 乙丑酉 乙未酉 丙申亥 丁酉子 戊子寅 己亥卯 庚寅巳 辛卯午'.split()


def audit():
    danger={}
    hurry={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        if r(g,b)!='克':
            continue
        home=S['shift'](x,int(k[2:])-1)
        if r(y,g)=='克':
            danger[k]=dict(xy=xy,listed=k[:2]+y in LIST,mask=E['flags'](k,y)['mask'],
                           branchToTop=r(b,y),clash=S['shift'](b,6)==y)
        if b==x:
            hurry[k]=dict(xy=xy,home=home,tomb=S['stage'](g,x)=='墓',
                          hurts=r(x,home)=='克',mask=E['flags'](k,x)['mask'])
    empty=E['probe'](['丙子9'])
    return dict(danger=danger,hurry=hurry,empty=empty)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
