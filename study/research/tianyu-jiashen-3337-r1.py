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

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k[2:]!='8':
            continue
        a=L['Q']['analyze'](k)
        rows[k]=dict(up=u,lessons=a['lessons'],raw=a['raw'],eligible=a['eligible'],tables=t,
                     wood=PH[k[0]]=='木',stemAbove=u[0],tied=BIRTH[PH[k[0]]]==seat(k,'辰'),
                     firstIfLessonOne=u[0]+move(u[0],5)+move(u[0],10))
    by={}
    for table in 'KTDFSY':
        s={k:x for k,x in rows.items() if x['tables'][table]=='未子巳'}
        by[table]=dict(triple=list(s),withTie=[k for k,v in s.items() if v['tied']],
                       unread=[k for k,v in rows.items() if not known(v['tables'][table])])
    return dict(rows=rows,by=by)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
