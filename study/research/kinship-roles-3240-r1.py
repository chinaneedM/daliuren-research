"""Do not silently collapse branch sex, stem relations, lodging and five combinations."""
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

ST='甲乙丙丁戊己庚辛壬癸'
MEDIATOR={'己':'庚申','乙':'丙巳','辛':'壬亥','丁':'庚申','癸':'甲寅'}
INLAW={'申':'卯','巳':'戌','亥':'未','寅':'未'}


def audit():
    rows={}
    for g in ST:
        a=[x for x in Z if r(g,x)=='克']
        grave=next(x for x in Z if S['stage'](g,x)=='墓')
        rows[g]=dict(wealth=a,tomb=grave,shared=grave in a,
                     direct={x:'妻' if Z.index(x)%2==0 else '妾' for x in a},
                     yinTomb=Z.index(grave)%2==1)
    med={}
    for w,v in MEDIATOR.items():
        step=ST[(ST.index(w)+1)%10]
        ge=v[0]
        spouse=ST[(ST.index(ge)+5)%10]
        related=''.join(x for x in Z if r(w,x)=='生')
        med[w]=dict(nextStem=step,byStep=step+L['Q']['HOMES'][step],record=v,
                    expectedElement=related,partner=spouse,home=L['Q']['HOMES'][spouse],
                    combined=Z[(1-Z.index(v[1]))%12],inlaw=INLAW[v[1]])
    return dict(rows=rows,mediators=med)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
