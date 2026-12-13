"""Research-only enumeration of multi-candidate domain, no production imports.
Core executed locally in SESSION-2101; assertions added for durable replay.
I includes start, E excludes start, both exclude end; I+/E+ add endpoint.
Fixed seat rank then stable lesson order is a proxy, not a classical adjudication.
"""
from collections import Counter
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; lodging=(2,4,5,7,5,7,8,10,11,1)
be=(4,2,0,0,2,1,1,2,3,3,2,4); se=(0,0,1,1,2,2,3,3,4,4)
rows=[]
for day in range(60):
    s,r=day%10,day%12
    for d in range(12):
        h=lambda x:(x+d)%12
        l=lodging[s];u=h(l)
        lessons=[(u,l,se[s]),(h(u),u,be[u]),(h(r),r,be[r]),(h(h(r)),h(r),be[h(r)])]
        hit=lambda a,b:(a+2)%5==b
        pool=[x for x in lessons if hit(x[2],be[x[0]])]; low=bool(pool)
        if not pool:pool=[x for x in lessons if hit(be[x[0]],x[2])]
        seen=set(); pool=[x for x in pool if not (x[0] in seen or seen.add(x[0]))]
        pool=[x for x in pool if x[0]%2==s%2] or pool
        if len(pool)<2:continue
        sc=[]
        for t,seat,_ in pool:
            path=[(seat+i)%12 for i in range(d)]
            def count(p):
                el=[be[p]]+[se[j] for j in range(10) if lodging[j]==p]
                return sum(hit(e,be[t]) if low else hit(be[t],e) for e in el)
            I=sum(map(count,path)); E=sum(map(count,path[1:])); end=count(t); sc.append((t,seat,I,E,end))
        def maxset(f):
            m=max(map(f,sc));return {x[0] for x in sc if f(x)==m}
        rank=lambda x:(x[1]+1)%3
        def choose(f):return min(sc,key=lambda x:(-f(x),rank(x)))[0]
        fs=[lambda x:x[2],lambda x:x[3],lambda x:x[2]+x[4],lambda x:x[3]+x[4]]
        ms=[maxset(f) for f in fs]; ch=[choose(f) for f in fs]
        key=S[s]+B[r]+B[u]
        rows.append((key,d,sc,ms,ch))
assert len(rows)==82 and len({x[0] for x in rows})==82
assert Counter(x[1] for x in rows)=={1:1,2:11,3:1,4:15,5:6,6:6,7:11,8:16,9:2,10:13}
def summary(rr):
    return (len(rr),sum(any(z[4] for z in x[2]) for x in rr),
        sum(x[3][0]!=x[3][2] for x in rr),sum(x[3][1]!=x[3][3] for x in rr),
        sum(x[4][0]!=x[4][2] for x in rr),sum(x[4][1]!=x[4][3] for x in rr))
for name,rr,expected in [('ordinary',[x for x in rows if x[1]!=6],(76,10,1,3,0,0)),('fanyin',[x for x in rows if x[1]==6],(6,0,0,0,0,0)),('all',rows,(82,10,1,3,0,0))]:
    print(name,summary(rr)); assert summary(rr)==expected
for k,d,sc,ms,ch in rows:
    if ms[0]!=ms[2] or ms[1]!=ms[3]:
        print(k,[(B[t]+B[p],i,e,z) for t,p,i,e,z in sc], [[B[t] for t in sorted(m)] for m in ms])
assert {x[0] for x in rows if x[3][0]!=x[3][2] or x[3][1]!=x[3][3]}=={'丁卯申','甲午辰','甲辰辰'}
for k,d,sc,ms,ch in rows:
    if k in ('庚子午','丁卯巳','甲午辰','甲辰戌','丁卯亥','甲辰未','庚辰午','癸酉申','己丑卯','甲辰子'):
        h=lambda t:(t+d)%12
        chain=lambda t:B[t]+B[h(t)]+B[h(h(t))]
        P=min(sc,key=lambda x:(x[1]+1)%3)[0]; U=min(sc,key=lambda x:(x[0]+1)%3)[0]
        print(k,[(B[t]+B[p],i,e,z) for t,p,i,e,z in sc], 'P/U/I/E',chain(P),chain(U),chain(ch[0]),chain(ch[1]))
