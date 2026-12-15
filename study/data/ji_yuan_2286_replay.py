"""Research-only conditional replay; not an accepted calendrical algorithm.
Source: https://zh.wikisource.org/wiki/宋史/卷079 lines 228–280, 404–474.
"""
import csv, math, argparse
from pathlib import Path
U,A,B,N,T,C=7290,2662626,215278,28613495,2008730990,1983770880
M=N*A//B*B; q=A/(24*U); k=119/1811
SOLAR=[0,385,708,965,1153,1269,1309,1369,1153,965,708,385,0,385,708,965,1153,1269,1309,1269,1153,965,708,385]
RATE=[385,323,257,187,116,40,40,116,188,257,323,385,385,323,257,188,116,40,40,116,188,257,323,385]
MOON=[0,-714,-1368,-1941,-2405,-2743,-2939,-2994,-2906,-2677,-2317,-1827,-1232,-562,164,867,1510,2061,2490,2797,2961,2983,2863,2607,2219,1707,1096,409]
MR=[-714,-654,-573,-464,-338,-196,0,88,229,360,490,595,670,0,703,643,551,431,305,164,0,-120,-256,-388,-512,-611,-687,0]
def calc(i, repair=False):
    m=M+i*B; t=((m-N*A)%A)/U; g=math.floor(t/q); z=t-g*q; j=math.floor(z); f=z-j
    r=RATE[g]; D=abs(r-RATE[g-1 if g%6==5 else (g+1)%24])*k; d=D*k; p=r*k; inc=g%12>=6; a=p+(1 if not inc else -1)*(D-d)/2
    acc=j*a+(1 if inc else -1)*d*j*(j-1)/2+f*(a+(1 if inc else -1)*j*d)
    S=(1 if g<12 else -1)*((1269 if repair and g==7 else SOLAR[g])+(-1 if inc else 1)*acc)
    tr=(m*10000%T)/10000/U; b=math.floor(tr); v=(tr-b)*U; L=MOON[b]+MR[b]*v/U
    if b==6: L=-2939-(60*v/6478 if v<=6478 else 60-5*(v-6478)/812)
    if b==13: L=-562+562*v/5666 if v<=5666 else 164*(v-5666)/1624
    if b==20: L=2961+(38*v/4854 if v<=4854 else 38-16*(v-4854)/2436)
    if b==27: L=409-409*v/4043
    r0=m%U; raw=r0+S+L; shift=math.floor(raw/U); R=raw-shift*U; J=(m*10000%C)/10000; near=min(J,abs(J-99188.544),198377.088-J)
    offset=m//U-(M+2*B)//U+shift
    return dict(i=i,qi_zero_based=g,turn_day=b+1,mean_remainder=r0,solar=S,lunar=L,shift=shift,true_remainder=R,mean_node_distance=near,offset_days=offset)
def replay():
    rows=[]
    for i in range(-10,171):
        x=calc(i); y=calc(i,True); x['qingming_1269_alternative']=y['true_remainder']; x['screen_candidate']=x['true_remainder']>=5346.5 and x['mean_node_distance']<5000; rows.append(x)
    return rows
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--output', type=Path)
    p.add_argument('--check', type=Path, default=Path(__file__).with_suffix('.csv'))
    args=p.parse_args(); rows=replay()
    if args.output:
        with args.output.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    else:
        with args.check.open(encoding='utf-8-sig',newline='') as f: saved=list(csv.DictReader(f))
        assert len(saved)==len(rows)==181
        for got,expected in zip(saved,rows):
            assert got.keys()==expected.keys()
            for key,val in expected.items():
                if isinstance(val,bool): assert got[key]==str(val)
                else: assert math.isclose(float(got[key]),val,rel_tol=0,abs_tol=1e-8), (key,got,expected)
    print(len(rows),len({r['qi_zero_based'] for r in rows}),len({r['turn_day'] for r in rows}),sum(r['true_remainder']>=5467.5 for r in rows),sum(r['true_remainder']>=5346.5 for r in rows))
    print([(r['i'],r['true_remainder'],r['offset_days']) for r in rows if r['screen_candidate']])
if __name__=='__main__': main()
