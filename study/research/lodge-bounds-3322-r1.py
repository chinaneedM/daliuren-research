"""Upper bounds for the lodge mnemonic with unknown monthly starts and optional holds."""
import json
import runpy
from pathlib import Path
from itertools import combinations

D=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
L=D['LODGES']
P=D['PALACE']


def optimize(want,starts,steps):
    # Maximize satisfied positives only. No penalty for unlisted dates.
    states={i:(0,'') for i in starts}
    for day in range(1,31):
        new={}
        for i,(score,trace) in states.items():
            cand=score+int((day,P[i]) in want),trace+L[i]
            for step in steps:
                j=(i+step)%28
                new[j]=max(new.get(j,(-1,'')),cand)
        states=new
    score,word=max(states.values())
    palaces=''.join(P[L.index(z)] for z in word)
    return dict(score=score,lodges=word,palaces=palaces,
                missed=[[d,p] for d,p in sorted(want) if palaces[d-1]!=p])


def audit():
    out={}
    for m,start in enumerate(D['START'],1):
        want={(d,z) for a,d,z in D['targets']() if a==m}
        pairs=[]
        for (d,p),(e,q) in combinations(sorted(want),2):
            distance=min((j-i)%28 for i,x in enumerate(P) if x==p
                         for j,y in enumerate(P) if y==q)
            if distance>e-d:
                pairs.append([d,p,e,q,distance])
        rows={}
        for key,starts,steps in [('given',[L.index(start)],[0,1]),
                                 ('free',range(28),[0,1]),('skip',range(28),[0,1,2])]:
            rows[key]=optimize(want,starts,steps)
        out[str(m)]=dict(n=len(want),pairs=pairs,**rows)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
