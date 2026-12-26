"""Compare conditional Yuanshou count conventions, not historic author intent."""
from collections import Counter
from itertools import product
import hashlib
from pathlib import Path

G='甲乙丙丁戊己庚辛壬癸'; B='子丑寅卯辰巳午未申酉戌亥'
L=(2,4,5,7,5,7,8,10,11,1)
EG=(0,0,1,1,2,2,3,3,4,4)
EB=(4,2,0,0,2,1,1,2,3,3,2,4)
counts=Counter(); repeated=[]; special=[]
for i,D in product(range(60),range(12)):
    g,b=i%10,i%12; a=L[g]
    upper=((a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12)
    low=(EG[g],EB[upper[0]],EB[b],EB[upper[2]])
    down=[j for j,x in enumerate(upper) if (EB[x]-low[j])%5==2]
    up=[j for j,x in enumerate(upper) if (low[j]-EB[x])%5==2]
    if down or len({upper[j] for j in up})!=1:continue
    k=G[g]+B[b]+'D'+str(D)
    if len(up)>1:repeated.append(k)
    if D in (0,6):special.append(k)
    for label,ok in [('all',True),('without_D0',D!=0),('without_D6',D!=6),('ordinary',D not in (0,6))]:
        if ok:
            counts['unique',label]+=1
            counts['roles',label]+=len(up)==1
order=('all','without_D0','without_D6','ordinary')
assert [counts['roles',x] for x in order]==[112,106,110,104]
assert [counts['unique',x] for x in order]==[127,121,125,119]
assert len(repeated)==15 and len(special)==8
assert set(special)=={'癸酉D0','癸未D0','癸未D6','癸巳D0','癸卯D0','癸丑D0','癸丑D6','癸亥D0'}
print('PASS:',{k:[counts[k,x] for x in order] for k in ('roles','unique')})
print('Repeated upper candidates:',len(repeated),'special:',len(special))
p=Path(__file__).read_bytes(); print('Git blob:',hashlib.sha1(f'blob {len(p)}\0'.encode()+p).hexdigest())
