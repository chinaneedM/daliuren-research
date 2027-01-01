"""Five-phase defence is an identity conditional on the textbook's two directed cycles."""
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
    source=dict(zip('土金水木火','金水木火土'))
    rows={}
    for x in E:
        attacker=turn(x,-2)
        child=source[x]
        rows[x]=dict(attacker=attacker,child=child,canBlock=turn(child,2)==attacker,
                     held=phase(partner(ST[2*E.index(x)+1])),
                     childEqualsHeld=child==phase(partner(ST[2*E.index(x)+1])))
    hist={}
    exact=[]
    for p in permutations(E):
        kill=dict(zip(E,p))
        good=sum(kill[source[x]]==a for a,x in kill.items())
        hist[str(good)]=hist.get(str(good),0)+1
        if good==5:
            exact.append(kill)
    domain=[]
    for n in range(3,14):
        for d in range(1,n):
            ok=all((i+1+d)%n==(i-d)%n for i in range(n))
            assert ok==((1+2*d)%n==0)
            if ok:
                domain.append([n,d])
    return dict(rows=rows,controls=hist,exact=exact,cyclic=domain)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
