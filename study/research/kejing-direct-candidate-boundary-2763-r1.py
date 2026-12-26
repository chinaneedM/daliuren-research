from collections import Counter
from itertools import product
G='甲乙丙丁戊己庚辛壬癸'; B='子丑寅卯辰巳午未申酉戌亥'
L=(2,4,5,7,5,7,8,10,11,1); EG=(0,0,1,1,2,2,3,3,4,4); EB=(4,2,0,0,2,1,1,2,3,3,2,4)
rows={}; counts=Counter(); cases=[]
for i,D in product(range(60),range(12)):
    g,b=i%10,i%12;a=L[g]; u=((a+D)%12,(a+2*D)%12,(b+D)%12,(b+2*D)%12); lo=(EG[g],EB[u[0]],EB[b],EB[u[2]])
    dn=[j+1 for j,x in enumerate(u) if (EB[x]-lo[j])%5==2]; up=[j+1 for j,x in enumerate(u) if (lo[j]-EB[x])%5==2]
    sel=list(dict.fromkeys(u[j-1] for j in (dn or up))); p=[x for x in sel if x%2==g%2]; n,m,k,q=len(dn),len(up),len(sel),len(p)
    test={'Y_roles':n==0 and m==1,'Y_unique':n==0 and k==1,'R_strict':n==1 and m==0,'D_unique':n>0 and k==1,'D_extra':n>0 and k==1 and not(n==1 and m==0),'K_down':n>0 and k>1 and q==1,'K_up':n==0 and k>1 and q==1,'K_two_roles':k>1 and q==1 and len(dn or up)==2,'H':k>1 and q!=1,'N':n+m==0}
    for d,ok in [('all',True),('no_D0',D!=0),('no_D6',D!=6),('ordinary',D not in (0,6))]:
        if ok:
            for name,v in test.items():counts[name,d]+=v
    rows[G[g]+B[b],D]={'up':up,'down':dn,'upper':''.join(B[x] for x in u),'candidates':''.join(B[x] for x in sel),'parity':''.join(B[x] for x in p),'pred':test,'lower':['干'+G[g],B[u[0]],B[b],B[u[2]]]}
order=('all','no_D0','no_D6','ordinary')
expect={'Y_roles':[112,106,110,104],'Y_unique':[127,121,125,119],'R_strict':[112,106,110,104],'D_unique':[254,248,224,218],'D_extra':[142,142,114,114],'K_down':[68,68,52,52],'K_up':[29,29,29,29],'H':[82,82,76,76],'N':[160,112,154,106]}
assert all([counts[k,d] for d in order]==v for k,v in expect.items())
for k in ['Y_unique','D_unique','K_down','K_up','H','N']:print(k,[counts[k,d] for d in order])
assert all(sum(counts[k,d] for k in ['Y_unique','D_unique','K_down','K_up','H','N'])==v for d,v in zip(order,[720,660,660,600]))
print('K_two_roles',[counts['K_two_roles',d] for d in order])
for day,D in [('甲子',9),('丁丑',8),('乙酉',8),('乙未',8),('丙申',5),('壬寅',9),('辛酉',10),('丙戌',3),('乙亥',5),('壬辰',11)]:
    r=rows[day,D];print(day,D,r['upper'],r['down'],r['up'],r['candidates'],r['parity'],[k for k,v in r['pred'].items() if v])
print('亥日未加亥',[(day,rows[day,8]['candidates'],rows[day,8]['pred']['Y_roles'],rows[day,8]['pred']['Y_unique']) for day,D in rows if day[1]=='亥' and D==8])
print('PASS')
