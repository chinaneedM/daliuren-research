"""Compute partner equivalence by involutions, then exhaust all 220 three-sign sets."""
from itertools import combinations
from pathlib import Path
import json
import runpy

M=runpy.run_path(str(Path(__file__).with_name('trine-conflicts-3299-r1.py')))
Z=M['Z']


def lookup(pairs):
    return {x:y for s in pairs.split() for x,y in (s,s[::-1])}


H=lookup('子丑 寅亥 卯戌 辰酉 巳申 午未')
P=lookup('午卯 辰丑 酉子 戌未 亥寅 申巳')


def audit():
    same={}
    distribution={}
    for group in combinations(Z,3):
        w=''.join(group)
        diff=''.join(x for x in Z if (H[x] in w)!=(P[x] in w))
        distribution[len(diff)]=distribution.get(len(diff),0)+1
        if not diff:
            same[w]=dict(trine=any(set(g)==set(w) for g in M['TRINES']),
                         fixed=''.join(x for x in w if P[H[x]]==x))
    actual={}
    allrows=M['audit']()['samples']
    for n in 'KTDFSY':
        hits={}
        for k,items in allrows.items():
            for w,v in items.items():
                if n not in v['tables']:
                    continue
                for pos,x in zip('干支',v['tops']):
                    assert (H[x] in w)==(P[x] in w)
                    if H[x] in w:
                        hits.setdefault(k,[]).append([pos,x,H[x],P[x],w.index(H[x])+1,w.index(P[x])+1])
        actual[n]=hits
    return dict(partners={x:[H[x],P[x],P[H[x]]] for x in Z},equal=same,
                distribution={str(k):v for k,v in distribution.items()},actual=actual)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
