"""Bifa 26. Long life on two positions, and the actual initial of the Ox-Girl pair."""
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


def mate(x,y):
    return (Z.index(x)+Z.index(y))%12==1


def audit():
    books=L['X']['tables']()
    out={}
    ox={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        h=S['shift'](xy[0],int(k[2:])-1)
        words={n:t[k] for n,t in books.items()}
        for j,u in enumerate(gods(k,xy)):
            tag=k+'昼夜'[j]
            if '常' in u:
                z=xy[u.index('常')]
                if '生' in [S['stage'](g,z,c) for c in '申寅']:
                    out[tag]=dict(xy=xy,generals=u,top=z,
                        variants=''.join(c for c in '申寅' if S['stage'](g,z,c)=='生'),
                        cross=mate(h,xy[1]) and mate(b,xy[0]),words=words)
            if b+xy[1] in ('子丑','丑子') and u[1]=='常':
                ox[tag]=dict(xy=xy,generals=u,words=words,
                     first={n:(w[0]==xy[1] if L['X']['D']['kind'](w)=='三支' else None)
                            for n,w in words.items()})
    return dict(birth=out,ox=ox,gui=E['probe'](['癸亥3']))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
