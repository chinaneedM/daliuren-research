"""Finite-domain observation/recovery. No production transmission selection.
Nominal 60 day labels x 12 general labels x 12 hour labels, not real dates.
"""
from collections import defaultdict,Counter
G='甲乙丙丁戊己庚辛壬癸'; Z='子丑寅卯辰巳午未申酉戌亥'
HOME=(2,4,5,7,5,7,8,10,11,1)
E=(4,2,0,0,2,1,1,2,3,3,2,4)

def upper(n,d):
    g,z=n%10,n%12; u=(HOME[g]+d)%12; w=(z+d)%12
    return u,(u+d)%12,w,(w+d)%12

def void(n):
    head=(n%12-n%10)%12
    return (head+10)%12,(head+11)%12

def partition(rows,fn):
    groups=defaultdict(list)
    for row in rows: groups[fn(*row)].append(row)
    return groups

def summary(p):return len(p),dict(sorted(Counter(map(len,p.values())).items()))

def main():
    rows=[(n,d) for n in range(60) for d in range(12)]
    up=partition(rows,upper)
    report={
        'offset':summary(partition(rows,lambda n,d:d)),
        'upper_four':summary(up),
        'upper_four_plus_day_stem':summary(partition(rows,lambda n,d:(upper(n,d),n%10))),
        'upper_four_plus_day_branch':summary(partition(rows,lambda n,d:(upper(n,d),n%12))),
        'upper_four_plus_xun_void':summary(partition(rows,lambda n,d:(upper(n,d),void(n)))),
        'upper_four_elements':summary(partition(rows,lambda n,d:tuple(E[x] for x in upper(n,d)))),
        'upper_four_distinct_set':summary(partition(rows,lambda n,d:tuple(sorted(set(upper(n,d))))))}
    assert report['upper_four']==(576,{1:432,2:144})
    assert report['upper_four_plus_day_stem']==(720,{1:720})
    assert report['upper_four_plus_day_branch']==report['upper_four']
    assert report['upper_four_plus_xun_void']==(720,{1:720})
    for u,grp in up.items():
        d=(u[1]-u[0])%12; z=(u[2]-d)%12; home=(u[0]-d)%12
        assert (u[3]-u[2])%12==d
        recovered={(n,d) for n in range(60) if n%12==z and HOME[n%10]==home}
        assert set(grp)==recovered
        if len(grp)==2:assert {G[n%10] for n,d in grp} in ({'丙','戊'},{'丁','己'})
    all_rows=[(n,j,h) for n in range(60) for j in range(12) for h in range(12)]
    report['nominal_inputs']=len(all_rows)
    report['upper_four_from_nominal']=summary(partition(all_rows,lambda n,j,h:upper(n,(j-h)%12)))
    report['upper_four_day_stem_from_nominal']=summary(partition(all_rows,lambda n,j,h:(upper(n,(j-h)%12),n%10)))
    report['upper_four_day_stem_month_general']=summary(partition(all_rows,lambda n,j,h:(upper(n,(j-h)%12),n%10,j)))
    assert report['upper_four_from_nominal']==(576,{12:432,24:144})
    assert report['upper_four_day_stem_from_nominal']==(720,{12:720})
    assert report['upper_four_day_stem_month_general']==(8640,{1:8640})
    for k,v in report.items():print(k,v)
    # Same ordered upper spirits, distinct day stems and void pair.
    a,b=2,14
    assert upper(a,1)==upper(b,1) and void(a)!=void(b)
    for n in (a,b):print(G[n%10]+Z[n%12],''.join(Z[i] for i in upper(n,1)),''.join(Z[i] for i in void(n)))
if __name__=='__main__':main()
