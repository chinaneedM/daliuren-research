"""Replay two Zengmen readings, retaining the different usages of liuhe."""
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


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in ['乙巳9','乙巳5','丁酉4','辛未5','戊戌11']:
            continue
        w=t['S']
        mask=E['flags'](k,w)
        hs={}
        for y in Z:
            ground=move(y,int(k[2:])-1)
            sense=1 if ground in '亥子丑寅卯辰' else -1
            hs[y]=''.join('贵蛇朱六勾青空白常玄阴后'[(sense*(Z.index(z)-Z.index(y)))%12] for z in w)
        actual={}
        for p in 'ABC':
            pair=L['PROFILES'][p].split()[L['ST'].index(k[0])]
            actual[p]=[hs[y] for y in pair]
            assert actual[p]==gods(k,w,p)
        rows[k]=dict(lessons=L['Q']['analyze'](k)['lessons'],readings=t,seats=mask['seats'],
                     crossed=[(Z.index(a)+Z.index(c))%12==1 for a,c in zip(b,x[::-1])],
                     pairUp=list(gods(k,x)),profiles=actual,allNobles=hs)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
