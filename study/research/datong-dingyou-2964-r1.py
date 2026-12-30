"""Two held-out passage labels. Exact fractions, local historical coordinate only."""
from datetime import date
from fractions import Fraction as F

# Scope of the small lookup table in this study.
YEAR=F('365.2425')
SKY=F('365.2575')
WINTER=F('88.909225')
SUMMER=F('93.712025')
BASE=date(1280,12,21).toordinal()
Z='子丑寅卯辰巳午未申酉戌亥'
B={'亥': F('9.59')+F('23.47')+F('6.90')+F('11.12')+F('9.0075')+F('12.6491'),
   '未': F('9.59')+F('94.1075')+F('83.95')+F('8.3494')}


def winter(y):
    return BASE+F('0.06')+(y-1281)*YEAR


def longitude(y):
    # Yuan shi 54, yellow/equatorial table row 4. Never extrapolate.
    r=10-(y-1281)*F('.015')
    if not F('4.3445')<=r<F('5.4294'):
        raise ValueError('outside row 4')
    return 4+(r-F('4.3445'))/F('1.0849')


def curve(n,i):
    if i==0:
        return n+F(n*(5133200-24600*n-31*n*n),10**8)
    if i==2:
        return n-F(n*(4870600-22100*n-27*n*n),10**8)
    raise ValueError(i)


def segment(y,i):
    w=winter(y)
    ts=(w,w+WINTER,w+WINTER+SUMMER,w+WINTER+2*SUMMER,w+YEAR)
    N=[int(b)-int(a) for a,b in zip(ts,ts[1:])]
    rates=(F('1.051085'),{93:F('.999703'),94:1}[N[1]],F('.951516'),{88:F('1.000505'),89:1}[N[3]])
    Y=longitude(y)
    q=(SKY+longitude(y+1)-Y)/4
    def start(j):
        return Y+j*q-(ts[j]%1)*rates[j]
    d=(start(i+1)-start(i)-curve(N[i],i))/N[i]
    return int(ts[i]),[start(i)+curve(n,i)+n*d for n in range(N[i]+1)]


def passage(y,palace):
    i={'亥':0,'未':2}[palace]
    day,values=segment(y,i)
    b=B[palace]
    matches=[n for n,(lo,hi) in enumerate(zip(values,values[1:])) if lo<=b<hi]
    n,=matches
    return day+n+(b-values[n])/(values[n+1]-values[n])


def alternative_rate(y,palace):
    """Keep night positions, change only the rate in the final division."""
    i={'亥':0,'未':2}[palace]
    t=passage(y,palace)
    day,values=segment(y,i)
    n=int(t)-day
    return int(t)+(B[palace]-values[n])/(curve(n+1,i)-curve(n,i))


def regular(y,palace):
    return winter(y)+YEAR*{'亥':4,'未':12}[palace]/24


def label(t):
    # 24 equal halves, four full ke followed by a short final ke.
    d=int(t)
    h=int(24*(t%1))
    k=int(100*(t%1-F(h,24)))
    sex=(d-BASE+55)%60
    return (date.fromordinal(d).isoformat(),'甲乙丙丁戊己庚辛壬癸'[sex%10]+Z[sex%12],
            Z[((h+1)//2)%12]+('初' if h%2 else '正')+'初一二三四'[k])


def interval(t):
    h=int(24*t)
    hour=F(h,24)
    start=hour+F(int((t-hour)*100),100)
    return start,min(hour+F(1,24),start+F(1,100))


if __name__=='__main__':
    print('界',B)
    for y in (1594,1597,1599):
        for p in '亥未':
            t=passage(y,p)
            u=regular(y,p)
            lo,hi=interval(t)
            print(y,p,'过宫',label(t),'本刻内分数',float((t-lo)/(hi-lo)),'平气',label(u),
                  '相差历日',int(t)-int(u),'时距(日)',float(t-u),'距刻首(等长秒)',float((t-lo)*86400),
                  '只换末步日率之差(等长秒)',float((alternative_rate(y,p)-t)*86400))
    for p in '亥未':
        print(p,'两年整730日外刻数',float((passage(1599,p)-passage(1597,p)-730)*100))
