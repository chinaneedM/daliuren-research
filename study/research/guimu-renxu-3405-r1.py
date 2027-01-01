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

P=runpy.run_path(str(Path(__file__).with_name('paired-age-3373-r1.py')))
cycle=P['cycle']
annual=P['annual']


def audit():
    k,b,u,x,t=next(e for e in entries() if e[0]=='壬戌6')
    f=t['S']
    assert top(k,'巳')=='子'
    support={}
    for p in 'ABC':
        support[p]=dict(word=gods(k,f,p),gates=gods(k,'辰戌',p),all=gods(k,Z,p))
    groups={}
    for mode in ('fixed','xun'):
        g={}
        for sex,idx,z in [('男',24,'酉'),('女',27,'卯')]:
            ages=[i for i in range(1,61) if annual((idx+i-1)%60,i,sex,mode=='xun')==[cycle(idx),z]]
            g[sex]=dict(ages=ages,years=[cycle(idx+a-1) for a in ages])
        options={}
        for a in (0,1):
            for d in (0,1):
                m={cycle(24+i-1+a) for i in g['男']['ages']}
                w={cycle(27+i-1+d) for i in g['女']['ages']}
                options[str(a)+str(d)]=sorted(m&w)
        groups[mode]=dict(individual=g,shared=options)
    return dict(up=u,base=b,tables=t,wordSeats=E['flags'](k,f),gates=E['flags'](k,'辰戌'),
                supports=support,groups=groups)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
