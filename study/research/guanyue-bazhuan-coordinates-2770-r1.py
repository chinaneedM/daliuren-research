"""Finite coordinate audit, not historical authorship or efficacy verification."""
from itertools import product
G = '甲乙丙丁戊己庚辛壬癸'
B = '子丑寅卯辰巳午未申酉戌亥'
L = (2,4,5,7,5,7,8,10,11,1)
EG = (0,0,1,1,2,2,3,3,4,4)
EB = (4,2,0,0,2,1,1,2,3,3,2,4)
rows = {}
for i, D in product(range(60), range(1,12)):
    g,b = i%10,i%12
    a = L[g]
    U = lambda x: (x+D)%12
    u = (U(a),U(U(a)),U(b),U(U(b)))
    lo = (EG[g],EB[u[0]],EB[b],EB[u[2]])
    if a != b or any((EB[x]-y)%5 in (2,3) for x,y in zip(u,lo)):
        continue
    yin = g%2 == 1
    first = (u[3]-2)%12 if yin else (u[0]+2)%12
    alternative = U((u[2]-2)%12) if yin else U((a+2)%12)
    wrong = (u[2]-2)%12 if yin else alternative
    assert first == alternative
    rows[G[g]+B[b],D] = (B[first]+B[u[0]]*2,B[wrong]+B[u[0]]*2,yin)
assert len(rows)==18
assert sum(D!=6 for day,D in rows)==16
assert sum(v[2] for v in rows.values())==12
assert sum(v[0]!=v[1] for v in rows.values())==12
assert rows['丁未',6][:2]==('巳丑丑','亥丑丑')
assert rows['己未',6][:2]==('巳丑丑','亥丑丑')
assert rows['己未',10][:2]==('丑巳巳','卯巳巳')
assert rows['庚申',3][0]=='丑亥亥'
assert {G[i%10]+B[i%12] for i in range(60) if L[i%10]==i%12}=={'甲寅','丁未','己未','庚申','癸丑'}
print('PASS: 18 same-lodge/no-direct nonzero states; 16 ordinary; 12 yin; 12 differ if second mapping omitted')
