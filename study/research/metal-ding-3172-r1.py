"""Bifa 25. Separate a hidden fire stem from a riding branch of fire."""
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

T=runpy.run_path(str(Path(__file__).with_name('tiger-five-3087-r1.py')))


def audit():
    out={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if g not in '庚辛':
            continue
        a=ding(k)
        item=dict(xy=xy,target=a,role=r(g,a),dayHouse=r(xy[0],g)=='克' and xy[1]==a,
                  both=r(xy[0],g)==r(xy[1],g)=='克',mask=E['flags'](k,xy)['mask'],
                  generals=gods(k,a),tops=gods(k,xy),words={})
        for i,h in enumerate('昼夜'):
            u,d=T['mount'](k,i,'A','白')
            if u==a:
                item['tiger']=h+d
        for n,t in books.items():
            w=t[k]
            s=w if L['X']['D']['kind'](w)=='三支' else ''
            item['words'][n]=dict(w=w,p=M['positions'](xy+s,a))
        out[k]=item
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
