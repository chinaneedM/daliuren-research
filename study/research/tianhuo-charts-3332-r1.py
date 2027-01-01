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

G='甲乙丙丁戊己庚辛壬癸'
H=L['Q']['HOMES']


def previous(k):
    return G[G.index(k[0])-1]+move(k[1],-1)


def features(k):
    a,b=k[:2]
    c,d=previous(k)
    shift=1-int(k[2:])
    return dict(stem=move(H[c],shift)==H[a],branch=move(d,shift)==b,
                reverseStem=move(H[a],shift)==H[c],reverseBranch=move(b,shift)==d)

OBS={'甲申':('卯辰酉戌','',''),'乙酉':('午申亥丑','申戌子','贵阴常')}


def audit():
    plates=list(entries())
    result={}
    for day,(up,w,label) in OBS.items():
        rows={}
        for k,b,u,x,t in plates:
            if k[:2]!=day:
                continue
            p=previous(day)
            tr=t['S']
            a=H[day[0]]
            c=H[p[0]]
            initial=tr[0]
            pos=[j+1 for j,z in enumerate(u) if z==initial]
            v=features(k)
            rows[k]=dict(up=u,tables=t,position=pos,flags=v,dayNight=gods(k,tr),
                         onOldStem=move(c,1-int(k[2:])),onNewStem=u[0],newBranchSeat=move(day[1],int(k[2:])-1),
                         hits=dict(newHome=initial==a,oldHome=initial==c,oldBranch=initial==p[1],
                                   newBranch=initial==day[1]),
                         hourIfZi=move('子',int(k[2:])-1),
                         checks=dict(lessons=u==up,**(dict(transmissions=tr==w,
                                   night=gods(k,tr)[1]==label,hour=move('戌',1-int(k[2:]))=='子') if w else {})))
        solve={a:[k for k,o in rows.items() if o['checks'][a]] for a in rows[day+'1']['checks']}
        result[day]=dict(previous=previous(day),solve=solve,variants=rows)
    return result


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
