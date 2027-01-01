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
    totals={}
    rows={}
    for k,b,u,x,t in entries():
        for n,w in t.items():
            if not known(w):
                continue
            c=totals.setdefault(n,Counter())
            for i,gs in enumerate(gods(k,w)):
                d=code(k,w,gs)
                for key,s in d.items():
                    c[key+'First']+=int(s[0])
                    c[key+'Each']+=int(s=='111')
                    c[key+'Any']+=int('1' in s)
                full=[k1 for k1,v in d.items() if v=='111']
                c['multiple']+=int(len(full)>1)
                if full and n=='S':
                    rows[k+'昼夜'[i]]=dict(up=u,w=w,g=gs,code=d,full=full)
    patterns={}
    for dr in [-1,1]:
        c=Counter()
        for start in range(12):
            for a in Z:
                for step in range(12):
                    w=''.join(move(a,i*step) for i in range(3))
                    gs=''.join(list(HOME)[(start+dr*i*step)%12] for i in range(3))
                    for key,src,dst in [('inner',w,[HOME[g] for g in gs]),('outer',[HOME[g] for g in gs],w)]:
                        if all(hit(x1,y1) for x1,y1 in zip(src,dst)):
                            c[key+str(step)]+=1
        patterns[str(dr)]=c
    return dict(totals=totals,rows=rows,patterns=patterns)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
