"""Read the two plates as independent constraints on initial and terminal generals."""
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
    rows={}
    for k,b,u,x,t in entries():
        if k not in ('辛未5','戊戌11'):
            continue
        hour,month,edge,label={'辛未5':('申','辰','辰巳午未','六白后'),
                               '戊戌11':('辰','午','戌亥子丑','后蛇六')}[k]
        d=(Z.index(month)-Z.index(hour))%12
        assert d==(1-int(k[2:]))%12
        assert edge==''.join(move(z,d) for z in '申酉戌亥')
        w=t['S']
        profiles={p:gods(k,w,p) for p in 'ABC'}
        assert profiles['A'][0]==label
        rows[k]=dict(hour=hour,month=month,right=edge,uppers=u,lessons=L['Q']['analyze'](k),
                     readings=t,mounts=profiles,mask=E['flags'](k,w)['mask'],
                     door=w[0] in '卯酉',dayUpper=gods(k,u)[0],nightUpper=gods(k,u)[1])
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
