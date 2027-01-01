"""Bifa 23–24. A citation in the order of a metal triad versus an ordered walk."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

CASES='癸酉5 癸酉9 丁亥3 丁亥11 庚辰3 丁卯9 己卯9 甲申11 甲午11 己巳12'.split()


def audit():
    keys=['癸酉'+str(j) for j in range(1,13)]
    rows={}
    for n,t in L['X']['tables']().items():
        rows[n]={k:t[k] for k in keys}
    fits={}
    for w in ['巳酉丑','巳丑酉','酉丑巳','酉未巳','酉亥丑']:
        a,b,c=w
        d=(Z.index(b)-Z.index(a))%12
        if S['shift'](b,d)!=c:
            raise ValueError(w)
        k=('癸酉' if '巳' in w and '丑' in w else '丁亥')+str((-d)%12+1)
        xy=L['tops'](k)
        fits[w]=dict(k=k,xy=xy,first=''.join(q for q,v in zip('干支',xy) if v==a),
                     last=''.join(q for q,v in zip('干支',xy) if v==c))
    return dict(gui=rows,fits=fits,cases=E['probe'](CASES))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
