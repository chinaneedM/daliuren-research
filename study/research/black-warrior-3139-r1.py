"""Bifa 39. Separate a general's actual branch, seat, and fixed home."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    t=L['X']['tables']()
    joins={}
    relief={}
    ding={}
    earth={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        d=int(k[2:])-1
        wander='丑子寅巳申'[S['ST'].index(g)%5]
        z=S['shift']('亥',-d)
        for i,h in enumerate('昼夜'):
            x,sign=E['T']['mount'](k,i,'A','玄')
            seat=S['shift'](x,d)
            tag=k+h
            if (Z.index(x)+Z.index(seat))%12==1:
                joins[tag]=dict(branch=x,seat=seat,turn=sign,wander=wander)
            if x==S['shift'](b,3-S['ST'].index(g)):
                ding[tag]=x+seat
            if S['relations'](z,x)=='克' or S['relations'](z,'亥')=='克':
                relief[tag]=dict(z=z,actual=x,actual_hit=S['relations'](z,x)=='克',
                                 water_hit=S['relations'](z,'亥')=='克')
        if g in '壬癸':
            rows={n:r[k] for n,r in t.items() if L['X']['D']['kind'](r[k])=='三支' and set(r[k])<=set('辰戌丑未')}
            if rows:
                top=''.join(q[0] for q in L['Q']['analyze'](k)['lessons'])
                earth[k]=dict(words=rows,tops=top,metal=sum(x in '申酉' for x in top),
                              on_day=xy[0],hour_pair=E['T']['D']['A']['gods'](k,top))
    return dict(joins=joins,ding=ding,relief=relief,earth=earth)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
