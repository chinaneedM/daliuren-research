"""Bifa 37. Keep symbols, direction, first/last voids, and the two uppers apart."""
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
    result={n:{} for n in books}
    petition={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        if rel(g,y)=='克' and rel(y,x)=='生' and rel(x,g)=='克':
            petition[k]=xy
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支' or rel(w[-1],w[0])!='生':
                continue
            result[n][k]=dict(word=w,xy=xy,kind=rel(w[0],g),last=rel(w[-1],g),
                              mask=E['flags'](k,w)['mask'],toUpper=rel(w[0],x),
                              through=rel(w[2],w[1])=='生' and rel(w[1],w[0])=='生')
    contrast={}
    for k in ('甲午3','甲辰3','庚午3','庚辰3','甲寅3','庚寅3'):
        contrast[k]=dict(path=L['Q']['analyze'](k),words={n:b[k] for n,b in books.items()})
    return dict(petition=petition,books=result,contrast=contrast)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
