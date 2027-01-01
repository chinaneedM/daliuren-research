"""Bifa 43. Test Jia and Yi alternatives and separate active from unplaced nobles."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']



def audit():
    keys=[k for k,xy,v in S['plates']() if (k[0]=='甲' and k[2:]=='8')
          or k in ('甲申2','乙酉8')]
    cases=E['probe'](keys)
    t=L['X']['tables']()
    wood={}
    for k,xy,v in S['plates']():
        if k in cases:
            cases[k]['nobles']=E['T']['D']['A']['gods'](k,'丑未子申')
            cases[k]['seats']=''.join(S['shift'](a,int(k[2:])-1) for a in '丑未子申')
        if k[0]=='己':
            hits={n:r[k] for n,r in t.items() if set(r[k])==set('亥卯未')}
            if hits:
                wood[k]=dict(words=hits,seat=S['shift']('卯',int(k[2:])-1))
    return dict(cases=cases,wood=wood)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
