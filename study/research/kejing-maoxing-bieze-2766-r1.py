"""Finite geometry of Mao-xing and Bie-ze; no historical emendation or efficacy claim."""
from collections import Counter
from itertools import product
import hashlib
import json
from pathlib import Path

G = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
L = (2, 4, 5, 7, 5, 7, 8, 10, 11, 1)
EG = (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)
EB = (4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4)

def ke(a, b):
    return (b - a) % 5 == 2

assert ke(0, 2) and not ke(2, 0)
rows = {}
partition = Counter()
mao = []
bie = []
si_three = []
for i, D in product(range(60), range(12)):
    g, b = i % 10, i % 12
    a = L[g]
    u = ((a+D)%12, (a+2*D)%12, (b+D)%12, (b+2*D)%12)
    lo = (EG[g], EB[u[0]], EB[b], EB[u[2]])
    dn = [j+1 for j, x in enumerate(u) if ke(lo[j], EB[x])]
    up = [j+1 for j, x in enumerate(u) if ke(EB[x], lo[j])]
    incoming = [j+1 for j in range(1, 4) if ke(EB[u[j]], EG[g])]
    outgoing = [j+1 for j in range(1, 4) if ke(EG[g], EB[u[j]])]
    remote = bool(incoming or outgoing)
    day = G[g] + B[b]
    row = dict(id=f'{day}D{D}', day=day, D=D, upper=''.join(B[x] for x in u),
               lower=day[0]+B[u[0]]+day[1]+B[u[2]], down=dn, up=up,
               incoming=incoming, outgoing=outgoing, unique_upper=len(set(u)))
    rows[day, D] = row
    if D in (0, 6):
        continue
    if b == 5 and len(set(u)) == 3:
        si_three.append(row)
    if dn or up:
        continue
    partition[f'{len(set(u))},{int(remote)}'] += 1
    if remote:
        continue
    if len(set(u)) == 4:
        first = (9+D)%12 if g%2 == 0 else (9-D)%12
        second = first if g%2 == 0 else (9-2*D)%12
        tail = [u[2], u[0]] if g%2 == 0 else [u[0], u[2]]
        mao.append(dict(id=row['id'], upper=row['upper'], lower=row['lower'],
                        parity='yang' if g%2 == 0 else 'yin',
                        normal=''.join(B[x] for x in [first]+tail),
                        alternate=''.join(B[x] for x in [second]+tail),
                        normal_initial_in_lessons=first in u,
                        alternate_initial_in_lessons=second in u))
    elif len(set(u)) == 3:
        first = (L[(g+5)%10]+D)%12 if g%2 == 0 else (b+4)%12
        second = first if g%2 == 0 else (first+D)%12
        bie.append(dict(id=row['id'], upper=row['upper'], lower=row['lower'],
                        parity='yang' if g%2 == 0 else 'yin',
                        normal=B[first]+B[u[0]]*2,
                        alternate=B[second]+B[u[0]]*2,
                        normal_initial_in_lessons=first in u,
                        alternate_initial_in_lessons=second in u))
assert len(rows) == 720
assert partition == {'2,0':9, '2,1':7, '3,0':9, '3,1':9, '4,0':16, '4,1':56}
assert len(mao) == 16 and len(bie) == 9
assert sum(x['parity']=='yin' for x in mao) == 12
assert sum(x['parity']=='yin' for x in bie) == 6
assert all((x['normal']!=x['alternate']) == (x['parity']=='yin') for x in mao+bie)
assert [D for D in range(12) if rows['乙未',D]['upper']=='寅子巳卯'] == [10]
assert rows['乙未',2]['down'] == [2] and rows['乙未',2]['upper']=='午申酉亥'
assert rows['乙未',10]['down'] == rows['乙未',10]['up'] == []
si_no_direct = [x for x in si_three if not (x['down'] or x['up'])]
assert len(si_three)==10 and {x['id'] for x in si_no_direct}=={'己巳D2','乙巳D1'}
assert all(x['incoming'] or x['outgoing'] for x in si_no_direct)
assert all(not (x['normal_initial_in_lessons'] or x['alternate_initial_in_lessons'])
           for x in bie if x['parity']=='yin')
result = dict(partition=dict(partition), mao=mao, bie=bie,
              yiwei=[rows['乙未',D] for D in (2,10)],
              si_three=si_three, si_no_direct=si_no_direct)
print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
p=Path(__file__).read_bytes()
print('Git blob:',hashlib.sha1(f'blob {len(p)}\0'.encode()+p).hexdigest())
