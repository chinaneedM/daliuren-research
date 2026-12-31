"""Finite structural checks, not a divination algorithm or historical origin proof."""
from itertools import permutations
Z = '子丑寅卯辰巳午未申酉戌亥'
# Rows from Wuxing dayi vol. 2, section 11: ordered birth/peak/store groups,
# paired to contiguous seasonal triples in the cited explanation.
GROUPS = ('申子辰','寅午戌','巳酉丑','亥卯未')
TARGETS = ('寅卯辰','巳午未','申酉戌','亥子丑')
CANONICAL = '卯戌巳子辰申午丑寅酉未亥'
# Canonical map is separately recorded from the explicit list in the text.

def idx(s):
    return tuple(Z.index(c) for c in s)

def xing(targets=TARGETS):
    return dict(zip(''.join(GROUPS), ''.join(targets)))

def affine_matches():
    p = xing()
    return sorted((a,b,sum((a*i+b)%12==Z.index(p[c]) for i,c in enumerate(Z)))
                  for a in range(12) for b in range(12))

def cycles(p):
    seen=set(); out=[]
    for start in Z:
        if start in seen: continue
        c=start; path=[]
        while c not in seen:
            seen.add(c); path.append(c); c=p[c]
        assert c==start
        out.append(''.join(path))
    return tuple(out)

def overlaps(p):
    return {kind: tuple(x+y for x,y in p.items() if fn(Z.index(x))==Z.index(y))
            for kind,fn in [('he',lambda x:(1-x)%12),('chong',lambda x:(x+6)%12),('hai',lambda x:(7-x)%12)]}

def alternatives():
    # Exhaust all pairings of four ordered sanhe groups to four fixed ordered seasonal groups.
    for t in permutations(TARGETS):
        p=xing(t)
        yield t, sum(p[c]==v for c,v in zip(Z,CANONICAL))

# Explicit month values from Academia Sinica transcription Daybook A 47-58 recto.
# Reordered by month number, not by physical slip order.
QIN = '辰卯寅丑子亥戌酉申未午巳'
QIN_FOUR = {1:'卯',4:'午',7:'酉',10:'子'}

def qin_models(observed):
    return [(a,s) for a in range(12) for s in range(12)
            if all(Z[(a+(m-1)*s)%12]==v for m,v in observed.items())]

def check():
    p=xing()
    assert ''.join(p[c] for c in Z)==CANONICAL
    assert sorted(map(len,cycles(p)))==[1,1,1,1,2,3,3]
    assert set(overlaps(p)['he'])=={'巳申'}
    assert set(overlaps(p)['chong'])=={'申寅','未丑'}
    assert set(overlaps(p)['hai'])=={'寅巳'}
    assert [t for t,n in alternatives() if n==12]==[TARGETS]
    assert max(n for a,b,n in affine_matches())<12
    full=dict(enumerate(QIN,1))
    assert qin_models(full)==[(4,11)]
    four_source={m:full[m] for m in QIN_FOUR}
    assert len(qin_models(four_source))==3
    assert all(Z[(7-Z.index(full[m]))%12]==v for m,v in QIN_FOUR.items())
    return p

if __name__=='__main__':
    p=check()
    print('mapping', ''.join(p[c] for c in Z))
    print('cycles', cycles(p), 'overlaps', overlaps(p))
    print('best affine',max(n for a,b,n in affine_matches()))
    print('best permutations',[(t,n) for t,n in alternatives() if n==12])
    print('Qin full',qin_models(dict(enumerate(QIN,1))))
    print('Qin four',qin_models({m:QIN[m-1] for m in QIN_FOUR}))
