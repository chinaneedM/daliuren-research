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

HEADS={'戊辰8':[1210,'飞魂'],'乙亥10':[2772,'飞魂'],'己卯5':[3510,'飞魂'],'庚午11':[1684,'飞魄']}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in HEADS:
            continue
        w=t['S']
        cases=[]
        for m in range(1,13):
            c=config(k,m)
            v=month(m)
            f,a,l=v['飞魂'],v['丧魄'],v['生气']
            c.update(fly=f,loss=a,life=l,first=w[0]==f,flyIn=f in w,lossIn=a in w,
                     tigerIn=c['z'] in w,noLife=l not in w,noLifePlus=l not in u+w,
                     flyTiger=f==c['z'],flySeat=seat(k,f),on=f in x,
                     spread=len(set(w))==3 and all(move(z,1) not in w for z in w))
            c['extra']=c['rev'] and c['tigerIn'] and c['noLife'] and c['spread']
            cases.append(c)
        rows[k]=dict(head=HEADS[k],base=b,up=u,word=w,cases=cases)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
