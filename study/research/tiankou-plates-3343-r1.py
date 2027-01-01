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

EXAMPLES={'癸卯':'辰','丁酉':'卯'}


def audit():
    a={}
    for k,b,u,x,t in entries():
        if k[:2] not in EXAMPLES:
            continue
        z=EXAMPLES[k[:2]]
        p=previous(k)
        shift=1-int(k[2:])
        v=features(k)
        w=t['S']
        hit=dict(moonOverPrior=move(p[1],shift)==z,branch=v['branch'],priorOverNew=v['reverseBranch'],
                 moonOnToday=move(k[1],shift)==z,inLessons=z in u,initial=w[0]==z,inTriple=z in w)
        a[k]=dict(previous=p,moon=z,seat=move(z,-shift),abovePrior=move(p[1],shift),
                  aboveToday=x[1],up=u,tables=t,hit=hit,
                  hours={j:move(j,-shift) for j in '戌酉巳辰'})
    return a


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
