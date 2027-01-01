"""Bifa 100. Separate the general on the stem from the actual final transmission."""
from pathlib import Path
import json
import runpy

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))
L=T['L']
R=T['R']
S=T['S']


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        cases={}
        pairs={}
        for k,xy,v in S['plates']():
            g=k[0]
            s=t[k]
            valid=L['X']['D']['kind'](s)=='三支'
            if g=='丙' and xy[0]=='亥':
                cases[k]=dict(xy=xy,s=s,at_stem={p:T['D']['A']['gods'](k,xy[0],p) for p in L['PROFILES']})
            if g!='癸':
                continue
            if xy[0] in '辰戌':
                label=1 if xy[0]=='辰' else 0
                r=dict(xy=xy,s=s,void=v,layer=L['Q']['analyze'](k)['eligible'],
                       at_stem={p:T['D']['A']['gods'](k,xy[0],p)[label] for p in L['PROFILES']})
                if valid:
                    r.update(mask=R['voids'](k,s)['mask'],generals={
                        p:T['D']['A']['gods'](k,s,p)[label] for p in L['PROFILES']})
                cases[k]=r
            if valid and s[0] in '辰戌' and R['F']['opposite'](s[0])==s[-1]:
                pairs[k]=dict(s=s,xy=xy,at_start=xy[0]==s[0],generals=T['D']['A']['gods'](k,s))
        out[n]=dict(cases=cases,pairs=pairs)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
