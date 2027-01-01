"""Bifa 3. Determine what the red bird rides. Annual inputs are not observed."""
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

def pair(k):
    return ''.join(Z[u.index('贵')] for u in gods(k,Z))

M=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))
DE=M['DE']
ding=M['P']['ding']
post=M['P']['post']


def audit():
    books=L['X']['tables']()
    bird={}
    virtue={}
    dou={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if (S['shift'](xy[0],int(k[2:])-1),xy[0]) in [('丑','未'),('未','丑')]:
            dou[k]=E['flags'](k,xy[0])['mask']
        if S['shift'](DE[g],int(k[2:])-1)=='亥':
            virtue[k]=dict(de=DE[g],xy=xy,words={n:t[k] for n,t in books.items()})
        for i,t in enumerate('昼夜'):
            h=pair(k)[i]
            other=pair(k)[1-i]
            u=Z[gods(k,Z)[i].index('朱')]
            seat=S['shift'](u,int(k[2:])-1)
            rev=u==S['shift'](h,-2)
            if u=='午' or r(u,other)=='克' or u==ding(k) or u==post(b):
                bird[k+t]=dict(active=h,curtain=other,branch=u,seat=seat,reverse=rev,
                              attacks=r(u,other)=='克',ding=u==ding(k),horse=u==post(b),
                              mask=E['flags'](k,u)['mask'])
    return dict(bird=bird,virtue=virtue,dou=dou)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
