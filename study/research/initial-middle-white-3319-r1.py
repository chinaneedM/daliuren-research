"""Check the relaxed middle-slot reading and record confounding endpoint orders."""
from collections import Counter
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


def end(g):
    return {'六后':'狡童','后六':'泆女'}.get(g[::2],'')


def regular(w,d):
    return all(move(a,d)==b for a,b in zip(w,w[1:]))

OBS={
    '甲子5':(179,'狡童泆女'),
    '乙丑9':(474,'狡童'),
    '己巳5':(1412,'泆女'),
    '己巳9':(1484,'泆女'),
    '庚午5':(1600,''),
    '辛未9':(1852,''),
    '甲戌5':(2496,''),
    '戊寅5':(3262,'泆女'),
    '甲申5':(4719,'狡童'),
    '丁亥10':(5519,''),
    '己丑5':(5848,''),
    '己丑9':(5908,''),
    '庚寅5':(6028,'狡童'),
    '辛卯9':(6278,'泆女'),
    '甲午5':(6876,'狡童'),
    '乙未5':(7093,'淫泆'),
    '丙申5':(7312,''),
    '甲辰5':(9041,'狡童'),
    '乙巳9':(9364,''),
    '己酉5':(10105,''),
    '甲寅5':(10977,'狡童'),
    '丙辰5':(11327,''),
    '戊午5':(11862,'狡童'),
    '己未5':(12128,'狡童'),
}


def audit():
    rows={}
    stats={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            g=gods(k,w)
            if '六后白' not in g:
                continue
            i=g.index('六后白')
            line,title=OBS[k]
            j=rows.setdefault(k,dict(line=line,title=title,time='昼夜'[i],up=u,tables={}))
            j['tables'][n]=dict(w=w,other=g[1-i],portal=w[0] in '卯酉',direct=w[0] in x,
                                regular=regular(w,1-int(k[2:])))
            tag='alsoTerminal' if end(g[1-i]) else 'noTerminal'
            c=stats.setdefault(n,{}).setdefault(tag,Counter())
            c[title or '未列']+=1
    assert rows.keys()==OBS.keys()
    return dict(stats=stats,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
