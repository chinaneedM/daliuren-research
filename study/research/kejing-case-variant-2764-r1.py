"""Reproduce bounded textual-case geometry; no historical emendation or efficacy claim."""
from itertools import product
from collections import Counter
import hashlib
from pathlib import Path

G = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
LODGE = (2, 4, 5, 7, 5, 7, 8, 10, 11, 1)
EG = (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)
EB = (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4)

def row(i, D):
    g, b = i % 10, i % 12
    a = LODGE[g]
    u = ((a+D)%12, (a+2*D)%12, (b+D)%12, (b+2*D)%12)
    lo = (EG[g], EB[u[0]], EB[b], EB[u[2]])
    down = [j+1 for j in range(4) if (EB[u[j]]-lo[j])%5 == 2]
    up = [j+1 for j in range(4) if (lo[j]-EB[u[j]])%5 == 2]
    cand = list(dict.fromkeys(u[j-1] for j in (down or up)))
    parity = [x for x in cand if x%2 == g%2]
    selected = cand[0] if len(cand)==1 else parity[0] if len(parity)==1 else None
    return dict(day=G[g]+B[b], D=D, upper=''.join(B[x] for x in u),
                lower=G[g]+B[u[0]]+B[b]+B[u[2]], down=down, up=up,
                candidates=''.join(B[x] for x in cand), parity=''.join(B[x] for x in parity),
                selected=B[selected] if selected is not None else None,
                chain=''.join(B[(selected+k*D)%12] for k in range(3)) if selected is not None else None)

R = {(r['day'], D): r for i,D in product(range(60),range(12)) for r in [row(i,D)]}
assert len(R)==720
strict = lambda r: not r['down'] and len(r['up'])==1
unique = lambda r: not r['down'] and len(r['candidates'])==1
assert R['丁丑',8]['chain']=='巳丑酉' and R['辛巳',8]['chain']=='午寅戌'
assert strict(R['丁丑',8]) and strict(R['辛巳',8])
compatible = [r['day'] for (day,D),r in R.items() if D==8 and strict(r) and r['selected']=='巳']
assert compatible == ['乙丑','丁丑','乙酉','癸巳','丁酉']
assert [x for x in compatible if sum(a!=b for a,b in zip(x,'辛巳'))==1]==['癸巳']
# This is a purely combinatorial candidate list, not evidence for any emendation.
hai = [r for (day,D),r in R.items() if day[1]=='亥' and D==8]
assert len(hai)==5
assert all(r['upper'][2:]=='未卯' and r['lower'][2:]=='亥未' for r in hai)
assert all(not r['down'] and {3,4}<=set(r['up']) and {'未','卯'}<=set(r['parity']) and r['selected'] is None for r in hai)
assert R['甲寅',7]['up']==[1,3] and unique(R['甲寅',7]) and not strict(R['甲寅',7])
assert R['甲寅',7]['chain']=='酉辰亥'
assert R['甲子',5]['down']==[1,2,3] and R['甲子',5]['chain']=='子巳戌'
assert R['庚辰',9]['up']==[1] and R['庚辰',9]['chain']=='巳寅亥'
assert R['乙酉',4]['up']==[1] and R['乙酉',4]['chain']=='申子辰'
assert R['乙亥',5]['down']==[2] and R['乙亥',5]['up']==[1,3]
print('D8 strict matching days:', compatible)
for day,D in [('丁丑',8),('辛巳',8),('甲寅',7),('甲子',5),('庚辰',9),('乙酉',4),('乙亥',5)]:
    print(R[day,D])
print('Incomplete Hai-day anchor:', [(r['day'],r['up'],r['parity']) for r in hai])
print('PASS: 720 structural keys; bounded cases and counterexamples')
p=Path(__file__).read_bytes()
print('Git blob:',hashlib.sha1(f'blob {len(p)}\0'.encode()+p).hexdigest())
