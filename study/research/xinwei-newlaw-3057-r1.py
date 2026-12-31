"""Research-only: 1631 new-law table controls, not an issued almanac.
Gregorian proleptic date labels, historical idealized equal hours.
Optional contemporary astronomical comparison requires pyswisseph and scipy.
"""
from datetime import datetime, timedelta
from fractions import Fraction as F

BASE = datetime(1630, 12, 21)
RATE = F(59*60+8) + F(20,60)  # angle arcsec/day, source rounded to a micro
ROOT = F(10*60+37) + F(33,60)
TABLE = [('立夏',135,7,48,11),('小满',150,22,35,12),
         ('芒种',166,15,27,10),('夏至',182,9,33,F(13,2))]


def mean_winter():
    return BASE + timedelta(seconds=float((RATE-ROOT)/RATE*86400))


def borrowed_terms():
    # 1628 elapsed rates used for 1631 as an explicit approximation, not full 1631 tables.
    return {n:mean_winter()+timedelta(days=d,hours=h,minutes=m+float(c))
            for n,d,h,m,c in TABLE}


def january_control():
    daily_41=40*3600+24*60+41+F(33,60)
    mean=daily_41+ROOT
    apogee=6*3600+2*60+19
    result=mean+3600+10*60+53
    assert int(mean)==40*3600+35*60+19
    assert int(mean-apogee)==34*3600+33*60
    assert int(result)==41*3600+46*60+12
    return mean,mean-apogee,result,result-30*3600


def chart_windows(variant=False):
    # Six actual chart objects, not seven independent observations.
    # day offset from May 1, start and end of idealized double-hour, required general.
    return [('迟丙辰',12,11,13,'酉'),('宋代戊午',14,17,19,'酉'),
            ('仇粹言' if variant else '仇指南',15,9 if variant else 7,11 if variant else 9,'酉' if variant else '申'),
            ('宋己未',15,7,9,'酉'),('熊癸亥',19,11,13,'酉'),('迟丙子',32,17,19,'酉')]


def fits(t,variant=False):
    # A compatible unknown instant exists within each half-open window.
    # Old general before switch t, new general at/after t.
    return [name for name,d,a,b,g in chart_windows(variant)
            if (d*24+a<t if g=='酉' else d*24+b>t)]


def best_scores(variant=False):
    ends=sorted({d*24+x for _,d,a,b,_ in chart_windows(variant) for x in (a,b)})
    probes=[F(ends[0]-1),F(ends[-1]+1),*map(F,ends),
            *(F(a+b,2) for a,b in zip(ends,ends[1:]))]
    n=max(len(fits(t,variant)) for t in probes)
    return n, sorted({tuple(fits(t,variant)) for t in probes if len(fits(t,variant))==n})


def historical():
    print('mean winter approximation',mean_winter())
    print('Jan 1 mean, anomaly, true, palace arcsec',january_control())
    print('borrowed 1628 rate terms',borrowed_terms())
    print('new-law printed winter example',3*900+13*60+20,'report',3600+900+5*60+41)
    print('difference seconds',3600+900+5*60+41-(3*900+13*60+20))
    # Old model from 3013, hours from May 1, not independently rerun here.
    old_ingress=32*24+F('8.842964')
    new_approx=F((borrowed_terms()['小满']-datetime(1631,5,1)).total_seconds())/3600
    for variant in (False,True):
        print('variant',variant,'best',best_scores(variant))
        for name,t in [('旧入申',old_ingress),('旧入申次日',33*24),('新法借表小满',new_approx),('旧平中气',22*24+F('2.865'))]:
            print(name, len(fits(t,variant)),fits(t,variant))
    assert best_scores(False)[0]==5 and best_scores(True)[0]==6
    assert len(fits(old_ingress,False))==4
    # 12 degrees 45 arcminutes -> 51 minutes of local time.
    historical_lon=F(12)+F(45,60)
    assert historical_lon*4==51
    # Compare modern candidate locations only, not actual historical instruments.
    modern_lon=F('116.4')-F('104.066')
    print('historical longitudes difference minutes',historical_lon*4,'modern candidate',float(modern_lon*4))
    print('8.157036h requires lon displacement',float((17-F('8.842964'))*15))


def astronomy():
    import swisseph as s
    from scipy.optimize import brentq
    print('Swiss',s.version)
    for name,start,end,target in [('立夏',(1631,5,3),(1631,5,9),45),('小满',(1631,5,17),(1631,5,25),60),('芒种',(1631,6,2),(1631,6,10),75),('夏至',(1631,6,18),(1631,6,25),90)]:
        def lon(j):
            return (s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]-target+180)%360-180
        j=brentq(lon,s.julday(*start,0,s.GREG_CAL),s.julday(*end,0,s.GREG_CAL))
        print(name,'UT',s.revjul(j,s.GREG_CAL),'Beijing LMT',s.revjul(j+116.4/360,s.GREG_CAL),'LAT',s.revjul(j+116.4/360+s.time_equ(j),s.GREG_CAL),'EoT min',s.time_equ(j)*1440)
    flag,t=s.lun_eclipse_when(s.julday(1631,5,15,0,s.GREG_CAL),s.FLG_MOSEPH)
    print('eclipse flags',flag)
    for i,name in [(2,'umbral start'),(4,'total start'),(0,'maximum'),(5,'total end'),(3,'umbral end')]:
        j=t[i]
        print(name,'UT',s.revjul(j,s.GREG_CAL),'Beijing LAT',s.revjul(j+116.4/360+s.time_equ(j),s.GREG_CAL),'Chengdu LAT',s.revjul(j+104.066/360+s.time_equ(j),s.GREG_CAL))


if __name__=='__main__':
    historical()
    astronomy()
