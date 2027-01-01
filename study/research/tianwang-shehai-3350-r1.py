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

OBS=['午庚','辰午','寅辰','子寅']


def audit():
    matches=[]
    rows={}
    for k,b,u,x,t in entries():
        a=L['Q']['analyze'](k)
        if a['lessons']==OBS:
            matches.append(k)
        if k[0]!='庚' or k[2:]!='3':
            continue
        calls={}
        for n,w in t.items():
            if not known(w):
                calls[n]=None
                continue
            calls[n]=dict(initial=w[0],general=gods(k,w)[0],both=r(w[0],'庚')==r('午','庚')=='克',
                          reinforces=r(w[2],w[0])=='生',controls=r(w[2],w[0])=='克')
        rows[k]=dict(lessons=a['lessons'],layer=a['layer'],raw=a['raw'],eligible=a['eligible'],
                     marks=a['marks'],depths=a['depths'],rankFirst=a['rank_first'],
                     depthFirst=a['depth_after_parity'],tables=t,views=calls,
                     generals={p:gods(k,'午辰寅',p)[0] for p in 'ABC'},lessonGenerals=gods(k,u)[0])
    variants={}
    homes=L['Q']['HOMES']
    for start in [False,True]:
        for end in [False,True]:
            for stems in [False,True]:
                hits={}
                for z,ground in [('午','申'),('寅','辰')]:
                    cells=[move(ground,i) for i in range(int(not start),11 if end else 10)]
                    assert move(ground,10)==z
                    candidates=[a for p in cells for a in [p]+[g for g,h in homes.items() if stems and h==p]]
                    hits[z]=''.join(x for x in candidates if r(z,x)=='克')
                variants[f'{int(start)}{int(end)}{int(stems)}']=hits
    return dict(matches=matches,rows=rows,variants=variants)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
