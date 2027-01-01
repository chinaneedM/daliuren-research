"""Bifa 56. Compare the stem tomb and the ten possible Wei-on-branch cases."""
from pathlib import Path
import runpy
import json

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
T=A['T']
Z=S['Z']


def audit():
    stem={}
    branch={}
    for k,xy,v in S['plates']():
        g=k[0]
        ding=S['shift'](k[1],3-S['ST'].index(g))
        signs=T['D']['A']['gods'](k,'未')
        if S['stage'](g,xy[0])=='墓':
            stem[k]=dict(xy=xy,ding=ding,void=v,natal=xy[0],
                         generals=T['D']['A']['gods'](k,xy[0]))
        if ding=='未' and xy[1]=='未':
            branch[k]=dict(xy=xy,generals=signs,tomb=S['stage'](g,'未')=='墓',
                           on_stem=xy[0]=='未')
    month={}
    for i in range(12):
        # Yueyan retreats from Xu; Tianmu follows the seasonal quarters.
        y=S['shift']('戌',-i)
        eye='辰未戌丑'[i//3]
        f='戌巳午未申酉辰亥子丑寅卯'[i]
        big='戌酉申未午巳辰卯?丑子亥'[i]
        month[str(i+1)]=dict(yan=y,eye=eye,fei=f,big=big,same=y==eye==f==big)
    return dict(stem=stem,branch=branch,month=month)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
