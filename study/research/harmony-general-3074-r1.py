"""Bifa 83. Separate the branch pair, position in the triple, and general."""
import json
import runpy
from pathlib import Path

F=runpy.run_path(str(Path(__file__).with_name('gengwu-fire-3065-r1.py')))
X=F['X']
Z=F['Z']
Q=X['Q']
ST=Q['STEMS']
MOVE=F['shift']
PROFILES={'A':'丑未 子申 亥酉 亥酉 丑未 子申 丑未 午寅 巳卯 巳卯',
          'B':'丑未 子申 亥酉 酉亥 丑未 申子 未丑 午寅 巳卯 卯巳',
          'C':'未丑 申子 酉亥 亥酉 丑未 子申 丑未 寅午 卯巳 巳卯'}
KEYS='乙酉9 丙申5 丙子5 丙辰5 辛未9 壬午9 辛亥5 壬寅5 戊申5'.split()
GROUPS='寅午戌 亥卯未 申子辰 巳酉丑'.split()


def group(word):
    return next((s for s in GROUPS if sorted(s)==sorted(word)),'')


def tops(k):
    return ''.join(MOVE(c,1-int(k[2:])) for c in (Q['HOMES'][k[0]],k[1]))


def pair(x,y):
    return (Z.index(x)+Z.index(y))%12==1


def markers(xy,s):
    g=group(s)
    if not g:
        raise ValueError(s)
    pairs=[p+i for p,x in zip('干支',xy) for i,y in zip('初中末',s) if pair(x,y)]
    return dict(center=g[1],center_pair=any(pair(x,g[1]) for x in xy),
                middle_pair=any(pair(x,s[1]) for x in xy),pairs=pairs,face=pair(*xy))


def mounts(k,s,g):
    d=1-int(k[2:])
    seat,j=F['generals'](d,g)
    return dict(noble=g,seat=seat,tops=''.join(j[x] for x in tops(k)),word=''.join(j[x] for x in s),
                harmony_seat=MOVE(next(x for x in Z if j[x]=='六'),-d))


def audit():
    books=X['tables']()
    rows={}
    for k in KEYS:
        readings={n:t[k] for n,t in books.items()}
        s=readings['S']
        xy=tops(k)
        profiles={n:[mounts(k,s,g) for g in line.split()[ST.index(k[0])]]
                  for n,line in PROFILES.items()}
        rows[k]=dict(tops=xy,readings=readings,**markers(xy,s),profiles=profiles,
                     any_noble=''.join(g for g in Z if '六' in mounts(k,s,g)['tops']))
    totals={}
    for n,t in books.items():
        hits={k:markers(tops(k),s) for k,s in t.items() if group(s)}
        totals[n]=dict(triples=len(hits),center_keys=sorted(k for k,v in hits.items() if v['center_pair']),center=sum(r['center_pair'] for r in hits.values()),
            middle=sum(r['middle_pair'] for r in hits.values()),
            both=sum(r['middle_pair'] and r['center_pair'] for r in hits.values()),
            broad=sum(bool(r['pairs']) for r in hits.values()),
            general=sum('六' in mounts(k,t[k],g)['tops'] for k in hits
                        for g in PROFILES['A'].split()[ST.index(k[0])]))
    return dict(rows=rows,totals=totals)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
