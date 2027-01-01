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
    books={}
    for k,b,u,x,t in entries():
        v,p=X['D'][k[0]],X['P'][k[1]]
        scope=r(v,p) not in ('克','受克')
        for n,w in t.items():
            book=books.setdefault(n,dict(grid=Counter(),cases={},extra=[]))
            for i,label in enumerate('昼夜'):
                name=k+label
                cat='转查' if scope else '相克'
                if not known(w):
                    book['grid'][cat+'缺']+=1
                    continue
                a=gates(k,w,i)
                book['grid'][cat+(a or '无')]+=1
                if a:
                    book['cases'][name]=[v+p,w,cat,a]
                if 'A' in a and w[0]==info(k)[3][i]:
                    book['extra'].append(name)
    return books


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
