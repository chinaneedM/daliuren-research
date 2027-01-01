"""Bifa 35. Read exact seats, separate mounted warrior from a void or a void seat."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

CASES={'乙亥':'酉亥','丙子':'申子','己巳':'亥酉','辛丑':'巳申','庚午':'戌酉','庚子':'辰子',
       '辛亥':'卯戌','甲子':'戌子','己酉':'卯酉','辛丑另':'亥丑'}


def audit():
    books=L['X']['tables']()
    cases={}
    for day,(x,u) in CASES.items():
        k=day[:2]+str(1+(Z.index(u)-Z.index(x))%12)
        row=E['row'](k,'',x)
        row.pop('xy')
        row.update(path=L['Q']['analyze'](k),words={n:t[k] for n,t in books.items()},
                   profiles={p:E['T']['D']['A']['gods'](k,x,p) for p in L['PROFILES']})
        cases[k]=row
    matches={n:{} for n in books}
    extras={n:{} for n in books}
    for k,xy,v in S['plates']():
        for n,b in books.items():
            if b[k][0] not in Z:
                continue
            x=b[k][0]
            for h,a in zip('昼夜',E['T']['D']['A']['gods'](k,x)):
                if a=='玄':
                    u=E['flags'](k,x)
                    pool=matches if L['X']['D']['kind'](b[k])=='三支' else extras
                    pool[n][k+h]=dict(x=x,mask=u['mask'],on_branch=x==xy[1],
                                         kind=S['relations'](x,k[0]))
    return dict(cases=cases,matches=matches,first_only=extras)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
