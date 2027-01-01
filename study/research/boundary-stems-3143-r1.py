"""Compare re-lookup, signed continuous motion, and adjacent-only extension."""
from pathlib import Path
import json
import runpy

M=runpy.run_path(str(Path(__file__).with_name('triple-progression-3142-r1.py')))
Z=M['Z']
ST=M['ST']


def paths(g,w):
    fixed=M['wu'](g,w)
    running=fixed[0]
    steps=[]
    for a,b in zip(w,w[1:]):
        d=(Z.index(b)-Z.index(a))%12
        if d==6:
            return dict(fixed=fixed,continuous=None,adjacent=fixed)
        step=d-12 if d>6 else d
        steps.append(step)
        running+=ST[(ST.index(running[-1])+step)%10]
    return dict(fixed=fixed,continuous=running,
                adjacent=running if steps in ([1,1],[-1,-1]) else fixed)


def audit():
    result={}
    for n,t in M['L']['X']['tables']().items():
        data={}
        covered=ties=0
        for k,w in t.items():
            if M['L']['X']['D']['kind'](w)!='三支':
                continue
            p=paths(k[0],w)
            covered+=1
            ties+=int(p['continuous'] is None)
            if any(M['classify'](s) for s in p.values() if s):
                data[k]=dict(word=w,**p)
        result[n]=dict(cases=data,eligible=covered,ambiguous=ties)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
