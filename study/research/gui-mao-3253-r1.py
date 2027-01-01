"""Test the two locations actually used by the Gui-mao example before generalizing."""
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



def audit():
    exact={}
    full={}
    for k,b,u,xy,t in entries():
        if k[0]!='癸':
            continue
        for phase,track in zip('昼夜',gods(k,Z)):
            after=Z[track.index('后')]
            if xy[0]!=after or r(k[0],xy[1])!='克':
                continue
            w=t['S']
            locs={}
            for tag,x in [('后',after),('财',xy[1]),('神后','子')]:
                locs[tag]=dict(x=x,seat=move(x,int(k[2:])-1),
                               mask=E['flags'](k,x)['mask'],
                               positions=''.join(str(i+1) for i,y in enumerate(u+w) if x==y))
            full[k+phase]=locs
            if k=='癸卯10':
                exact[phase]=dict(upper=u,words=t,generals=gods(k,u+w),locs=locs,
                                  q=L['Q']['analyze'](k))
    return dict(exact=exact,controls=full)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
