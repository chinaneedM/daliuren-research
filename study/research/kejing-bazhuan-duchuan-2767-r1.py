"""Finite branch geometry and text-list checks; not a historical efficacy test."""
from itertools import product
from collections import Counter
import hashlib
from pathlib import Path
G='甲乙丙丁戊己庚辛壬癸'; B='子丑寅卯辰巳午未申酉戌亥'
L=(2,4,5,7,5,7,8,10,11,1); EG=(0,0,1,1,2,2,3,3,4,4); EB=(4,2,0,0,2,1,1,2,3,3,2,4)
X=(3,10,5,0,4,8,6,1,2,9,7,11)
def ke(a,b): return (b-a)%5==2
def name(i): return G[i%10]+B[i%12]
def tr(*xs): return ''.join(B[x] for x in xs)
z={}; f={}; si=Counter()
for i,D in product(range(60),range(12)):
    g,b=i%10,i%12; a=L[g]
    u=((a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12)
    lo=(EG[g],EB[u[0]],EB[b],EB[u[2]])
    direct=any(ke(x,EB[y]) or ke(EB[y],x) for x,y in zip(lo,u))
    if D not in (0,6) and a==b and not direct:
        ini=(u[0]+2 if g%2==0 else u[3]-2)%12
        v=u[0]; void={(b-g+10)%12,(b-g+11)%12}
        remote=any(ke(EG[g],EB[y]) or ke(EB[y],EG[g]) for y in u[1:])
        z[name(i),D]=(tr(ini,v,v),remote,ini==v,v in void,(v-D)%12 in void)
    if D==0:
        from_stem=direct or g%2==0
        ini=a if from_stem else b
        self1=X[ini]==ini
        mid=(b if from_stem else a) if self1 else X[ini]
        self2=X[mid]==mid
        cycle=not self2 and X[mid]==ini
        end=(mid+6)%12 if self2 or cycle else X[mid]
        f[name(i)]=(tr(ini,mid,end),self1,self2,cycle,a==b)
assert len(z)==16 and sum(v[1] for v in z.values())==7
assert [k for k,v in z.items() if v[2]]==[('己未',2)]
assert [k for k,v in z.items() if v[3]]==[('庚申',5)]
assert not any(v[4] for v in z.values())
assert z['甲寅',9][:2]==('丑亥亥',True)
assert z['丁未',3][:2]==('亥戌戌',False)
assert z['丁未',10][0]=='丑巳巳'
assert z['己未',2][0]=='酉酉酉' and z['己未',10][0]=='丑巳巳'
assert z['庚申',3][:2]==('丑亥亥',True)
# Explicit date/transmission pairs in Jicheng page 83, text line 127.
recorded={}
for days,tri in [('壬辰','亥辰戌'),('壬午','亥午子'),('乙亥','辰亥巳'),('乙酉','辰酉卯'),('丁卯 己卯 辛卯','卯子午'),('壬申','亥申寅'),('壬戌','亥戌未'),('壬子','亥子卯'),('壬寅','亥寅巳'),('乙丑','辰丑戌'),('乙未','辰未丑'),('乙巳','辰巳申'),('乙卯','辰卯子'),('丁酉 己酉','酉未丑'),('辛酉','酉戌未'),('丁亥 己亥','亥未丑'),('辛亥','亥戌未')]:
    for day in days.split():
        assert day not in recorded
        recorded[day]=tri
assert len(f)==60 and len(recorded)==21
assert sum(v[1] for v in f.values())==18
assert sum(v[1] and v[2] for v in f.values())==4
assert {k for k,v in f.items() if v[3]}=={'丁卯','己卯','辛卯'}
assert {k:v[0] for k,v in f.items() if v[1] or v[3]}==recorded
assert not any(f[k][4] for k in recorded)
print('PASS: 720 states; Bazhuan 16, remote 7, all-same 1, middle/end xun-void 1, seat-void 0')
print('PASS: Duchuan explicit 21/21; initial self-punishment 18, double self 4, mutual cycle 3; none same lodging')
p=Path(__file__).read_bytes(); print('Git blob:',hashlib.sha1(f'blob {len(p)}\0'.encode()+p).hexdigest())
