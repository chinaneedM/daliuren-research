"""Bifa 34. Distinguish 申加己 and 申加巳, then exhaust the three generating edges."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

rel=S['relations']


def audit():
    books=L['X']['tables']()
    cases=E['probe'](['己巳10','己巳12']+['乙'+b+'6' for b in '丑卯巳未酉亥'])
    result={}
    for n,t in books.items():
        out={}
        for k,w in t.items():
            if L['X']['D']['kind'](w)!='三支':
                continue
            g=k[0]
            a,b,c=w
            if rel(g,a)==rel(a,b)==rel(b,c)=='生':
                out[k]=dict(word=w,mask=E['flags'](k,w)['mask'],toStem=rel(c,g),
                            counter=rel(a,c),reverse=rel(c,a))
        result[n]=out
    # Do not impose a transmission pattern when checking the converse.
    from itertools import product
    equal=[]
    for g,a,b,c in product('甲丙戊庚壬',repeat=4):
        left=rel(g,a)==rel(a,b)==rel(b,c)=='生'
        right=rel(a,b)==rel(b,c)=='生' and rel(c,g)=='克'
        if left!=right:
            raise ValueError((g,a,b,c))
        if left:
            equal.append(g+a+b+c)
    contrast={k:{n:t[k] for n,t in books.items()} for k in ('乙丑5','乙酉5','戊戌10')}
    return dict(cases=cases,books=result,cycles=equal,contrast=contrast)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
