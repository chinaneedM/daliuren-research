"""Compare recorded sequences. Do not generate readings from a model."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json
import runpy

D=runpy.run_path(str(Path(__file__).with_name('daquan-charts-2852-r1.py')))
Q=D['Q']
Z=Q['BRANCHES']
read=Q['read']
LIST='寅巳申 巳申寅 申寅巳 丑戌未 戌未丑 未丑戌'.split()
ALL=[''.join(p) for group in ('寅巳申','丑戌未') for p in permutations(group)]


def tables():
    books={name:{k:r[0] for k,r in D['expand'](name,plate).items()}
           for name,plate in read('daquan-charts-2852-r1.json')['plates'].items()}
    books['F']=D['K']['combine'](read('cuiyan-full-2851-r1.json')['cells'])
    ty=D['K']['H']['L']['combine'](read('tanyuan-full-table-2847-r1.json')['rows'])
    for name,book in zip('SY',ty,strict=True):
        books[name]={k:r[0] for k,r in book.items()}
    return books


def rotation(word):
    ranks=[Z.index(x) for x in word]
    return tuple((j-i)%12 for i,j in zip(ranks,ranks[1:]))


def audit():
    books=tables()
    eligible={k for k in books['K'] if all(D['kind'](t[k])=='三支' for t in books.values())}
    found={name:{k:v for k,v in book.items() if v in ALL} for name,book in books.items()}
    keys=sorted(set().union(*found.values()))
    counts={}
    for n,t in books.items():
        hits=found[n]
        by_order=Counter(hits.values())
        counts[n]=dict(legible=sum(D['kind'](w)=='三支' for w in t.values()),
                       group=len(hits),listed=sum(by_order[s] for s in LIST),
                       by_order={s:by_order[s] for s in ALL},
                       chart=dict(Counter(k[2:] for k in hits)))
        for k,s in hits.items():
            j=int(k[2:])
            if j!=1 and rotation(s)!=((1-j)%12,)*2:
                raise ValueError((n,k,s))
    return dict(book_order=list(books),summary=counts,common_complete=len(eligible),
                common_hits=sum(all(k in h for h in found.values()) for k in keys),
                constant_step={s:list(rotation(s)) for s in ALL if len(set(rotation(s)))==1},
                readings={k:[t[k] for t in books.values()] for k in keys})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
