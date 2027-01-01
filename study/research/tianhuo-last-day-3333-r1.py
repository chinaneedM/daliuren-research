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

EXAMPLES={'甲':'春','庚':'夏','癸':'秋','丁':'冬'}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if not features(k)['reverseStem']:
            continue
        p=previous(k)
        old=H[p[0]]
        assert old==u[0]
        other=move(old,1-int(k[2:]))
        check={}
        for key,w in t.items():
            check[key]=None if not known(w) else dict(first=w[0]==old,inTriplet=old in w,
                second=w[0]==other,branch=w[0]==p[1],fire=w[0] in '巳午',metal=w[0] in '申酉',
                earth=w[0] in '辰戌丑未')
        rows[k]=dict(previous=p,home=old,onPrevious=other,up=u,tables=t,flags=check)
    groups={}
    for a in G+'全':
        by={}
        for key in 'KTDFSY':
            obs={k:v['flags'][key] for k,v in rows.items() if a=='全' or k[0]==a}
            by[key]={tag:[k for k,v in obs.items() if v and v[tag]] for tag in
                     ('first','inTriplet','second','branch','fire','metal','earth')}
            by[key]['unknown']=[k for k,v in obs.items() if v is None]
        groups[a]=by
    return dict(examples=EXAMPLES,groups=groups,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
