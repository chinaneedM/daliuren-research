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

X=runpy.run_path(str(Path(__file__).with_name('virtue-and-penalty-3267-r1.py')))
ST='甲乙丙丁戊己庚辛壬癸'


def info(k):
    d=(1-int(k[2:]))%12
    start=move(k[1],-ST.index(k[0]))
    end=move(start,9)
    black=[Z[w.index('玄')] for w in gods(k,Z)]
    return d,start,end,black


def gates(k,w,i):
    d,start,end,black=info(k)
    top=move(start,d)
    a=w[0]
    return ''.join(n for n,ok in zip('ABC',(a==top==end,a==start==black[i],
                                            a==top==black[i])) if ok)

from collections import Counter


def audit():
    out={}
    counts=Counter()
    for k,b,u,x,t in entries():
        if k[0]!='甲':
            continue
        d,s,e,wx=info(k)
        for label,y in zip('昼夜',wx):
            a,c=move(y,-3),move(y,d)
            matches=[a==e,a==c,e==c,y==s]
            assert (a==e)==(y==s)
            assert (a==c)==(d==9)
            counts[''.join('1' if z else '0' for z in matches[:3])]+=1
            out[k+label]=[s,y,e,a,c]
    return dict(grid=dict(counts),rows=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
