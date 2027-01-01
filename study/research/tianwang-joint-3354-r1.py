"""Two cycle counts for hour and initial attacking the day. Coverage recorded separately."""
from collections import Counter
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)


def plate(name,j,h):
    return name+str(1+(Z.index(h)-Z.index(j))%12)


def guest(j):
    return move(j,5 if Z.index(j)%2 else -3)


def audit():
    counts={n:Counter() for n in 'KTDFSY'}
    by={n:{a:Counter() for a in '甲乙丙丁戊己庚辛壬癸'} for n in counts}
    diff={}
    rescue_changes={}
    overlap={n:Counter() for n in counts}
    tiers={n:{a:Counter() for a in ['season','earth']} for n in counts}
    for k,b,u,x,t in entries():
        all_hours=[h for h in Z if r(h,k[0])=='克']
        stamps={}
        for n,w in t.items():
            if not known(w):
                counts[n]['notFull']+=1
            if w[0] not in Z:
                counts[n]['noFirst']+=1
                continue
            if r(w[0],k[0])!='克':
                stamps[n]=''
                continue
            stamps[n]=w[0]
            for bucket in [counts[n],by[n][k[0]]]:
                bucket['daysPlates']+=1
                for h in all_hours:
                    j=move(h,1-int(k[2:]))
                    assert plate(k[:2],j,h)==k
                    if bucket is counts[n]:
                        m=(-Z.index(j)-1)%12+1
                        for method in tiers[n]:
                            lord='戊' if method=='earth' and m%3==0 else '甲丙庚壬'[(m-1)//3]
                            state={'克':'死','受克':'囚','生':'相','受生':'休','同':'旺'}
                            x=state[r(lord,w[0])]
                            assert x==state[r(lord,h)]
                            tiers[n][method][x+state[r(lord,k[0])]]+=1
                            if x in '旺相' and known(w) and r(w[2],w[0])=='克':
                                overlap[n][method]+=1
                    bucket['both']+=1
                    bucket['equal']+=int(h==w[0])
                    bucket['sameGeneral']+=int(j==w[0])
                    if known(w):
                        last=r(w[2],w[0])=='克'
                        mid=r(w[1],w[0])=='克'
                        bucket['last']+=int(last)
                        bucket['mid']+=int(mid)
                        bucket['either']+=int(last or mid)
                    else:
                        bucket['noRescueCheck']+=1
        checks={n:r(w[2],w[0])=='克' for n,w in t.items()
                if known(w) and stamps.get(n)}
        if len(set(checks.values()))>1:
            rescue_changes[k]=dict(triples={n:t[n] for n in checks},checks=checks,hours=''.join(all_hours))
        if len(set(stamps.values()))>1:
            diff[k]=dict(readings=stamps,hours=''.join(all_hours),changesClass='' in stamps.values())
    return dict(counts=counts,byStem=by,differences=diff,rescue=rescue_changes,tiers=tiers,overlap=overlap)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
