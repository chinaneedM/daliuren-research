"""Invert a printed calendar label without using any numerical palace boundary."""
import runpy
from datetime import date
from pathlib import Path

A=runpy.run_path(str(Path(__file__).with_name('datong-calendar-2965-r1.py')))
F=A['F']
# 1524: SESSION-2867. Three uncertain ke intentionally left unspecified.
# 1599: the Korean photo independently supplies the ke for the 4th leap month.
OBS={
 1524: dict(zip(A['PALACES'],[
  ('02-25','丁丑','申初'),('03-29','庚戌','寅正二'),('04-30','壬午','亥初一'),
  ('05-31','癸丑','亥初初'),('06-30','癸未','午正初'),('07-30','癸丑','辰初初'),
  ('08-30','甲申','酉初初'),('10-02','丁巳','未初'),('11-03','己丑','辰初二'),
  ('12-02','戊午','辰正'),('12-29','乙酉','巳初一'),('01-25','壬子','亥正二')],strict=True)),
 1599: {'申':('06-02','戊子','寅初二')}
}


def observation(year,palace):
    md,sex,reading=OBS[year][palace]
    d=date.fromisoformat(str(year+int(md.startswith('01')))+'-'+md).toordinal()
    if A['label'](F(d))[1]!=sex:
        raise ValueError((d,sex))
    h=(2*A['Z'].index(reading[0])-(reading[1]=='初'))%24
    t=d+F(h,24)
    if len(reading)==2:
        return t,t+F(1,24)
    k='初一二三四'.index(reading[2])
    return t+F(k,100),min(t+F(k+1,100),t+F(1,24))


def invert(year,palace):
    # Star name shared by the candidates. Never pass the disputed numeric coordinate.
    star=A['LIMITS'][palace][0]
    base=sum(A['WIDTH'][:A['NAMES'].index(star)])
    a,b=observation(year,palace)
    grid=A['positions'](year+int(palace in '丑子'))
    day,x,rate=next(row for row in grid if row[0]==int(a))
    return x+(a-day)*rate-base,x+(b-day)*rate-base


def window(palace):
    bounds=[invert(y,palace) for y in OBS if palace in OBS[y]]
    return max(a for a,b in bounds),min(b for a,b in bounds)


def shifts(model):
    offsets=A['HYPOTHESES'][model]
    return [(a-n,b-n) for (a,b),n in zip(map(window,A['PALACES']),offsets,strict=True)]


def maximum_overlap(model):
    rows=shifts(model)
    # Any maximum occurs at a lower endpoint for half-open intervals.
    return max(sum(a<=t<b for a,b in rows) for t,_ in rows)


if __name__=='__main__':
    for j,p in enumerate(A['PALACES']):
        a,b=window(p)
        print(p,A['LIMITS'][p][0],round(float(a),6),round(float(b),6),'候选',float(A['LIMITS'][p][1]))
    for model in ('分野','歌','过宫'):
        rows=shifts(model)
        print(model,'允许整数本身、以整数起的一度区间、就近一度区间、统一偏移的最大命中',
              sum(a<=0<b for a,b in rows),sum(a<1 and b>0 for a,b in rows),
              sum(a<F(1,2) and b>F(-1,2) for a,b in rows),maximum_overlap(model))
