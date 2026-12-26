"""Finite remote candidate role audit; not a final nine-gate rule or efficacy test."""
from collections import Counter
from itertools import product
import hashlib
from pathlib import Path

G = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
L = (2,4,5,7,5,7,8,10,11,1)
EG = (0,0,1,1,2,2,3,3,4,4)
EB = (4,2,0,0,2,1,1,2,3,3,2,4)

def ke(a,b):
    return (b-a)%5 == 2

assert ke(0,2) and not ke(2,0)
rows = []
excluded = Counter()
for i,D in product(range(60),range(12)):
    g,b = i%10,i%12
    a=L[g]
    u=((a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12)
    lo=(EG[g],EB[u[0]],EB[b],EB[u[2]])
    if D in (0,6):
        excluded['special'] += 1
        continue
    if any(ke(x,EB[y]) or ke(EB[y],x) for x,y in zip(lo,u)):
        excluded['direct'] += 1
        continue
    inc=[j+1 for j in range(1,4) if ke(EB[u[j]],EG[g])]
    out=[j+1 for j in range(1,4) if ke(EG[g],EB[u[j]])]
    roles=inc or out
    if not roles:
        excluded['no_remote'] += 1
        continue
    if a==b:
        excluded['same_lodging_remote'] += 1
        continue
    candidates=list(dict.fromkeys(u[j-1] for j in roles))
    parity=[x for x in candidates if x%2==g%2]
    selected=parity if len(candidates)>1 and parity else candidates
    assert len(selected)==1
    v=selected[0]
    # Recover all matching role positions, not only the first deduplicated role.
    pos=tuple(j for j in roles if u[j-1]==v)
    near=2 in pos
    far=any(j in (3,4) for j in pos)
    kind='both' if near and far else 'near' if near else 'far'
    rows.append(dict(id=G[g]+B[b]+'D'+str(D),upper=''.join(B[x] for x in u),lower=[G[g],B[u[0]],B[b],B[u[2]]],direction='incoming' if inc else 'outgoing',incoming=inc,outgoing=out,selected=B[v],roles=list(pos),kind=kind,trans=''.join(B[(v+j*D)%12] for j in range(3))))
assert len(rows)==65
assert excluded=={'special':120,'direct':494,'no_remote':34,'same_lodging_remote':7}
assert Counter(x['direction'] for x in rows)=={'incoming':40,'outgoing':25}
assert Counter(x['kind'] for x in rows)=={'near':21,'far':43,'both':1}
assert Counter(tuple(x['roles']) for x in rows)=={(2,):21,(3,):20,(4,):23,(2,3):1}
assert Counter(x['kind'] for x in rows if x['direction']=='incoming')=={'near':10,'far':29,'both':1}
assert Counter(x['kind'] for x in rows if x['direction']=='outgoing')=={'near':11,'far':14}
a=next(x for x in rows if x['id']=='丙寅D9')
b=next(x for x in rows if x['id']=='丙戌D9')
assert a['roles']==[2,3] and b['roles']==[2] and a['trans']==b['trans']=='亥申巳'
print('PASS:',len(rows),dict(excluded),dict(Counter(x['kind'] for x in rows)))
print(a); print(b)
def collision(key):
    groups={}
    for x in rows:
        groups.setdefault(key(x),[]).append(x)
    mixed=[v for v in groups.values() if len({x['kind'] for x in v})>1]
    return len(groups),len(mixed),sum(map(len,mixed))
assert collision(lambda x:x['trans'])==(34,5,14)
assert collision(lambda x:(x['id'][0],x['trans']))==(53,1,3)
print('Collision checks: trans 34/5/14; stem+trans 53/1/3')
p=Path(__file__).read_bytes()
print('Git blob:',hashlib.sha1(f'blob {len(p)}\0'.encode()+p).hexdigest())
