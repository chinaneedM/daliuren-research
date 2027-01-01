"""Find inclusion-minimal incompatible sets of example readings in finite lodge models."""
from pathlib import Path
from itertools import combinations
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
PAL=dict(zip(P['LODGES'],P['PALACE']))
# A single lodge is stricter than a palace. Last two alternatives are conditional.
TESTS={'氐':(9,3,'氐'),'秋':(9,3,'卯'),'春':(3,15,'卯'),'柳':(1,14,'柳'),
       '元':(1,14,'午'),'夏':(6,2,'午'),'杜':(9,14,'戌'),'朔':(2,1,'戌'),
       '甲':(1,12,'卯'),'乙':(1,21,'卯'),'丙':(1,22,'卯'),
       '仲':(4,27,'子卯午酉'),'季':(4,27,'酉午'),'子':(4,27,'子')}


def score(hold,skip):
    order=P['LODGES'].replace('娄','') if skip else P['LODGES']
    walk=''.join(z*(1+(z in hold)) for z in order)*3
    hit=''
    obs={}
    for tag,(m,d,allowed) in TESTS.items():
        z=walk[walk.index(P['START'][m-1])+d-1]
        obs[tag]=z+PAL[z]
        if z in allowed or PAL[z] in allowed:
            hit+=tag
    return dict(hold=hold,skip=skip,hit=hit,obs=obs)


def conflicts(models,keys):
    out=[]
    for i in range(1,len(keys)+1):
        for group in combinations(keys,i):
            s=set(group)
            if not any(set(a)<=s for a in out) and not any(s<=set(m['hit']) for m in models):
                out.append(''.join(group))
    return out


def audit():
    models=[score(''.join(h),s) for s in [False,True] for n in range(7)
            for h in combinations(P['HOLD'],n)]
    groups={}
    for key,part in [('28',models[:64]),('27',models[64:]),('all',models)]:
        stat={tag:sum(tag in x['hit'] for x in part) for tag in TESTS}
        cases={}
        for prefix in ['氐春柳夏杜朔','秋春元夏杜朔']:
            for variant in '甲乙丙':
                keys=prefix+variant
                cases[keys]=conflicts(part,keys)
        via={}
        for extra in ['','仲','季','子']:
            keys='秋春元夏杜朔'+extra
            via[keys]=[str(len(P['LODGES'])-x['skip'])+'/'+x['hold'] for x in part
                       if set(keys)<=set(x['hit'])]
        joint={}
        for variant in '甲乙丙':
            for extra in ['仲','季','子']:
                keys='秋春元夏杜朔'+variant+extra
                joint[keys]=conflicts(part,keys)
        groups[key]=dict(counts=stat,conflicts=cases,core=via,joint=joint)
    return dict(tests={k:list(v) for k,v in TESTS.items()},groups=groups,models=models)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
