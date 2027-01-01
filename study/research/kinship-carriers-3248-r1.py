"""Predict held-out carrier sets from a pattern, not the household role strings."""
import json
from pathlib import Path
import runpy

K=runpy.run_path(str(Path(__file__).with_name('kinship-matrix-3247-r1.py')))
G,Z,E=K['G'],K['Z'],K['E']
matrix=K['audit']()


def element(g):
    return E[G.index(g)//2]



def audit():
    # Base branch stem. Four seasonal starts receive the next element's yang stem.
    # Four endings receive the prior and tomb elements' yin stems.
    main='癸己甲乙戊丙丁己庚辛戊壬'
    pairs='甲丙庚壬'
    expected={}
    for j,x in enumerate(Z):
        s=main[j]
        if j%3==2:
            s+=pairs[(j//3+1)%4]
        if j%3==1:
            s+=main[(j-1)%12]+pairs[(j//3+2)%4].translate(str.maketrans('甲丙庚壬','乙丁辛癸'))
        expected[x]=s
    results={}
    for a,rows in matrix.items():
        diff={}
        for x,v in rows.items():
            seq=set(v['roles'])
            other=[set(b[x]['roles']) for g,b in matrix.items() if g!=a]
            vote={g for g in G if sum(g in z for z in other)>=3}
            assert vote==set(expected[x])
            if seq!=vote:
                diff[x]=dict(missing=''.join(sorted(vote-seq)),extra=''.join(sorted(seq-vote)))
        results[a]=diff
    groups=['兄姐 兄 弟 妹 伯之兄弟 叔之兄弟','男 子 女 兄之男女 弟之男女 姐妹之男女',
            '妻 继妻 妾 婢妾','祖 祖母 祖姑 伯祖 叔祖','父 母 伯 叔 姑 小姑']
    ref={name:i for i,group in enumerate(groups) for name in group.split()}
    branches='水土木木土火火土金金土水'
    counts={}
    for a,rows in matrix.items():
        cells=[]
        for x,v in rows.items():
            for g,name in v['roles'].items():
                want=E[(E.index(element(a[0]))+ref[name])%5]
                cells.append(dict(cell=x+g,role=name,expected=want,
                                  stem=element(g)==want,branch=branches[Z.index(x)]==want))
        counts[a]=cells
    return dict(expected=expected,discrepancies=results,cells=counts)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
