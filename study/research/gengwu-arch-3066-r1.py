"""Compare named transmission positions, with and without projection to earth."""
from pathlib import Path
from itertools import combinations
import json
import runpy

F=runpy.run_path(str(Path(__file__).with_name('gengwu-fire-3065-r1.py')))
shift=F['shift']


def arches(s,center):
    flank={shift(center,-1),shift(center,1)}
    return ['初中末'[i]+'初中末'[j] for i,j in combinations(range(3),2)
            if {s[i],s[j]}==flank]


def audit():
    cases={}
    for k,r in F['audit']()['rows'].items():
        d=r['delta']
        variants={}
        for s in r['variants']:
            seats=''.join(shift(x,-d) for x in s)
            variants[s]=dict(seats=seats,earth=arches(seats,'未'),heaven=arches(s,'未'),
                             alternate=arches(seats,'丑'))
        cases[k]=dict(tops=r['lessons'][0][0]+r['lessons'][2][0],
                      by_book=r['readings'],variants=variants)
    return cases


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
