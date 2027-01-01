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
GROUP={'木':'亥卯未','火':'寅午戌','金':'巳酉丑','水':'申子辰'}
KIN={'木':'寅卯','火':'巳午','土':'辰戌丑未','金':'申酉','水':'子亥'}


def audit():
    rows={}
    ct=Counter()
    for k,b,u,x,t in entries():
        ph=PH[k[0]]
        y=seat(k,'辰')
        fixed='孟仲季'[(Z.index(y)+1)%3]
        w=GROUP.get(ph)
        relative='孟仲季'[w.index(y)] if w and y in w else ''
        kin=('同类' if y in KIN[ph] else '')+('墓' if y==TOMB[ph] else '')
        if k[0]=='丙' and k[1]=='子' or k in ['辛未3','丙午11','甲子9']:
            rows[k]=dict(seat=y,fixed=fixed,relative=relative,kin=kin,triple=t['S'],up=u)
        if w:
            ct['four']+=1
            ct['relative']+=int(bool(relative))
            ct['agree']+=int(relative==fixed)
            ct['kin']+=int(y in KIN[ph])
            ct['kinWang']+=int(y in KIN[ph] and relative=='仲')
        else:
            ct['soil']+=1
            ct['soilClassTomb']+=int(kin=='同类墓')
    return dict(rows=rows,counts=ct)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
