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

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
WAYS={'直':'','五':'奎井张翼氐','六':P['HOLD']}


def audit():
    index=list(entries())
    rows={}
    for h,m,d in [('午',3,0),('巳',4,27)]:
        labels={'日':None} if not d else {key:''.join(P['predict'](mask)[m,d]) for key,mask in WAYS.items()}
        for j in Z:
            shift=(Z.index(j)-Z.index(h))%12
            q=1+(-shift)%12
            gang=move('辰',-shift)
            variants={}
            for tag,lodge in labels.items():
                z=lodge[-1] if lodge else j
                seat=move(z,-shift)
                by={a:{} for a in 'KTDFSY'}
                unknown={a:[] for a in by}
                for k,b,u,x,t in index:
                    if int(k[2:])!=q:
                        continue
                    for a,w in t.items():
                        if not known(w):
                            unknown[a].append(k)
                        elif w[0]==z:
                            by[a][k]=w
                variants[tag]=dict(lodge=lodge,z=z,seat=seat,cardinal=seat in M,
                                   springSummer=seat in '卯午',initial=by,unread=unknown)
            rows[j+h]=dict(shift=shift,q=q,gang=gang,tied=gang in '丑未',variants=variants)
    return dict(rows=rows,april=[p for m,d,p in sorted(P['targets']()) if (m,d)==(4,27)])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
