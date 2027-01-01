"""Generate all 120 trine-shift plates without reading any table or importing chart code."""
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
                path=path,pool=pool,keep=keep,depths=depths,w=w,regular=not special)


def audit():
    out={}
    for j,d in [(9,4),(5,-4)]:
        rows={G[i%10]+Z[i%12]+str(j):generate(G[i%10],Z[i%12],d) for i in range(60)}
        miss={}
        for x in Z:
            if any(v['regular'] and x==v['w'][0] for v in rows.values()):
                continue
            seats={b for v in rows.values() for a,b in zip(v['up'],v['low']) if a==x}
            at=[k for k,v in rows.items() if x in v['up']]
            relaxed=[k for k,v in rows.items() if x in v['thief']+v['other']]
            no=[k for k in at if not rows[k]['thief']+rows[k]['other']]
            miss[x]=dict(below=''.join(y for y in G+Z if y in seats),present=at,
                         localEither=relaxed,noLocal=no,
                         candidates=[k for k,v in rows.items() if x in v['pool']])
        out[str(j)]=dict(rows=rows,miss=miss)
    out['otherMao']={}
    out['reverse']={}
    for i in range(60):
        g,b=G[i%10],Z[i%12]
        for j in range(1,13):
            d=1-j
            a,c=move(g,d),move(b,d)
            low=g+a+b+c
            up=''.join(move(x,d) for x in low)
            test=move('酉',d)+c+a if i%2==0 else move('酉',-d)+a+c
            if any(test[1:]==move(test[0],s)+move(test[0],s*2) for s in (4,-4)):
                path='伏吟' if j==1 else '返吟' if j==7 else generate(g,b,d)['path']
                out['reverse'][g+b+str(j)]=dict(test=test,up=up,path=path)
            if j in (1,7):
                continue
            if len(set(up))!=4 or any(attacks(p,q) or attacks(q,p) for p,q in zip(low,up)):
                continue
            if any(attacks(x,g) or attacks(g,x) for x in up[1:]):
                continue
            w=move('酉',d)+c+a if i%2==0 else move('酉',-d)+a+c
            out['otherMao'][g+b+str(j)]=dict(up=up,w=w,
                    trine=any(w[1:]==move(w[0],s)+move(w[0],s*2) for s in (4,-4)))
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
