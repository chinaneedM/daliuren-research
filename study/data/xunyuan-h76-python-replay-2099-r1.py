"""Research-only H76 fixture replay; no production import. Fixtures from pinned a62ddc25d7dd65bb722d009a31d905f9453cb744.
raw: stem index + day branch + stem upper + old label : printed chain : prior position chain.
prior: H52 candidate upper/seat : I/E; c24: earlier Tanyuan chain.
Indices are hexadecimal for branches (a=戌,b=亥)."""
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; lodging=(2,4,5,7,5,7,8,10,11,1)
be=(4,2,0,0,2,1,1,2,3,3,2,4); se=(0,0,1,1,2,2,3,3,4,4)
raw="338H:456:456 33bC:7b3:7b3 335C:1b9:1b9 440Z:072:072 55bH:915:915 552H:94b:94b 66aH:8a0:8a0 660W:480:480 664C:a62:a62 666C:?42:642 773H:5a3:5a3 775H:94b:94b 886H:618:618 995H:915:915 998C:3a5:3a5 99aH:630:630 0a4H:468:468 0a0H:642:642 1b0J:7b3:73b 200J:072:072 53bC:7b3:7b3 533J:73b:73b 535C:1b9:1b9 64aH:8a0:8a0 643H:618:618 646C:642:642 755H:729:729 975H:915:915 979C:519:519 084H:468:468 08aC:a62:a62 080H:642:642 3b3J:73b:73b 402H:2b8:2b8 51bH:915:915 513C:519:519 62aH:468:468 624C:a62:a62 626H:642:642 732C:7b3:7b3 738C:1b9:1b9 955H:915:915 064H:468:468 060C:a8a:a86 390H:705:705 5b9H:135:135 5bbC:7b3:7b3 5b3J:73b:73b 60aH:468:468 606H:642:642 935H:915:915 939H:73b:73b 93bC:1b9:1b9 044H:468:468 047C:270:270 04aC:a62:a62 040C:a86:a86 480H:072:072 590H:705:705 593C:591:519 6a0W:480:480 7b0H:135:135 7b6J:73b:73b 807J:73b:73b 915H:915:915 137H:903:903 138C:7b3:7b3 13bC:618:618 132C:1b9:1b9 352H:94b:94b 793H:705:705 8a4H:492:492 8a7J:73b:73b 9b3H:135:135 9b5H:915:915 9b9J:73b:73b"
prior="338=87:1/0,43:1/0 552=92:4/2,70:2/1 55b=b7:3/1,95:4/2 975=51:1/0,95:4/2,b7:3/1 080=a0:2/1,68:4/2 084=42:3/1,0a:1/0 402=25:5/4,69:2/1 51b=b7:3/1,95:4/2 626=68:4/2,a0:2/1 62a=0a:1/0,42:3/1 955=51:1/0,95:4/2 390=50:2/1,72:4/2 5b3=37:4/2,7b:4/2 5b9=1b:3/1,31:1/0 935=51:1/0,95:4/2,73:2/1,b7:3/1 939=59:2/1,7b:4/2 480=05:4/3,a3:2/1 590=50:2/1,72:4/2 6a0=40:2/1,2a:2/1 7b0=1b:3/1,31:1/0 7b6=7b:4/2,37:4/2 807=7b:4/2,37:4/2 915=51:1/0,95:4/2 137=74:1/0,96:2/1 352=92:4/2,70:2/1 793=3a:1/0,72:4/2 8a4=4b:4/2,83:2/1 8a7=7b:4/2,37:4/2 9b3=1b:3/1,31:1/0 9b5=51:1/0,95:4/2,73:2/1 9b9=59:2/1,7b:4/2,37:4/2 660=40:2/1,2a:2/1 66a=0a:1/0,86:2/1 773=3a:1/0,50:2/1 775=5a:1/0,92:4/2 886=6b:4/2,a3:2/1 995=51:1/0,95:4/2 99a=a1:1/0,69:2/1 0a0=a0:2/1,68:4/2 0a4=42:3/1,0a:1/0 1b0=7b:4/2,37:4/2 533=37:4/2,7b:4/2 643=a3:2/1,6b:4/2 64a=0a:1/0,86:2/1 755=5a:1/0,70:2/1 440=05:4/3,6b:4/2 064=42:3/1,86:2/1 044=42:3/1,86:2/1 200=05:4/2,27:4/2 3b3=7b:4/2,37:4/2 606=68:4/2,a0:2/1 60a=0a:1/0,42:3/1"
prior=dict(x.split('=') for x in prior.split()); prior={k:dict(x.split(':') for x in v.split(',')) for k,v in prior.items()}
c24=dict(x.split(':') for x in "33b:b37 335:b97 664:084 666:20a 998:b61 53b:b37 535:b97 646:20a 979:3b7 08a:084 513:3b7 624:084 732:b37 738:b97 060:20a 5bb:b37 93b:b97 047:05a 04a:084 040:20a 593:3b7 138:b37 132:b97 13b:618".split())
def rank(x):return (x[1]+1)%3

