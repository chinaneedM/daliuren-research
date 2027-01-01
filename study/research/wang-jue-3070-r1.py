"""Bifa 78-80. Check forward and inverse lookups for two earth cycles."""
from pathlib import Path
import runpy
import json

S=runpy.run_path(str(Path(__file__).with_name('sheng-bai-3069-r1.py')))
E=S['E']
Z=S['Z']
J=S['Q']['HOMES']
SHIFT=S['shift']
GUI={'A':dict(丙='亥酉',壬='巳卯',乙='子申',辛='午寅',癸='巳卯'),
     'B':dict(丙='亥酉',壬='巳卯',乙='子申',辛='午寅',癸='卯巳'),
     'C':dict(丙='亥酉',壬='巳卯',乙='申子',辛='寅午',癸='巳卯')}
DAY='丙辰7 丙戌7 壬辰7 壬戌7 癸未9'.split()
NIGHT='乙未9 辛未9'.split()
TEXT='甲申7 甲寅7 丙申7 丙寅7 丙辰7 丙戌7 戊寅7 庚寅7 壬寅7 戊申7 庚申7 壬申7 壬辰7 壬戌7 乙未9 辛未9 癸未9 丁未9 己未9 己未3'.split()
DEST={'死':dict(木='午',火='酉',金='子',水='卯'),'旺':dict(木='卯',火='午',金='酉',水='子'),
      '绝':dict(木='申',火='亥',金='寅',水='巳')}


def inverse(stage,earth,own):
    table={**DEST[stage],'土':{'死':{'申':'卯','寅':'酉'},'旺':{'申':'子','寅':'午'},'绝':{'申':'巳','寅':'亥'}}[stage][earth]}
    result=[]
    for g in S['ST']:
        for b in Z[S['ST'].index(g)%2::2]:
            x,y=[table[E[v]] for v in (g+b if own else b+g)]
            d=(Z.index(x)-Z.index(J[g]))%12
            if SHIFT(b,d)==y:
                result.append(g+b+str((1-d)%12 or 12))
    return sorted(result)


def audit():
    rows=list(S['plates']())
    stats={}
    for earth in '申寅':
        stats[earth]={}
        for stage in DEST:
            data={}
            for own in (True,False):
                found={}
                for k,xy,void in rows:
                    bases=k[:2] if own else k[:2][::-1]
                    if all(S['stage'](u,v,earth)==stage for u,v in zip(bases,xy)):
                        found[k]=xy
                if sorted(found)!=inverse(stage,earth,own):
                    raise ValueError((stage,earth,own))
                data['own' if own else 'cross']=found
            stats[earth][stage]=data
    examples={}
    for k,xy,void in rows:
        if k not in TEXT:
            continue
        g,b=k[:2]
        gui={}
        if k in DAY+NIGHT:
            gui={n:table[g][int(k in NIGHT)] for n,table in GUI.items()}
        examples[k]=dict(tops=xy,void=void,role=S['relations'](xy[0],g),
                         stage={a:''.join(S['stage'](u,v,a) for u,v in zip(k[:2],xy)) for a in '申寅'},
                         noble=gui)
    return dict(stats=stats,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
