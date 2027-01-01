"""Bifa 16. The general Sky, a void branch and a void seat are independent fields."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']


def audit():
    books=L['X']['tables']()
    sky={}
    remote={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        x,y=xy
        for i,h in enumerate(gods(k,x)):
            if h=='空':
                sky[k+'昼夜'[i]]=dict(xy=xy,mask=E['flags'](k,x)['mask'],leak=r(g,x)=='生')
        q=L['Q']['analyze'](k)
        if q['layer']!='无' or x==y or k[2:] in ('1','7'):
            continue
        a=''.join(dict.fromkeys(u[0] for u in q['lessons'][1:]))
        high=''.join(z for z in a if r(z,g)=='克')
        low=''.join(z for z in a if r(g,z)=='克')
        if not high+low:
            continue
        pool=high or low
        fit=''.join(z for z in pool if (Z.index(z)-S['ST'].index(g))%2==0) or pool
        rec=dict(xy=xy,source='蒿矢' if high else '弹射',pool=pool,fit=fit,words={})
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)=='三支':
                rec['words'][n]=dict(w=w,mask=E['flags'](k,w)['mask'],gods=gods(k,w),match=w[0] in fit)
        remote[k]=rec
    return dict(sky=sky,remote=remote)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
