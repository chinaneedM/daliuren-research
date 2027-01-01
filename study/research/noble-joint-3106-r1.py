"""Solve for the forward seats and the 20 nobles together, without a preset arc."""
from pathlib import Path
from itertools import product
from collections import Counter
from math import prod
import json
import runpy

N=runpy.run_path(str(Path(__file__).with_name('noble-inverse-3099-r1.py')))
Z=N['Z']
J=N['J']
ST=N['ST']
SLOTS=[g+h for g in ST for h in '昼夜']


def facts(label):
    s=label.lstrip('0123456789')
    if len(s)==4:
        return [(g,None,True) for g in s[2:]]
    p,b,j=s[2:]
    rows=[]
    for sign,arrow in ((1,'顺'),(-1,'逆')):
        g=Z[(Z.index(p)-sign*J.index(j))%12]
        if b in '顺逆':
            if b==arrow:
                rows.append((g,None,True))
        else:
            seat=Z[(Z.index(b)-sign*J.index(j))%12]
            rows.append((g,seat,sign==1))
    return rows


def solve(fwd,obs):
    pool=dict.fromkeys(SLOTS,set(Z))
    for k,conditions in obs.items():
        slot=k.lstrip('0123456789')[:2]
        allowed={g for g,b,h in conditions if b is None or (b in fwd)==h}
        pool[slot]=pool[slot]&allowed
        if not pool[slot]:
            return None
    return {k:''.join(z for z in Z if z in v) for k,v in pool.items()}


def schedule(pair,fwd):
    # At each hour compare Si and Hai month generals simultaneously.
    day=[]
    for t in range(12):
        options=[i for i,g in enumerate(pair)
                 if Z[(t+Z.index(g)-5)%12] in fwd and Z[(t+Z.index(g)-11)%12] not in fwd]
        if not options:
            return None
        day.append(options)
    return [''.join(t for t,i in zip(Z,choice) if i==0) for choice in product(*day)]


def audit():
    records={k:facts(k) for group in N['GROUPS'].values() for k in group.split()}
    accepted={}
    drop=Counter()
    for m in range(1,4095):
        fwd=''.join(z for i,z in enumerate(Z) if (m>>i)&1)
        # A schedule that fails more than one slot cannot be recovered by dropping one observation.
        supports={k:[] for k in SLOTS}
        possible=dict.fromkeys(SLOTS,set(Z))
        failed=set()
        for k,terms in records.items():
            slot=k.lstrip('0123456789')[:2]
            options={g for g,b,h in terms if b is None or (b in fwd)==h}
            supports[slot].append((k,options))
            possible[slot]=possible[slot]&options
            if not possible[slot]:
                failed.add(slot)
                if len(failed)>1:
                    break
        if len(failed)>1:
            continue
        for slot in failed or SLOTS:
            factor=prod(len(v) for s,v in possible.items() if s!=slot)
            for k,_ in supports[slot]:
                rest=set(Z).intersection(*(v for name,v in supports[slot] if k!=name))
                drop[k]+=factor*len(rest)
        ans=solve(fwd,records)
        if ans is None:
            continue
        reg={}
        for g in '甲戊庚':
            reg[g]={d+n:schedule(d+n,fwd) for d,n in product(ans[g+'昼'],ans[g+'夜'])}
        common=set.intersection(*(set(day for arr in table.values() for day in arr or []) for table in reg.values()))
        accepted[fwd]=dict(nobles=ans,days=sorted(common),
                           example=sorted(s for s in common if '卯' in s and '酉' not in s))
    return dict(accepted=accepted,deletion={k:v for k,v in drop.items() if v!=1})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
