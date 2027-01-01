"""Bifa 89. Distinguish day-derived, month-derived and supplied positions."""
from pathlib import Path
import json
import runpy

W=runpy.run_path(str(Path(__file__).with_name('five-war-3079-r1.py')))
F=runpy.run_path(str(Path(__file__).with_name('fuyin-xing-3062-r1.py')))
Z=W['Z']
FIRST='壬辰 戊午 丙辰 甲寅 庚申 癸未 癸丑 己酉 辛亥'.split()
YEAR='乙酉 己丑 癸巳 乙卯 己未 癸亥'.split()


def positions(word,u):
    return ''.join(p for p,c in zip('干支初中末',word) if c==u)


def ding(day):
    return W['MOVE'](day[1],3-F['G'].index(day[0]))


def post(b):
    return F['opposite'](next(x[0] for x in ('寅午戌','巳酉丑','申子辰','亥卯未') if b in x))


def horse(m):
    return W['MOVE']('午',2*(m-1))


def audit():
    rows={}
    doubles=[]
    for i,day in enumerate(F['DAYS']):
        k=day+'1'
        word=W['L']['tops'](k)+F['attestations']()[day]
        a,b=ding(day),post(day[1])
        if a!=F['DAYS'][i//10*10+3][1] or b!='寅亥申巳'[i%4]:
            raise ValueError(day)
        rows[day]=dict(word=word,ding=a,post=b,ding_positions=positions(word,a),
            post_positions=positions(word,b),month_positions=[positions(word,horse(m)) for m in range(1,13)])
        if a==b:
            doubles.append(day)
    extras={}
    for k in ['甲子12','癸亥9']:
        xy=W['L']['tops'](k)
        extras[k]=dict(xy=xy,ding=ding(k[:2]),post=post(k[1]),earth=W['MOVE'](xy[0],int(k[2:])-1),
            triples={n:v[k] for n,v in W['L']['X']['tables']().items()})
    pairs={}
    for m in range(1,13):
        for i,day in enumerate(F['DAYS']):
            a,b=ding(day),horse(m)
            f=(Z.index(b)-Z.index(a))%12+1
            r=(Z.index(a)-Z.index(b))%12+1
            if f==r or W['MOVE'](b,1-f)!=a or W['MOVE'](a,1-r)!=b:
                raise ValueError((day,m))
            pairs.setdefault(str(f)+'/'+str(r),0)
            pairs[str(f)+'/'+str(r)]+=1
    return dict(rows=rows,doubles=doubles,extra=extras,pairs=pairs)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
