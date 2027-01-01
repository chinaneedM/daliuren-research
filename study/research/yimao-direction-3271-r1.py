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

X=runpy.run_path(str(Path(__file__).with_name('virtue-and-penalty-3267-r1.py')))
ST='甲乙丙丁戊己庚辛壬癸'


def info(k):
    d=(1-int(k[2:]))%12
    start=move(k[1],-ST.index(k[0]))
    end=move(start,9)
    black=[Z[w.index('玄')] for w in gods(k,Z)]
    return d,start,end,black


def gates(k,w,i):
    d,start,end,black=info(k)
    top=move(start,d)
    a=w[0]
    return ''.join(n for n,ok in zip('ABC',(a==top==end,a==start==black[i],
                                            a==top==black[i])) if ok)


def audit():
    out={}
    matches=[]
    for k,b,u,x,t in entries():
        if k[:2]!='乙卯':
            continue
        d,s,e,wx=info(k)
        sides={}
        for i,y in enumerate(wx):
            v=move(y,d)
            flags=dict(yang=y,seat=move(y,-d),yin=v,yinSeat=move(v,-d),
                       degree=move(y,-3),relation=r(v,y),
                       gates={n:gates(k,w,i) for n,w in t.items() if known(w)})
            sides['昼夜'[i]]=flags
            if y=='卯' and flags['seat']=='戌' and v=='申':
                matches.append(k+'昼夜'[i])
        out[k]=dict(start=s,end=e,upper=u,trans=t,side=sides,atNoon=move('午',d))
    return dict(matches=matches,rows=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
