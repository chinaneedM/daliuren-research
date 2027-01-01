"""A position that counters the first may be inside the transmissions, in a lesson or both."""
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
    examples={}
    books={}
    for k,b,u,xy,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            a=w[0]
            danger=('鬼' if r(a,k[0])=='克' else '')+('墓' if S['stage'](k[0],a)=='墓' else '')
            if not danger:
                continue
            source=''.join(i for i,c in zip('干支中末',xy+w[1:]) if r(c,a)=='克')
            loc=('课' if set(source)&set('干支') else '')+('传' if set(source)&set('中末') else '')
            books.setdefault(n,{}).setdefault(loc or '无',[]).append(k)
            if k in ('己丑11','乙酉3'):
                assert len(set(t.values()))==1
                examples[k]=dict(w=w,up=u,danger=danger,source=source,mask=E['flags'](k,w)['mask'],
                                 generals={p:gods(k,w,p) for p in 'ABC'},
                                 targets={x:[g for g in Z if E['T']['D']['A']['L']['mounts'](k,w,g)['word'][0]==x] for x in '白玄蛇'})
    return dict(examples=examples,books=books)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
