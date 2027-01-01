"""Bifa 76. Separate harmful endpoints, adjacent transmissions and repeated roles."""
import json
import runpy
from pathlib import Path

X=runpy.run_path(str(Path(__file__).with_name('xing-orders-3064-r1.py')))
Q=X['Q']
Z=X['Z']
ST=Q['STEMS']
E=Q['ELEMENTS']
C=Q['CONQUERS']


def harm(a,b):
    return (Z.index(a)+Z.index(b))%12==7


def geometry(k):
    a,b=Q['HOMES'][k[0]],k[1]
    d=(1-int(k[2:]))%12
    def up(v):
        return Z[(Z.index(v)+d)%12]
    x,y=up(a),up(b)
    lessons=[x+k[0],up(x)+x,y+b,up(y)+y]
    def fight(l,r):
        return C[E[l]]==E[r] or C[E[r]]==E[l]
    clear=len({p[0] for p in lessons})==4 and not any(
        fight(l,r) or fight(l,k[0]) for l,r in lessons)
    mao=''
    if clear and d not in (0,6):
        mao=(Z[(9-d)%12]+x+y if ST.index(k[0])%2 else up('酉')+y+x)
    return dict(bases=a+b,tops=x+y,lessons=lessons,mao=mao,
                one=harm(a,x) and harm(b,y),two=harm(x,y),
                three=harm(a,b) and harm(x,y),five=harm(x,b) and harm(y,a))


def flags(tops,s):
    x,y=tops
    p,q,r=s
    chain=harm(p,q) and harm(q,r)
    both=chain and harm(x,y)
    return dict(chain=chain,both=both,same=both and {p,q}=={x,y},
                exact=harm(x,y) and s==y+x+y,
                covered=all(any(harm(u,v) for v in tops+s) for u in tops+s))


def audit():
    books=X['tables']()
    geo={k:geometry(k) for k in books['K']}
    totals={i:sum(r[i] for r in geo.values()) for i in ('one','two','three','five')}
    maos={k:g['mao'] for k,g in geo.items() if g['mao']}
    candidates={k:s for k,s in maos.items() if geo[k]['two']}
    summary={}
    focus=set(candidates)
    for n,book in books.items():
        valid={k:s for k,s in book.items() if X['D']['kind'](s)=='三支'}
        hits={k:flags(geo[k]['tops'],s) for k,s in valid.items()}
        counts={f:sum(r[f] for r in hits.values()) for f in next(iter(hits.values()))}
        summary[n]=dict(legible=len(valid),**counts,
                        mao_diff={k:valid[k] for k,w in maos.items() if k in valid and w!=valid[k]})
        focus.update(k for k,r in hits.items() if r['chain'] or r['covered'])
    cases={k:dict(**geo[k],readings={n:t[k] for n,t in books.items()}) for k in sorted(focus)}
    return dict(totals=totals,mao=maos,mao_with_harm=candidates,summary=summary,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
