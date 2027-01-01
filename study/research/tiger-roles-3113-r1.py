"""Bifa 54. Separate lesson title, Tiger general, Yin animal and Shen home."""
from pathlib import Path
from itertools import product
import runpy
import json

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
H=runpy.run_path(str(Path(__file__).with_name('harm-four-3067-r1.py')))
T=A['T']
S=A['S']
Z=S['Z']


def audit():
    t=H['X']['tables']()
    out={}
    for k,xy,v in S['plates']():
        d=H['geometry'](k)
        word=d['mao']
        if not word:
            continue
        mark={}
        for i,h in enumerate('昼夜'):
            tiger=T['mount'](k,i,'A','白')[0]
            pos=xy+word
            mark[h]=dict(tiger=tiger,seat=S['shift'](tiger,int(k[2:])-1),
                     hit=''.join(str(j+1) for j,c in enumerate(pos) if c==tiger),
                     fourth=d['lessons'][3][0]==tiger,
                     count=sum(c in {tiger,'申','寅'} for c in pos))
        out[k]=dict(xy=xy,void=v,word=word,lessons=d['lessons'],hours=mark,
                    books={n:b[k] for n,b in t.items()},
                    soft=bool(S['ST'].index(k[0])%2))
    models={}
    # Test one fixed choice among the title and seven roles; multiple reasons on one role count once.
    targets={'辛未12':5,'己巳12':4,'己酉2':3,'癸未12':4}
    for h1,h2 in product('昼夜',repeat=2):
        cases={}
        for k,h in zip(targets,('昼',h1,'昼',h2)):
            r=out[k]
            word=''.join(x[0] for x in r['lessons'])+r['word']
            cases[k]='0'+''.join(str(i+1) for i,z in enumerate(word) if z in {'申','寅',r['hours'][h]['tiger']})
        best=[]
        for m in range(256):
            active=''.join(str(i) for i in range(8) if (m>>i)&1)
            if all(len(set(active)&set(cases[k]))==v for k,v in targets.items()):
                best.append(active)
        models[h1+h2]=dict(cases=cases,all_four=best)
    return dict(rows=out,models=models)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
