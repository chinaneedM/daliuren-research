"""Bifa 4. Day-stem and supplied year or life positions must remain separate."""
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
    stems={}
    other={}
    aux={}
    for k,xy,v in S['plates']():
        g=k[0]
        for i,t in enumerate('昼夜'):
            a=gods(k,Z)[i]
            tiger=Z[a.index('白')]
            noble=Z[a.index('贵')]
            seat=S['shift'](tiger,int(k[2:])-1)
            if r(tiger,g)=='克':
                rec=dict(tiger=tiger,seat=seat,mask=E['flags'](k,tiger)['mask'])
                other[k+t]=rec
                if tiger==xy[0]:
                    stems[k+t]=rec
            if int(k[2:])==1:
                aux[k[:2]+t]=dict(noble=noble,birth=S['stage'](g,noble)=='生',
                                    parent=r(noble,g)=='生',void=noble in v)
    seals={n:{} for n in L['X']['tables']()}
    assigned={n:{} for n in seals}
    for n,k,xy,up,w,typ,z in entries():
        g=k[0]
        ghost=r(xy[0],g)=='克'
        direct=all(r(a,xy[0])=='生' for a in w)
        whole=bool(z and r(z,xy[0])=='生')
        for i,t in enumerate('昼夜'):
            rr=other.get(k+t)
            if not rr:
                continue
            h=rr['tiger']
            one=all(r(a,h)=='生' for a in w)
            group=bool(z and r(z,h)=='生')
            if one or group:
                assigned[n][k+t]=dict(w=w,required=rr['seat'],tiger=h,direct=one,whole=group)
        if ghost and (direct or whole):
            seals[n][k]=dict(xy=xy,w=w,typ=typ,direct=direct,whole=whole,
                             tiger=[u=='白' for u in gods(k,xy[0])])
    return dict(stems=stems,other=other,aux=aux,seals=seals,assigned=assigned)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
