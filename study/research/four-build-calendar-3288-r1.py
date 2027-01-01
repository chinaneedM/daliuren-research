"""Modern calendar controls only. Solar terms are civil dates from HKO annual tables."""
from datetime import date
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


G='甲乙丙丁戊己庚辛壬癸'
# date, opening solar term, middle solar term, lunar date, divination hour
CASES=[('1990-01-08',5,20,'十二月十二','巳'),('2031-01-24',5,20,'正月初二','丑'),
       ('2044-08-24',7,22,'闰七月初二','酉')]


def cycle(n):
    return G[n%10]+Z[n%12]


def jdn(t):
    a=(14-t.month)//12
    y=t.year+4800-a
    m=t.month+12*a-3
    return t.day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045


def audit():
    result={}
    index={k:(u,t) for k,b,u,x,t in entries()}
    for iso,start,mid,lunar,h in CASES:
        t=date.fromisoformat(iso)
        assert t.month in [1,8] and t.day>start and t.day!=mid
        y=t.year-int(t.month==1)
        year=cycle(y-1984)
        monthNo=(t.month-2)%12
        month=G[(G.index(year[0])*2+2+monthNo)%10]+Z[(2+monthNo)%12]
        day=cycle((t-date(2000,1,7)).days)
        assert day==cycle(jdn(t)+49)
        hour=G[(2*G.index(day[0])+Z.index(h))%10]+h
        four=year[1]+month[1]+day[1]+h
        variants={}
        for c in (1,2):
            general=Z[(c-Z.index(month[1]))%12]
            k=day+str(1+(Z.index(h)-Z.index(general))%12)
            u,table=index[k]
            variants[str(c)]=dict(general=general,key=k,up=u,upper=set(four)<=set(u),
                                  lesson=set(four)<=set(u+day[1]),tables=table,
                                  covered=[n for n,w in table.items() if known(w) and set(four)<=set(w)])
        result[iso]=dict(lunar=lunar,terms=[start,mid],jdn=jdn(t),pillars=[year,month,day,hour],
                         four=four,byMiddle=1 if t.day>mid else 2,variants=variants)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
