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

TEXT=['酉甲','辰酉','亥辰','午亥']
UP=''.join(c[0] for c in TEXT)
GENERAL='朱玄勾后'
TRIPLE='酉辰亥'


def audit():
    hits={}
    inv={a:[] for a in 'KTDFSY'}
    byUp=[]
    for k,b,u,x,t in entries():
        a=L['Q']['analyze'](k)
        if a['lessons']==TEXT:
            byUp.append(k)
        for key,w in t.items():
            if w==TRIPLE:
                inv[key].append(k)
        if k[0]!='甲' or k[2:]!='6':
            continue
        obs={p:gods(k,UP,p)[1] for p in 'ABC'}
        chk=dict(day=k[:2]=='甲寅',lessons=a['lessons']==TEXT,triple=t['S']==TRIPLE,
                 stemPair=a['lessons'][:2]==TEXT[:2],branchPair=a['lessons'][2:]==TEXT[2:],
                 generalsOnPrint=obs['A']==GENERAL,generalsOnDerived=gods(k,u)[1]==GENERAL)
        hits[k]=dict(up=u,lessons=a['lessons'],raw=a['raw'],eligible=a['eligible'],
                     tables=t,printed=obs,derived=gods(k,u)[1],checks=chk,
                     nightTriple=gods(k,t['S'])[1],dayFront=move(b[0],1),
                     oppositeFront=move(b[0],7),branchFront=move(k[1],1))
    return dict(exact=byUp,byTriple=inv,candidates=hits)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
