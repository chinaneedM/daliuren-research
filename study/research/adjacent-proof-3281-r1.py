"""Generate two displacements without reading any table or importing chart code."""
import json

G='甲乙丙丁戊己庚辛壬癸'
Z='子丑寅卯辰巳午未申酉戌亥'
H=dict(zip(G,'寅辰巳未巳未申戌亥丑'))
GROUPS=['甲乙寅卯','戊己辰戌丑未','壬癸亥子','丙丁巳午','庚辛申酉']


def attacks(a,b):
    return any(a in v and b in GROUPS[(i+1)%5] for i,v in enumerate(GROUPS))


def move(x,d):
    return Z[(Z.index(H.get(x,x))+d)%12]


def generate(g,b,d):
    a,c=move(g,d),move(b,d)
    low=g+a+b+c
    up=''.join(move(x,d) for x in low)
    thief=''.join(i for i,j in zip(up,low) if attacks(j,i))
    other=''.join(i for i,j in zip(up,low) if attacks(i,j))
    remote=''.join(i for i in up[1:] if attacks(i,g))
    thrown=''.join(i for i in up[1:] if attacks(g,i))
    raw=thief or other
    path='贼' if thief else '克'
    special=None
    if not raw:
        yang=G.index(g)%2==0
        if H[g]==b:
            path='八专'
            special=(move(a,2) if yang else move(up[-1],-2))+a+a
        elif remote or thrown:
            path='蒿矢' if remote else '弹射'
            raw=remote or thrown
        elif len(set(up))==3:
            path='别责'
            special=(move(G[(G.index(g)+5)%10],d) if yang else move(b,4))+a+a
        else:
            assert len(set(up))==4
            path='昴星'
            special=move('酉',d)+c+a if yang else move('酉',-d)+a+c
    pool=''.join(dict.fromkeys(raw))
    keep=''.join(x for x in pool if Z.index(x)%2==G.index(g)%2) or pool
    depths={}
    if not special:
        for x in keep:
            if not (thief or other):
                assert len(keep)==1
                continue
            score=0
            p=move(x,-d)
            while p!=x:
                for y in p+''.join(i for i in G if H[i]==p):
                    score+=int(attacks(y,x) if thief else attacks(x,y))
                p=move(p,1)
            depths[x]=score
        best=[i for i in keep if not depths or depths[i]==max(depths.values())]
        if len(best)>1:
            # Equal harm. Rank the seats by season position.
            rank=lambda x:'寅卯辰巳午未申酉戌亥子丑'.index(move(x,-d))%3
            best=[x for x in best if rank(x)==min(map(rank,best))]
        assert len(best)==1
        w=''.join(move(best[0],i*d) for i in range(3))
    else:
        w=special
        assert w[1:]!=move(w[0],d)+move(w[0],2*d)
    return dict(up=up,low=low,thief=thief,other=other,remote=remote,thrown=thrown,
                path=path,pool=pool,keep=keep,depths=depths,w=w,adjacent=not special)


def audit():
    out={}
    for j,d in [(12,1),(2,-1)]:
        rows={G[i%10]+Z[i%12]+str(j):generate(G[i%10],Z[i%12],d) for i in range(60)}
        miss={}
        for x in Z:
            if any(v['adjacent'] and x==v['w'][0] for v in rows.values()):
                continue
            seats={b for v in rows.values() for a,b in zip(v['up'],v['low']) if a==x}
            at=[k for k,v in rows.items() if x in v['up']]
            relaxed=[k for k,v in rows.items() if x in v['thief']+v['other']]
            no=[k for k in at if not rows[k]['thief']+rows[k]['other']]
            miss[x]=dict(below=''.join(y for y in G+Z if y in seats),present=at,
                         localEither=relaxed,noLocal=no,
                         candidates=[k for k,v in rows.items() if x in v['pool']])
        out[str(j)]=dict(rows=rows,miss=miss)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
