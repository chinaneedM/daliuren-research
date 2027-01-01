"""Three constructions of 六害 and the directed phase test."""
import json
from collections import Counter

Z='子丑寅卯辰巳午未申酉戌亥'
E='木火土金水'
P=dict(zip(Z,'水土木木土火火土金金土水'))
H=dict(zip(Z,'丑子亥戌酉申未午巳辰卯寅'))


def opposite(a):
    return Z[(Z.index(a)+6)%12]


def audit():
    pairs=['戌酉','亥申','子未','丑午','寅巳','卯辰']
    direct={a:b for w in pairs for a,b in (w,w[::-1])}
    out={}
    for a,b in direct.items():
        c=opposite(a)
        d=H[a]
        assert H[c]==b==opposite(d)==Z[(7-Z.index(a))%12]
        gap=(E.index(P[b])-E.index(P[a]))%5
        out[a]=dict(harm=b,opposite=c,partner=d,phases=P[a]+P[b],
                    relation=['同','生','克','受克','受生'][gap])
    return dict(rows=out,distribution=dict(Counter(v['relation'] for v in out.values())),
                control=[a+b for a in Z for b in Z if
                         (E.index(P[b])-E.index(P[a]))%5==2 and b!=direct[a]])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
