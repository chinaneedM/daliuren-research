"""Candidate only: read zhenglu as daily stem lu and vary the inspected places."""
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

LU=dict(zip('甲乙丙丁戊己庚辛壬癸','寅卯巳午巳午申酉亥子'))


def audit():
    stats={}
    rows={}
    empty={}
    closed={g:move(z,i+2-Z.index(z)%2) for i,(g,z) in enumerate(LU.items())}
    for k,b,u,x,t in entries():
        lu=LU[k[0]]
        if k[2:]=='1' and lu in E['flags'](k,t['S'])['void']:
            assert k[0] not in empty
            empty[k[0]]=k[1]
        for n,w in t.items():
            if not middle(w) or k[1] not in M:
                continue
            raw=E['flags'](k,w)
            seat=raw['seats']
            row=rows.setdefault(k,dict(up=u,lu=lu,seat=seat,w=w,mask=raw['mask'],
                                       where=''.join(z for z,y in zip('一二三四初中末甲乙丙',u+w+seat) if y==lu),
                                       tables=''))
            assert w==row['w']
            row['tables']+=n
            c=stats.setdefault(n,Counter())
            for f,v in dict(total=True,inClass=lu in M,first=lu==w[0],any=lu in w,
                            seat=lu in seat,seatOnly=lu in seat and lu not in w,
                            upper=lu in u,stem=lu==x[0],branch=lu==x[1],both=lu in u and lu in w,
                            unique=lu in u+w,allScope=lu in u+w+seat,notVoid=lu in w and lu not in raw['void'],
                            real=any(a==lu and m=='0' for a,m in zip(w,raw['mask']))).items():
                c[f]+=int(v)
    assert empty==closed
    return dict(stats=stats,rows=rows,empty=empty)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
