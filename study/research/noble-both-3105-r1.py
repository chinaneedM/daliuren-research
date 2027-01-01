"""Bifa 49 and 50. For both noble branches compare earth seats, birds, tigers and voids."""
from pathlib import Path
from collections import Counter
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
T=A['T']


def audit():
    opposed={}
    double={}
    red={}
    bird_noon=Counter()
    years={}
    counts=Counter()
    tiger=Counter()
    for k,xy,v in S['plates']():
        if k[2:]=='1' and (k[0] in '戊己' or k[1] in '辰戌丑未'):
            years[k[:2]]='忌支' if k[1] in '申酉' else '干支' if k[0] in '戊己' and k[1] in '辰戌丑未' else '仅干' if k[0] in '戊己' else '仅支'
        pair=A['noble'](k[0])
        r=A['R']['voids'](k,pair)
        below=r['seats']
        if all(S['relations'](b,p)=='克' for b,p in zip(below,pair)):
            opposed[k[0]+k[2:]]=pair+below
        state=r['mask']
        counts[state]+=1
        if '0' not in state:
            double[k]=r
        for i,h in enumerate('昼夜'):
            white=T['mount'](k,i,'A','白')[0]
            if white=='丑' or S['shift'](white,int(k[2:])-1)=='丑':
                tiger[('乘' if white=='丑' else '')+('临' if S['shift'](white,int(k[2:])-1)=='丑' else '')]+=1
            bird=T['mount'](k,i,'A','朱')[0]
            if S['shift'](bird,int(k[2:])-1)=='午':
                bird_noon[bird]+=1
            if S['relations'](bird,pair[i])=='克':
                red[k[0]+k[2:]+h]=dict(noble=pair[i],bird=bird,seat=below[i],stem=pair[i]==xy[0])
    return dict(bird_noon=dict(bird_noon),years=years,opposed=opposed,red=red,tiger=dict(tiger),counts=dict(counts),double=double)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
