"""Vol. 8. Compare shape, chart displacement, title and distinct positions."""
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


TITLES=('向阳 出户 出阳 盈阳 登三天 变盈 出三天 入冥 涉三渊 凝阴 入三渊 溟濛',
        '偃蹇 极阴 冥阴 断涧 涉疑 转悖 顾祖 回明 凝阳 励明 悖戾 时遁')


def audit():
    names={''.join(S['shift'](c,d*j) for j in range(3)):title
           for d,titles in zip([2,-2],TITLES) for c,title in zip(Z,titles.split())}
    out={}
    for n,t in L['X']['tables']().items():
        items={}
        for k,w in t.items():
            if k[2:] not in ('3','11') and w not in names:
                continue
            up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
            kind=L['X']['D']['kind'](w)
            full=len(set(w+up))==6 and len({Z.index(v)%2 for v in w+up})==1 if kind=='三支' else None
            items[k]=dict(w=w,name=names.get(w),up=up,kind=kind,full=full,
                          fits=w in names and S['shift'](w[0],1-int(k[2:]))==w[1])
        out[n]=items
    return dict(names=names,books=out)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
