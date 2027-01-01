"""Bifa 95. A triad acts as a group, its members keep their own elements."""
from pathlib import Path
import runpy
import json
from collections import Counter

B=runpy.run_path(str(Path(__file__).with_name('double-empty-3092-r1.py')))
W=B['W']
L=W['L']
S=W['S']
KEYS='辛未5 戊寅5 己巳9 乙丑5 丙寅5 乙巳5 戊午5 丁亥10 甲寅5 丁丑5 己丑2 庚辰2 丁酉5 戊戌12 乙亥4'.split()


def card(k,s):
    xy=L['tops'](k)
    group=L['group'](s)
    # Only apply the triad rule to full three-member sets.
    src=S['E'][group[1]] if group else None
    a=S['PHASE']
    medium=a[(a.index(src)+1)%5] if src else None
    target=a[(a.index(src)+2)%5] if src else None
    word=xy+s
    cells=''.join(S['E'][z] for z in word)
    mark=lambda e: ''.join(p for p,c in zip('干支初中末',cells) if c==e)
    return dict(xy=xy,s=s,group=group,src=src,medium=medium,target=target,
                relation=S['relations'](group[1],k[0]) if group else '',
                mid=mark(medium),obj=mark(target),cells=cells,mask=B['mask'](k,word))


def audit():
    out={}
    for n,t in L['X']['tables']().items():
        cards={k:card(k,s) for k,s in t.items() if L['X']['D']['kind'](s)=='三支'}
        tr={k:v for k,v in cards.items() if v['group']}
        hit={k:v for k,v in tr.items() if '干' in v['mid']}
        out[n]=dict(trines=len(tr),hit=sorted(hit),relations=dict(Counter(v['relation'] for v in hit.values())),
          objects=sorted(k for k,v in hit.items() if '支' in v['obj']),
          empty=sorted(k for k,v in hit.items() if v['mask'][0]!='0'),
          examples={k:cards.get(k,t[k]) for k in KEYS})
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
