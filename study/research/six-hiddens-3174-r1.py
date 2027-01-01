"""Bifa 25. Enter by hidden stem, check general and loci separately."""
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

M2=runpy.run_path(str(Path(__file__).with_name('triple-progression-3142-r1.py')))


def observe(k,xy,a,books):
    out={}
    for n,t in books.items():
        w=t[k]
        s=w if L['X']['D']['kind'](w)=='三支' else ''
        out[n]=dict(w=w,p=M['positions'](xy+s,a))
    return dict(top=a,seat=S['shift'](a,int(k[2:])-1),xy=xy,mask=E['flags'](k,a)['mask'],
                gods=gods(k,a),words=out)


def audit():
    out={}
    books=L['X']['tables']()
    for k,xy,v in S['plates']():
        g,b=k[:2]
        if g not in '甲辛':
            continue
        a=M2['decan'](k,Z)
        stem,u=('庚','白') if g=='甲' else ('丁','蛇')
        z=Z[a.index(stem)]
        if z!=S['shift'](b,6 if g=='甲' else -4):
            raise ValueError(k)
        out[k]=observe(k,xy,z,books)
        for item in out[k]['words'].values():
            w=item['w']
            item['partial']=''.join(c for c,t in zip('初中末',w) if t==z) if len(w)==3 else ''
        out[k]['hours']=''.join(h for h,j in zip('昼夜',out[k]['gods']) if j==u)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
