"""Compare Cuiyan's count of five or six with the count of upper branch roles."""
from pathlib import Path
import runpy
import json
from collections import Counter

A=runpy.run_path(str(Path(__file__).with_name('all-nobles-3101-r1.py')))
S=A['S']
L=A['L']


def audit():
    tables=L['X']['tables']()
    out={n:dict(counts=Counter(),matches={},uncertain=[],missing=0,upper_candidates=[]) for n in tables}
    for k,xy,v in S['plates']():
        x,y=xy
        move=lambda z:S['shift'](z,1-int(k[2:]))
        ll=x+move(x)+y+move(y)
        p=A['noble'](k[0])
        for n,t in tables.items():
            r=out[n]
            w=t[k]
            count=sum(c in p for c in ll+w)
            loss=sum(c not in S['Z'] for c in w)
            if loss or L['X']['D']['kind'](w)!='三支':
                r['missing']+=1
                if count+loss>=5:
                    r['uncertain'].append(k)
                continue
            r['counts'][str(count)]+=1
            if count>=5 or k in A['EXAMPLES']:
                hit=dict(lessons=ll,word=w,pair=p,count=count,
                         rank=''.join(str(i+1) for i,c in enumerate(ll+w) if c in p),
                         unvoided=sum(c in p and c not in v for c in ll+w),
                         mask=A['measure'](k,p,ll+w))
                if count>=5:
                    r['matches'][k]=hit
                if k in A['EXAMPLES']:
                    r['upper_candidates'].append([k,hit])
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
