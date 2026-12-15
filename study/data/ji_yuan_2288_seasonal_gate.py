"""Research-only seasonal advance gate; reads the 2286 replay CSV, not product code."""
import csv, math, argparse
from pathlib import Path
U,A,B,N=7290,2662626,215278,28613495
M=N*A//B*B; q=A/(24*U); H,Q,k=182.6218,91.3109,119/1811
ER=[7060,5920,4717,3451,2122,730,730,2122,3451,4717,5920,7060]
ACC=[0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060]
def calc(a):
    i,shift,R=int(a['i']),int(a['shift']),float(a['true_remainder'])
    m=M+i*B; noon=(m//U+shift)*U+3645; t=((noon-N*A)%A)/U
    g=math.floor(t/q); z=t-g*q; j=math.floor(z); f=z-j; b=g%12
    p=ER[b]*k; D=abs(ER[b]-ER[b-1 if b%6==5 else b+1])*k
    d=D*k; inc=b>=6; ar=p+(-1 if inc else 1)*(D-d)/2
    acc=j*ar+(1 if inc else -1)*d*j*(j-1)/2+f*(ar+(1 if inc else -1)*j*d)
    corr=(1 if g<12 else -1)*(ACC[b]+(-1 if inc else 1)*acc)/10000
    x=t+corr; xh=x-H if x>=H else x; w=min(xh,H-xh); inner=Q<=x<H+Q
    v=Q-(w+w*(Q-w)/(400 if inner else 517))
    delta=v*(H-v)*1000/348856; sunrise=U/4+(-1 if inner else 1)*delta*3630/239
    spring=6*q<=t<18*q; diff=U/4-sunrise
    threshold=5467.5-(diff/3 if spring else 0)
    solar=5467.5-(diff/3 if inner else 0)
    clamp=5467.5-(max(0,diff)/3 if spring else 0)
    return dict(i=i,shift=shift,true_remainder=R,noon_mean_qi=g,noon_mean_days=t,noon_solar_days=x,inner=inner,sunrise=sunrise,threshold=threshold,margin=R-threshold,eligible=R>=threshold,solar_boundary_threshold=solar,solar_boundary_eligible=R>=solar,clamped_threshold=clamp,floor_remainder_eligible=math.floor(R)>=threshold,mean_node_distance=float(a['mean_node_distance']))
def main():
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path); p.add_argument('--input',type=Path,default=Path(__file__).with_name('ji_yuan_2286_replay.csv')); p.add_argument('--check',type=Path,default=Path(__file__).with_suffix('.csv')); args=p.parse_args()
    with args.input.open(encoding='utf-8-sig',newline='') as f: rows=[calc(a) for a in csv.DictReader(f)]
    assert len(rows)==181
    if args.output:
        with args.output.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    else:
        with args.check.open(encoding='utf-8-sig',newline='') as f: got=list(csv.DictReader(f))
        assert len(got)==len(rows)
        for a,b in zip(got,rows):
            assert a.keys()==b.keys()
            for key,value in b.items():
                if isinstance(value,bool): assert a[key].lower()==str(value).lower()
                else: assert math.isclose(float(a[key]),value,rel_tol=0,abs_tol=1e-8),(key,a,b)
    print(len(rows),sum(r['eligible'] for r in rows))
if __name__=='__main__': main()
