"""Bifa 5 and 6. Uniform parity, distinct branches, and completion by extra positions."""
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

M=runpy.run_path(str(Path(__file__).with_name('house-groups-3160-r1.py')))


def entries():
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        up=''.join(e[0] for e in L['Q']['analyze'](k)['lessons'])
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                continue
            typ,p=M['label'](w)
            z='寅巳辰申亥'['木火土金水'.index(p)] if p else None
            yield n,k,xy,up,w,typ,z


def audit():
    out={n:{} for n in L['X']['tables']()}
    for n,k,xy,up,w,typ,z in entries():
        field=up+w
        p=Z.index(field[0])%2
        if any(Z.index(c)%2!=p for c in field):
            continue
        base=S['shift'](xy[0],int(k[2:])-1)
        domain=Z[p::2]
        absent=''.join(x for x in domain if x not in field)
        extra=base+k[1]
        out[n][k]=dict(up=up,w=w,extra=extra,mode='阳阴'[p],missing=absent,
                       add=''.join(x for x in absent if x not in extra),
                       lower=''.join(S['shift'](x,int(k[2:])-1) for x in absent),
                       mask=E['flags'](k,w)['mask'],gods=gods(k,field))
    # On a single parity circle choose both anchors, step and starting lesson.
    stats={str(d):[0,0,0] for d in range(6)}
    for a in range(6):
        for b in range(6):
            for d in range(6):
                lessons=[(p+i*d)%6 for p in (a,b) for i in (1,2)]
                for c in lessons:
                    absent=set(range(6))-set(lessons)-{(c+i*d)%6 for i in range(3)}
                    if len(absent)==1:
                        stats[str(d)][0]+=1
                        stats[str(d)][1]+=int(not absent<={a,b})
                    if not absent:
                        stats[str(d)][2]+=1
    return dict(books=out,abstract=stats)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
