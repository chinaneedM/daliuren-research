"""Bifa 17–18. Which step do we start from? Store endpoints without decision scoring."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

LU=runpy.run_path(str(Path(__file__).with_name('de-lu-3086-r1.py')))['LU']
P=runpy.run_path(str(Path(__file__).with_name('advance-retreat-3194-r1.py')))


def audit():
    rows={}
    for n,t in P['audit']().items():
        for k,v in t.items():
            if not v['full'] and k not in ('丙辰2','丁巳2'):
                continue
            x,y=v['xy']
            g=k[0]
            w=v['w']
            d=v['step']
            back=''.join(S['shift'](w[0],-d*j) for j in (1,2,3))
            item=rows.setdefault(k,dict(xy=x+y,lu=LU[g],luSeat=S['shift'](LU[g],-d),
                     stemStep=S['shift'](x,-d),stage=S['stage'](g,x),
                     tops=E['flags'](k,x+y)['mask'],generals=E['T']['D']['A']['gods'](k,x+y),
                     words={}))
            item['words'][n]=dict(w=w,mask=v['mask'],back=back,
                relations=[S['relations'](g,z) for z in w],off=E['flags'](k,back)['mask'])
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
