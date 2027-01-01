"""Separate the partner's element, the carrier's element and the elemental relation."""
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
    order='乙己癸丁辛'
    sub={'乙':'申酉','己':'寅卯','癸':'辰戌丑未','丁':'亥子','辛':'巳午'}
    colours=dict(zip(E,'青赤黄白黑'))
    mixed=dict(zip(ST[1::2],'碧紫绛栗绿'))
    out={}
    for a,b in zip(order,order[1:]+order[0]):
        x,y=phase(a),phase(b)
        p,q=phase(partner(a)),phase(partner(b))
        out[a]=dict(to=b,own=x,held=p,other=y,otherHeld=q,signs=sub[a],
                    whole=mixed[a],inner=colours[p],outerControl=turn(x,2)==y,
                    innerControl=turn(p,2)==q,shared=x==q)
    possible=[]
    for p in permutations(E):
        mapping=dict(zip(ST[1::2],p))
        if all(turn(mapping[a],2)==mapping[r['to']] for a,r in out.items()):
            possible.append(dict(mapping=mapping,fits=sum(mapping[a]==v['held'] for a,v in out.items())))
    return dict(rows=out,compatible=possible)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
