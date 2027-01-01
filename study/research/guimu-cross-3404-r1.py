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


def hit(a,b):
    return r(a,b)=='克'


def code(k,w,gs):
    ground=''.join(seat(k,z) for z in w)
    upper=''.join(HOME[g] for g in gs)
    return {key:''.join(str(int(hit(a,b))) for a,b in zip(s,t))
            for key,s,t in [('lower',ground,w),('outer',upper,w),('inner',w,upper)]}

def audit():
    rows={}
    counts=Counter()
    for k,b,u,x,t in entries():
        tm=''.join(TOMB[PH[z]] for z in k[:2])
        below=''.join(seat(k,z) for z in b)
        flags=dict(stem=x[0]==tm[0],atBranch=x[1]==tm[0],cover=x==tm,sit=below==tm,
                   crossUp=x==tm[::-1],crossDown=below==tm[::-1])
        counts.update({a:int(v) for a,v in flags.items()})
        counts['common']+=int(flags['crossUp'] and flags['crossDown'])
        if flags['crossUp'] or flags['crossDown'] or k in ('壬申8','丁卯6','壬寅8'):
            rows[k]=dict(up=u,base=b,tm=tm,below=below,flags=flags,tables=t,gods=gods(k,t['S']),profiles={p:gods(k,t['S'],p) for p in 'ABC'})
    return dict(rows=rows,counts=counts)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
