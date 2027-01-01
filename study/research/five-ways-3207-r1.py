"""Bifa 9. Five proposed destinations, with independent reference choices for life and ground."""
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

ding=runpy.run_path(str(Path(__file__).with_name('ding-horse-3082-r1.py')))['ding']
LIST='甲子子 丁卯亥 乙亥酉 戊寅申 庚戌午 辛未丑 戊午辰 己巳酉 辛酉亥 壬申寅 庚辰子'.split()
MORE='甲子辰 庚子子 丁亥戌 壬午辰 丙寅寅 壬寅申 乙酉亥 辛丑未 庚子辰 庚午戌'.split()


def audit():
    out={}
    for k,xy,v in S['plates']():
        g,b=k[:2]
        j=int(k[2:])-1
        x,y=xy
        base=S['shift'](x,j)
        seat=S['shift'](base,j)
        d=ding(k[:2])
        u=S['shift'](d,j)
        rec=dict(xy=xy,base=base,seat=seat,under=seat==b,
                 refs=x+y+seat+b,feeds=''.join(str(i+1) for i,z in enumerate(x+y+seat+b) if r(z,g)=='生'),
                 birth=''.join(str(i+1) for i,z in enumerate(x+y+seat+b) if S['stage'](g,z)=='生'),
                 wealth=r(g,seat)=='克',ding=d,dingSeat=u,lifeDing=S['stage'](d,u)=='生',
                 dayDing=S['stage'](g,u)=='生',mask=E['flags'](k,xy+base+d)['mask'])
        if k[:2]+x in LIST+MORE:
            rec['source']='main' if k[:2]+x in LIST else 'other'
        out[k]=rec
    return dict(plates=out,cases=E['probe']([k for k,v in out.items() if 'source' in v]))


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
