"""Bifa 85. Compare the upper branch and the general as sources of restraint."""
from pathlib import Path
import json
import runpy

L=runpy.run_path(str(Path(__file__).with_name('harmony-general-3074-r1.py')))
S=runpy.run_path(str(Path(__file__).with_name('sheng-bai-3069-r1.py')))
ELEMENT=dict(zip('贵蛇朱六勾青空白常玄阴后','土火火木土木土金土水金水'))
G=S['E']
OVER=S['Q']['CONQUERS']
TARGET=['甲子6','乙巳5','乙未5']


def gods(k,word,profile='A'):
    return [L['mounts'](k,word,g)['word'] for g in L['PROFILES'][profile].split()[L['ST'].index(k[0])]]


def row(k,s):
    p=s[0]
    d=1-int(k[2:])
    seat=L['MOVE'](p,-d)
    home_top=L['MOVE'](p,d)
    gs=gods(k,s)
    return dict(word=s,seat=seat,home_top=home_top,day_night=gs,
                grave=S['stage'](p,seat)=='墓',day_grave=S['stage'](k[0],seat)=='墓',
                home_attack=OVER[G[home_top]]==G[p],seat_attack=OVER[G[seat]]==G[p],
                day_attack=OVER[ELEMENT[gs[0][0]]]==G[p],night_attack=OVER[ELEMENT[gs[1][0]]]==G[p])


def audit():
    books=L['X']['tables']()
    out={}
    for name,t in books.items():
        cards={k:row(k,s) for k,s in t.items() if L['X']['D']['kind'](s)=='三支'}
        grave={k:c for k,c in cards.items() if c['grave']}
        out[name]=dict(count=len(grave),
              home=sorted(k for k,c in grave.items() if c['home_attack']),
              day=sorted(k for k,c in grave.items() if c['day_attack']),
              night=sorted(k for k,c in grave.items() if c['night_attack']),
              examples={k:cards.get(k,dict(word=t[k])) for k in TARGET+['癸酉8','丙戌5']})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