def calc(k):
    s,r,u=map(lambda c:int(c,16),k); l=lodging[s]; d=(u-l)%12; h=lambda x:(x+d)%12
    lessons=[(u,l,se[s]),(h(u),u,be[u]),(h(r),r,be[r]),(h(h(r)),h(r),be[h(r)])]
    def hit(a,b):return (a+2)%5==b
    pool=[x for x in lessons if hit(x[2],be[x[0]])]; low=bool(pool)
    if not pool:pool=[x for x in lessons if hit(be[x[0]],x[2])]
    pool=list({x[0]:x for x in reversed(pool)}.values())[::-1]
    matching=[x for x in pool if x[0]%2==s%2]; pool=matching or pool
    scores=[]
    for t,seat,_ in pool:
        path=[(seat+i)%12 for i in range((t-seat)%12)]
        def count(p):
            el=[be[p]]+[se[i] for i in range(10) if lodging[i]==p]
            return sum(hit(e,be[t]) if low else hit(be[t],e) for e in el)
        I=sum(map(count,path)); E=sum(map(count,path[1:])); scores.append((t,seat,I,E))
    def chain(x):t=x[0];return f'{t:x}{h(t):x}{h(h(t)):x}'
    return scores,chain(min(scores,key=rank)),chain(min(scores,key=lambda x:(-x[2],rank(x)))),chain(min(scores,key=lambda x:(-x[3],rank(x))))
rows=[]; mism=[]
for line in raw.split():
    kl,o,p=line.split(':'); k,l=kl[:3],kl[3]; scores,pos,I,E=calc(k); ds={f'{t:x}{seat:x}':f'{i}/{e}' for t,seat,i,e in scores}
    if k in prior and ds!=prior[k]:mism.append((k,ds,prior[k]))
    rows.append((k,l,o,p,pos,I,E,scores))
print('coverage',len(rows),len({r[0] for r in rows}),'score mismatches',len(mism),mism[:8]);print('pos mismatches',[r for r in rows if r[3]!=r[4]])
for group in ['C','nonC','all']:
    rs=[r for r in rows if group=='all' or (r[1]=='C')==(group=='C')]
    print(group,len(rs),'print exact',*[sum(r[2]==r[i] for r in rs) for i in (4,5,6)],'first',*[sum(r[2][0]==r[i][0] for r in rs) for i in (4,5,6)],'I=E',sum(r[5]==r[6] for r in rs),'I=pos',sum(r[4]==r[5] for r in rs),'E=pos',sum(r[4]==r[6] for r in rs))
    def winner(a,i):return {z[0] for z in a[-1] if z[i]==max(y[i] for y in a[-1])}
    print('max set changed',sum(winner(a,2)!=winner(a,3) for a in rs),'I tied',sum(len(winner(a,2))>1 for a in rs),'E tied',sum(len(winner(a,3))>1 for a in rs))
print('C24 tanyuan I/E',sum(c24[r[0]]==r[5] for r in rows if r[1]=='C'),sum(c24[r[0]]==r[6] for r in rows if r[1]=='C'))
print('I/E difference',[r for r in rows if r[5]!=r[6]])
assert len(rows)==len({r[0] for r in rows})==76
assert len(prior)==52 and len(c24)==24 and not mism
assert set(prior).isdisjoint(c24) and set(prior)|set(c24)=={r[0] for r in rows}
assert all(r[3]==r[4] for r in rows)
assert [sum(r[2]==r[i] for r in rows) for i in (4,5,6)]==[72,52,58]
