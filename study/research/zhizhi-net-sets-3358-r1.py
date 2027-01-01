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

TITLE=runpy.run_path(str(Path(__file__).with_name('zhizhi-net-index-3355-r1.py')))['HITS']

NAMES=['天网','天罗','地网','罗网']


def audit():
    rows={}
    allCounts={}
    for k,b,u,x,t in entries():
        word=t['S']
        label=next((m for m in NAMES if m in TITLE.get(k,'')),'')
        f=move(b[0],1)
        g=move(b[1],1)
        h=move(f,6)
        tests=dict(selfFront=x==f+g,cross=b[0]!=b[1] and x==g+f,
                   attack=r(word[0],k[0])=='克',stemFront=word[0]==f,
                   stemOpposite=word[0]==h,branchFront=word[0]==g,
                   fixed=word[0] in '辰戌',ownTomb=u[0]==TOMB[PH[k[0]]])
        if label:
            rows[k]=dict(label=label,base=b,up=u,triple=word,front=f+g,opposite=h,tests=tests,
                         firstAttack={a:(r(w[0],k[0])=='克' if w[0] in Z else None) for a,w in t.items()},
                         hours=''.join(z for z in Z if r(z,k[0])=='克') if tests['attack'] else '')
        for m in ['',*NAMES]:
            if m and m!=label:
                continue
            v=allCounts.setdefault(m,{q:0 for q in ['n',*tests]})
            v['n']+=1
            for q,bv in tests.items():
                v[q]+=int(bv)
    return dict(counts=allCounts,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
