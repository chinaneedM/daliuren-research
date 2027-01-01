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
    k,b,u,x,t=next(e for e in entries() if e[0]=='己卯5')
    w=t['S']
    out=[]
    for m in range(1,13):
        v=month(m)
        for offset in range(-1,2):
            c=config(k,m,j=move('子',-m+offset))
            f,a=v['飞魂'],v['丧魄']
            dominant='木火金水'[(m-1)//3]
            phase='木火土金水'
            state='旺相死囚休'[(phase.index(P['PH'][c['z']])-phase.index(dominant))%5]
            c.update(wang=dominant,state=state,offset=offset,fly=f,loss=a,flyFirst=f==w[0],lossFirst=a==w[0],
                     tigerFirst=c['z']==w[0],flyTiger=c['z']==f,lossTiger=c['z']==a,
                     flyAbove=seat(k,f),lossAbove=seat(k,a),
                     flyAt=f in x,lossAt=a in x,flyIn=f in w,lossIn=a in w,
                     flyOpposite=move(f,6) in w,lossOpposite=move(a,6) in w,
                     monthlyDeath=c['z'] in v['死神']+v['死气'],
                     lifeAbsent=v['生气'] not in w,yearIfTiger=c['y'])
            assert not c['rev'] and c['z'] in w
            out.append(c)
    return dict(lessons=u,base=b,word=w,configs=out,
                strict=[c['m'] for c in out if c['offset']==0 and c['flyFirst'] and c['flyTiger']],
                loose=[c['m'] for c in out if c['offset']==0 and c['flyIn'] and c['lossIn']])


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
