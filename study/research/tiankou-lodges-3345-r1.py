"""Recheck SESSION-3330 using the new double-fifth-day examples as additional constraints."""
from pathlib import Path
from itertools import product
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
OLD=runpy.run_path(str(Path(__file__).with_name('lodge-joint-3330-r1.py')))


def fifth(start,mask,skip):
    w=[start]
    while len(w)<5:
        z=w[-1]
        if z in mask and (len(w)==1 or w[-2]!=z):
            w.append(z)
        else:
            i=P['LODGES'].index(z)
            z=P['LODGES'][(i+1)%28]
            if skip and z=='娄':
                z='胃'
            w.append(z)
    return ''.join(w)


def audit():
    core='秋春元夏杜朔'
    models=[]
    for skip,*bits in product([False,True],repeat=7):
        mask=''.join(z for z,b in zip(P['HOLD'],bits) if b)
        v=OLD['score'](mask,skip)
        a,b=[fifth(z,mask,skip) for z in '奎角']
        exact=a[-1]=='昴' and b[-1]=='房'
        palace=OLD['PAL'][a[-1]]=='酉' and OLD['PAL'][b[-1]]=='卯'
        models.append(dict(id=('27/' if skip else '28/')+mask,second=a,eighth=b,old=v['hit'],
            exact=exact,palace=palace,oldCore=set(core)<=set(v['hit']),obs=v['obs']))
    tests={}
    for tag in ['exact','palace']:
        for extra in ['','甲','乙','丙','仲','柳','氐','季','子']:
            tests[tag+extra]=[v['id'] for v in models if v[tag] and v['oldCore'] and set(extra)<=set(v['old'])]
    table=P['targets']()
    compare={h:P['stat'](P['predict'](h),table) for h in ('奎氐',P['HOLD'],'井张翼氐','')}
    return dict(models=models,tests=tests,dates=compare)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
