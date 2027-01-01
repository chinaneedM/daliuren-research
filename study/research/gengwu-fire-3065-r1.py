"""Gengwu. Keep chart, edition, general placement and fire slots separate."""
from pathlib import Path
import json
import runpy

X=runpy.run_path(str(Path(__file__).with_name('xing-orders-3064-r1.py')))
Z=X['Z']
G='贵蛇朱六勾青空白常玄阴后'


def shift(x,d):
    return Z[(Z.index(x)+d)%12]


def generals(d,gui):
    seat=shift(gui,-d)
    step=1 if seat in '亥子丑寅卯辰' else -1
    by_seat={shift(seat,i*step):g for i,g in enumerate(G)}
    top={x:by_seat[shift(x,-d)] for x in Z}
    # Independent lookup on heaven ring anchored at the noble.
    for x in Z:
        if top[x]!=G[((Z.index(x)-Z.index(gui))*step)%12]:
            raise ValueError((gui,d,x))
    return seat,top


def features(d,s,gui):
    seat,top=generals(d,gui)
    marks=''.join(top[x] for x in s)
    slots=[p for p,x in zip('初中末支',s+'午',strict=True) if x in '巳午']
    return dict(seat=seat,over_stem=seat=='申',marks=marks,fire_slots=''.join(slots),
                fire_count=len(slots)+sum(m in '蛇朱' for m in marks),
                direct_fire=sum(x in '巳午' for x in s),fire_triad=set(s)==set('寅午戌'),
                tail_wood_feeds_first=s[0]=='午' and s[-1] in '寅卯')


def audit():
    books=X['tables']()
    rows={}
    for j in range(1,13):
        key='庚午'+str(j)
        d=(1-j)%12
        q=X['Q']['analyze'](key)
        first,third=shift('申',d),shift('午',d)
        if q['lessons']!=[first+'庚',shift(first,d)+first,third+'午',shift(third,d)+third]:
            raise ValueError(key)
        words={n:t[key] for n,t in books.items()}
        variants={s:{g:features(d,s,g) for g in '丑未'} for s in sorted(set(words.values()))
                  if X['D']['kind'](s)=='三支'}
        rows[key]=dict(delta=d,wu_seat=shift('午',-d),lessons=q['lessons'],readings=words,
                       depths=q['depths'],variants=variants)
    return dict(day_night={'A':'丑未','B':'未丑','C':'丑未'},rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
