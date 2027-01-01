"""Bifa 26. Partial observation of six sites and sensitivity to a supplied age."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

M=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))
r=S['relations']
ding,post=M['ding'],M['post']
gods=E['T']['D']['A']['gods']


def audit():
    daily={}
    obs={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if g not in '壬癸':
            continue
        a=ding(k)
        m=post(b)
        daily[k[:2]]=dict(ding=a,post=m,role=r(g,a),same=m==a)
        loc=S['shift'](a,int(k[2:])-1)
        control=''.join(z for z in Z if r(S['shift'](z,1-int(k[2:])),a)=='克')
        item=dict(xy=xy,target=a,required=loc,control=control,words={})
        for n,t in books.items():
            w=t[k]
            if L['X']['D']['kind'](w)!='三支':
                item['words'][n]=dict(unknown=w,p=M['positions'](xy,a),core=a==xy[0],wide=a in xy)
                continue
            p=M['positions'](xy+w,a)
            item['words'][n]=dict(w=w,p=p,core=bool(p.replace('支','')),wide=bool(p),
                ghost=all(r(z,g)=='克' for z in w))
        obs[k]=item
    return dict(daily=daily,obs=obs)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
