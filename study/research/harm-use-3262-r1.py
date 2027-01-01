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

from collections import Counter

H=dict(zip(Z,'未午巳辰卯寅丑子亥戌酉申'))


def classify(base,xy,w):
    hits=[i for i in (0,1) if H[base[i]]==xy[i]]
    f=w[0]
    tags=[]
    if hits:
        tags.append('直临')
    if any(f==xy[i] for i in hits):
        tags.append('临上发用')
    if any(f==base[i] for i in hits):
        tags.append('下位同支发用')
    if any(f in (base[i],xy[i]) for i in hits):
        tags.append('任端发用')
    if any(f not in (base[i],xy[i]) for i in hits) and '任端发用' not in tags:
        tags.append('另支发用')
    if H[xy[0]]==xy[1]:
        tags.append('两上害')
    if H[f]==w[1]:
        tags.append('初中害')
    if H[f] in base:
        tags.append('初害干寄或支')
    return tags


def audit():
    out={}
    grid=Counter()
    for k,b,u,x,t in entries():
        h=''.join('干支'[i] for i in (0,1) if H[b[i]]==x[i])
        grid[h or '无']+=1
        for name,w in t.items():
            book=out.setdefault(name,dict(counts=Counter(),cases={},missing=[],axisExceptions={}))
            if not known(w):
                book['missing'].append(k)
                continue
            tags=classify(b,x,w)
            book['counts'].update(tags)
            if h:
                book['cases'][k]=[b,x,h,w,tags]
                a=b['干支'.index(h[0])]
                axis=(Z.index(a)-Z.index(w[0]))%6==0
                step=move(w[0],1-int(k[2:]))
                assert (H[w[0]]==step)==axis
                if axis!=('初中害' in tags):
                    book['axisExceptions'][k]=[a,w,step]
    return dict(grid=dict(grid),books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
