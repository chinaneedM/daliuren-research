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


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

G='甲乙丙丁戊己庚辛壬癸'
H=L['Q']['HOMES']


def previous(k):
    return G[G.index(k[0])-1]+move(k[1],-1)


def features(k):
    a,b=k[:2]
    c,d=previous(k)
    shift=1-int(k[2:])
    return dict(stem=move(H[c],shift)==H[a],branch=move(d,shift)==b,
                reverseStem=move(H[a],shift)==H[c],reverseBranch=move(b,shift)==d)


def audit():
    rows={}
    for k,b,u,x,t in entries():
        p=previous(k)
        v=features(k)
        f,g,h,i=v.values()
        flags=dict(**v,both=f and g,reverseBoth=h and i,paired=(f and g) or (h and i),
                   either=f or h or g or i,anyStem=f or h,anyBranch=g or i,
                   mixed=(f and i) or (h and g))
        if flags['either']:
            rows[k]=dict(yesterday=p,homes=H[k[0]]+H[p[0]],flags=flags)
    totals={m:sum(row['flags'][m] for row in rows.values()) for m in flags}
    patterns={}
    for a in G:
        old=G[G.index(a)-1]
        delta=(Z.index(H[a])-Z.index(H[old]))%12
        patterns[a]=dict(old=old,homes=H[a]+H[old],step=(delta+6)%12-6,
                         q=1+(-delta)%12,reverse=1+delta)
    return dict(counts=totals,patterns=patterns,positive=rows,excluded=720-len(rows))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
