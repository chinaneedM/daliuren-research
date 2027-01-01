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

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
WAYS={'直':'','五':'奎井张翼氐','六':P['HOLD']}


def audit():
    s=['丙寅','丁卯','戊辰','己巳','庚午']
    index={k:(u,t) for k,b,u,x,t in entries()}
    rows=[]
    for day,name in enumerate(s,1):
        for j in '戌酉':
            shift=Z.index(j)-Z.index('卯')
            k=name+str(1+(-shift)%12)
            up,t=index[k]
            variants={}
            for label,hold in WAYS.items():
                star,z=P['predict'](hold)[2,day]
                y=move(z,-shift)
                variants[label]=dict(star=star,z=z,seat=y,overLi=y=='寅',overToday=y==name[1],
                        overPrevious=y==move(name[1],-1),initial=z==t['S'][0],inside=z in t['S'])
            rows.append(dict(day=day,k=k,general=j,aboveLi=move('寅',shift),up=up,tables=t,moon=variants))
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
