"""Separate the four named lunar mansions from their four palaces."""
from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
NAMES=dict(zip('卯子午酉','心危张毕'))
WAYS=['','奎氐','井张翼氐',P['HOLD']]


def audit():
    results={}
    for mask in WAYS:
        seq=P['predict'](mask)
        table=[]
        for m,d,p in sorted(P['targets']()):
            name,q=seq[m,d]
            mode='sameStar' if name==NAMES[p] else 'onlyPalace' if q==p else 'different'
            table.append(dict(month=m,day=d,listed=p,name=name,actual=q,mode=mode))
        all_dates={(m,d,p) for (m,d),(n,p) in seq.items() if NAMES.get(p)==n}
        other=[list(v) for v in sorted(all_dates-P['targets']())]
        results['重'+mask]=dict(table=table,other=other)
    all_masks={}
    for i in range(64):
        mask=''.join(z for j,z in enumerate(P['HOLD']) if i&(1<<j))
        for tenth in '心尾':
            seq=P['predict'](mask,tenth)
            hits=sum(seq[m,d][0]==NAMES[p] for m,d,p in P['targets']())
            palaces=sum(seq[m,d][1]==p for m,d,p in P['targets']())
            all_masks[mask+'/'+tenth]=[hits,palaces]
    return dict(detail=results,allMasks=all_masks)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
