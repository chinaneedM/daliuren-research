from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('pohua-example-3360-r1.py')))
Z=P['Z']
move=P['move']
tiger=P['tiger']
seat=P['seat']
take=P['take']
entries=P['entries']
gods=P['gods']
MONTHS=P['MONTHS']
PROFILES=P['PROFILES']

month=runpy.run_path(str(Path(__file__).with_name('soul-months-3363-r1.py')))['month']


def config(k,m,p='A',j=None):
    j=move('子',-m) if j is None else j
    h=seat(k,j)
    i=int(h not in '卯辰巳午未申')
    g=take(k,p,i)
    q=seat(k,g)
    z=tiger(k,p,i)
    rev=q in '巳午未申酉戌'
    assert gods(k,move(g,-1 if rev else 1),p)[i]=='蛇'
    return dict(m=m,j=j,h=h,i=i,g=g,q=q,rev=rev,z=z,y=seat(k,z))


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k[:2]!='乙亥':
            continue
        h='卯'
        j=P['jia'](k,h)
        a=config(k,1,j=j)
        assert a['h']==h
        w=t['S']
        imgs=[u=='子申未卯',w=='未卯亥',gods(k,w)[0]=='白六后',a['z']=='未' and a['y']=='亥']
        rows[k]=dict(up=u,tables=t,tiger=a,checks=imgs,
                     jiaHai=x[1]=='未',initial=w[0]=='未',firstGods=gods(k,w),
                     fixedHour={p:config(k,1,p,j) for p in PROFILES},
                     yearTiger=move('亥',-4),month=month(1),
                     oldCart=w[0]==month(1)['丧车'],chapterCart=w[0]==month(1)['丧魂'])
    return dict(rows=rows,match=[k for k,v in rows.items() if all(v['checks'])],
                initials=[k for k,v in rows.items() if v['initial']])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
