"""Check three stated generals without assuming the printed third transmission."""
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
    k='甲子6'
    q=L['Q']['analyze'](k)
    maps=E['T']['D']['A']['L']
    out={}
    for x in Z:
        w='寅酉'+x
        a=E['flags'](k,w)
        out[x]=dict(seats=a['seats'],mask=a['mask'],gods=gods(k,w),
                    matches=''.join(g for g in Z if maps['mounts'](k,w,g)['word']=='后勾玄'))
    examples=[]
    for key,b,u,xy,t in entries():
        if key[0] in '甲乙' and any(x.startswith('寅') for x in t.values()):
            examples.append(dict(key=key,seat=move('寅',int(key[2:])-1),
                                 books=''.join(n for n,w in t.items() if w.startswith('寅'))))
    return dict(q=q,variants={n:v[k] for n,v in L['X']['tables']().items()},trials=out,examples=examples)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
