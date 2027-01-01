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



def top(k,z):
    return move(z,1-int(k[2:]))



from collections import Counter
TARGETS=('辛未3','丙午11','甲子9','丙子3','丙子7','丙子11')


def audit():
    records={}
    totals={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            c=totals.setdefault(n,Counter())
            if '辰' in u:
                c['lesson']+=1
            if not known(w):
                c['missing']+=1
                continue
            if w[0]=='辰':
                c['first']+=1
                c['onLessons']+=int('辰' in u)
                c['direct']+=int('辰' in x)
            c['anywhere']+=int('辰' in u+w)
            c['triple']+=int('辰' in w)
        if k in TARGETS or t['S'][0]=='辰' or t['K'][0]=='辰':
            w=t['S']
            records[k]=dict(up=u,base=b,tables=t,generals=gods(k,w),gangSeat=seat(k,'辰'),
                            gangUp=[i+1 for i,z in enumerate(u) if z=='辰'],
                            gangTriple=[i+1 for i,z in enumerate(w) if z=='辰'],
                            fixed={p:gods(k,w,p) for p in 'ABC'} if k=='甲子9' else {})
    return dict(totals=totals,rows=records)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
