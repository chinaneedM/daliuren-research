"""Return to the six input variants of 2717. Preserve the chart layer separately."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

CASES=['辛亥未亥卯','辛亥未卯亥','乙亥丑戌未','丙申子申辰','丙申子辰申','辛未卯亥未']


def audit():
    books=L['X']['tables']()
    out={}
    keys=[]
    for case in CASES:
        day,w=case[:2],case[2:]
        k=day+str(1+(Z.index(w[0])-Z.index(w[1]))%12)
        hits={n:[u for u in t if u.startswith(day) and t[u]==w] for n,t in books.items()}
        out[case]=dict(implied=k,hits=hits)
        keys.append(k)
    cases=E['probe'](keys+['壬戌5','丁丑9','丁酉9','丁巳9'])
    for k,r in cases.items():
        r['path']=L['Q']['analyze'](k)
    return dict(rows=out,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
