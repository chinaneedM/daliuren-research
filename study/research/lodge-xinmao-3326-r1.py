"""Civil-date controls for two ways of parsing Xin Mao and two definitions of month."""
from datetime import date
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

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
# Lunar month 2 starts and adjacent principal and sectional terms, HKO date tables.
EXAMPLES=[('1928-02-21',20,6,21),('1995-03-01',19,6,21),('2052-03-01',19,5,20)]


def audit():
    index={k:(u,t) for k,b,u,x,t in entries()}
    rows={}
    for iso,rain,jing,equinox in EXAMPLES:
        d=date.fromisoformat(iso)
        name=C['cycle'](C['jdn'](d)+49)
        assert date(d.year,2,rain)<d<date(d.year,3,jing)<date(d.year,3,equinox)
        assert name==C['cycle']((d-date(2000,1,7)).days)
        hour=L['ST'][(2*L['ST'].index(name[0])+3)%10]+'卯'
        variants={}
        for m in ['寅','卯']:
            j=Z[(1-Z.index(m))%12]
            delta=Z.index(j)-3
            k=name+str(1+(-delta)%12)
            u,t=index[k]
            variants[m]=dict(general=j,k=k,up=u,readings=t,dayGenerals=gods(k,t['S'])[0],
                             gang=move('辰',-delta))
        rows[iso]=dict(jdn=C['jdn'](d),day=name,hour=hour,labels=variants)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
