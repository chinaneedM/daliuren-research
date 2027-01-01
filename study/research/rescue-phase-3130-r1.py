"""Compare the sign of a countering branch to the sign of its day stem."""
from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']


def audit():
    cases={}
    for k,xy,v in S['plates']():
        g=k[0]
        x,y=xy
        if S['relations'](x,g)=='克' and S['relations'](y,x)=='克':
            cases[k]=dict(xy=xy,void=v,mask=E['R']['voids'](k,xy)['mask'],
                          output=S['relations'](g,y)=='生',same=(S['ST'].index(g)-Z.index(y))%2==0,
                          seat_stage=S['stage'](y,k[1]),gods=E['T']['D']['A']['gods'](k,xy))
    ding=E['probe'](['丁'+b+'12' for b in '丑卯巳未酉亥']+['己丑5','壬辰2','甲戌6','乙丑8'])
    for k,r in ding.items():
        r['path']=L['Q']['analyze'](k)
    return dict(cases=cases,ding=ding)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
