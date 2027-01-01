"""Compare the labels after aligning either the anchor or the unordered pair."""
import json
from itertools import permutations

E='木火土金水'
ST='甲乙丙丁戊己庚辛壬癸'
Z='子丑寅卯辰巳午未申酉戌亥'


def turn(x,n):
    return E[(E.index(x)+n)%5]


def phase(g):
    return E[ST.index(g)//2]


def partner(g):
    return ST[(ST.index(g)+5)%10]


def audit():
    positive=dict(zip(E,'青赤黄白黑'))
    li=dict(zip(E,['绿','红','駵黄','碧','紫']))
    liuren=dict(zip(E,'碧紫绛栗绿'))
    out={}
    for i,x in enumerate(E):
        y=phase(partner(ST[2*i+1]))
        assert turn(y,2)==x
        pair=''.join(c for c in E if c in (x,y))
        other=next(g for g in E if {g,turn(g,2)}==set(pair))
        out[x]=dict(main=positive[x],spirit=ST[2*i+1],held=y,colour=liuren[x],
                    sameAnchor=li[x],pair=pair,ritualAnchor=other,samePair=li[other])
    tests={}
    for p in permutations(E):
        key=''.join(p)
        edges=sum(turn(p[i],2)==p[(i+2)%5] for i in range(5))
        words=sum(li[p[i]]==liuren[x] for i,x in enumerate(E))
        if edges==5:
            tests[key]=words
    return dict(rows=out,rotations=tests)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
