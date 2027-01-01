"""Controls including off-by-one near misses. HKO civil dates, not historical dating."""
from datetime import date,timedelta
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
WAYS={'直':'','五':'奎井张翼氐','六':P['HOLD']}

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
# Lunar first day, lunar month, previous/next principal terms with sectional term inside.
EXAMPLES=[('1944-01-25',1,'0120','0205','0220'),('1975-02-11',1,'0219','0306','0321'),
          ('1957-04-30',4,'0521','0606','0622'),('1988-05-16',4,'0521','0605','0621'),
          ('2081-05-09',4,'0520','0605','0620'),('1952-10-19',9,'1023','1107','1122'),
          ('1978-10-02',9,'0923','1008','1024')]
INPUT={1:(22,'己酉','卯子','申'),4:(27,'丁酉','子酉','巳'),9:(14,'庚戌','戌卯',None)}


def audit():
    index={k:t for k,b,u,x,t in entries()}
    rows={}
    for iso,m,left,section,right in EXAMPLES:
        start=date.fromisoformat(iso)
        def civil(md):
            return date(start.year,int(md[:2]),int(md[2:]))
        lo,mid,hi=map(civil,[left,section,right])
        d,expected,pair,hour=INPUT[m]
        for day in [d-1,d]:
            when=start+timedelta(days=day-1)
            assert lo<when<hi and when!=mid
            jdn=C['jdn'](when)
            name=C['cycle'](jdn+49)
            assert name==C['cycle']((when-date(2000,1,7)).days)
            principal=Z[(1-lo.month)%12]
            options={'月名':Z[-m],'中气':principal,'节建合':move(principal,-int(when>mid))}
            views={}
            for tag,j in options.items():
                delta=(Z.index(pair[0])-Z.index(pair[1]))%12
                h=hour or move(j,-delta)
                k=name+str(1+(Z.index(h)-Z.index(j))%12)
                t=index[k]
                lower=move(pair[0],int(k[2:])-1)
                views[tag]=dict(j=j,h=h,k=k,tables=t,lower=lower,gang=move('辰',int(k[2:])-1),
                                fitsPlate=lower==pair[1] and t['S'][0]==pair[0])
            rows[when.isoformat()]=dict(start=iso,m=m,d=day,jdn=jdn,day=name,expected=expected,
                 terms=[str(lo),str(mid),str(hi)],dateMatch=name==expected and day==d,
                 listed=(m,day,pair[0]) in P['targets'](),lodges={tag:''.join(P['predict'](mask)[m,day])
                 for tag,mask in WAYS.items()},variants=views)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
