"""Annual historical audit for 1524 and 1599. No modern clock or ritual conventions."""
from datetime import date
from pathlib import Path
import runpy

D=runpy.run_path(str(Path(__file__).with_name('datong-dingyou-2964-r1.py')))
F=D['F']
Z=D['Z']
label=D['label']
NAMES='箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾'
WIDTH=list(map(F,('9.59 23.47 6.90 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 '
                  '11.08 16.50 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75 12.87 '
                  '9.56 16.40 5.48 6.27 17.95').split()))
PALACES='亥戌酉申未午巳辰卯寅丑子'
LIMITS=dict(zip(PALACES,zip('危奎胃毕井柳张轸氐尾斗女',map(F,('12.6491 1.7362 3.7456 6.8805 '
                  '8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 3.7685 2.0638').split())),strict=True))
# Columns in 2681. Integer boundary hypotheses, NOT default interpretations of the verses.
HYPOTHESES={'大统':None,'分野':[12,1,3,6,8,3,15,10,1,3,3,2],
            '歌':[13,2,4,7,9,4,15,10,2,3,4,2],'过宫':[12,0,3,6,8,3,14,9,1,2,3,0]}


def longitude(y):
    r=10-(y-1281)*F('.015')
    if F('5.4294')<=r<F('6.5137'):
        return 5+(r-F('5.4294'))/F('1.0843')
    return D['longitude'](y)


def positions(y,reverse=True):
    # Winter solstice before year y through next winter solstice.
    w=D['winter'](y)
    p,q=D['WINTER'],D['SUMMER']
    ts=[w,w+p,w+p+q,w+p+2*q,w+2*p+2*q]
    starts=list(map(int,ts))
    lengths=[b-a for a,b in zip(starts,starts[1:])]
    rates=[F('1.051085'),{93:F('.999703'),94:1}[lengths[1]],F('.951516'),
           {88:F('1.000505'),89:1}[lengths[3]],F('1.051085')]
    c=longitude(y)
    step=(D['SKY']+longitude(y+1)-c)/4
    ends=[c+i*step-(ts[i]%1)*r for i,r in enumerate(rates)]
    rows=[]
    for i,n in enumerate(lengths):
        k=[0,2,2,0][i]
        g=[D['curve'](a,k) for a in range(n+1)]
        adjust=(ends[i+1]-ends[i]-g[n])/n
        inc=[new-old+adjust for old,new in zip(g,g[1:])]
        if reverse and i in (1,3):
            inc.reverse()
        x=ends[i]
        for j,rate in enumerate(inc):
            rows.append((starts[i]+j,x,rate))
            x+=rate
        if x!=ends[i+1]:
            raise ArithmeticError('quarter did not close')
    return rows


def annual(y,model='大统',reverse=True):
    offsets=HYPOTHESES[model]
    tables=[positions(z,reverse) for z in (y,y+1)]
    events={}
    for index,(p,(star,offset)) in enumerate(LIMITS.items()):
        if offsets is not None:
            offset=offsets[index]
        target=sum(WIDTH[:NAMES.index(star)])+offset
        matches=[day+(target-x)/dx for day,x,dx in tables[int(p in '丑子')] if x<=target<x+dx]
        events[p],=matches
    return events


if __name__=='__main__':
    for y in (1524,1599):
        ref=annual(y)
        print(y,'大统')
        for p,t in ref.items():
            print(p,*label(t))
        for model in ('分野','歌','过宫'):
            other=annual(y,model)
            diffs=[other[p]-t for p,t in ref.items()]
            print(model,'同日',sum(int(t)==int(other[p]) for p,t in ref.items()),
                  '同刻',sum(label(t)==label(other[p]) for p,t in ref.items()),
                  '时差范围(h)',round(float(min(diffs)*24),3),round(float(max(diffs)*24),3))
