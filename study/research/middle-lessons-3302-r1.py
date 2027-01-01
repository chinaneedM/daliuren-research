"""Separate the last two lessons from the first pair and preserve off-day readings."""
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


def audit():
    stats={}
    rows={}
    field={}
    for k,b,u,x,t in entries():
        d=(1-int(k[2:]))%12
        H=lambda a: Z[(Z.index(a)+d)%12]
        assert H(b[0])+H(H(b[0]))+H(b[1])+H(H(b[1]))==u
        assert not set(u[:2])<=M
        day=k[1] in M
        pair=set(u[2:])<=M
        assert pair==(day and d%3==0)
        if pair:
            assert not set(u[:2])&M
            field[k]=dict(uppers=u,readings=t)
        for n,w in t.items():
            c=stats.setdefault(n,Counter())
            if pair:
                c['base']+=1
                c['illegible']+=int(not known(w))
            if not middle(w):
                continue
            row=rows.setdefault(k,dict(up=u,day=day,pair=pair,tables={}))
            row['tables'][n]=w
            c['all']+=1
            c['three']+=int(len(set(w))==3)
            if day:
                assert pair
                c['day']+=1
                c[k[2:]]+=1
                c['thirdOrFourth']+=int(w[0] in u[2:])
                c['fourDistinctWithDay']+=int(len(set(w+k[1]))==4)
    charts={}
    for k,h,j in [('戊子10','午','酉'),('丁卯10','卯','午')]:
        d=(Z.index(j)-Z.index(h))%12
        assert d==(1-int(k[2:]))%12
        edge=lambda a: ''.join(Z[(a+d+i)%12] for i in range(4))
        w=rows[k]['tables']['S']
        charts[k]=dict(hour=h,general=j,top=edge(5),right=edge(8),
                       upper=rows[k]['up'],transfers=w,generals=list(gods(k,w)))
    return dict(stats=stats,charts=charts,dayPair=field,middle=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
