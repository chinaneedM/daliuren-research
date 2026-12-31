"""Independent finite-domain study; no production calendar or divination solver."""
from fractions import Fraction
from itertools import combinations

Z = '子丑寅卯辰巳午未申酉戌亥'


def he(x):
    return (1-x) % 12


def chong(x):
    return (x+6) % 12


def hai(x):
    return (7-x) % 12


def pairs(fn):
    return {tuple(sorted((x, fn(x)))) for x in range(12)}


def named(ps):
    return tuple(''.join(Z[i] for i in p) for p in sorted(ps))


def phase(longitude):
    """Idealized tropical longitude in degrees; instantaneous jie/zhongqi.

    Not a historical calendar, not the frozen Jin Zhen civil-date convention.
    Boundaries half-open; 0 deg spring equinox, 345 deg jingzhe.
    """
    a = Fraction(longitude) % 360
    b = (3 + (a+15)//30) % 12
    g = (10 - a//30) % 12
    return b, g


def phase_rows():
    for m in range(12):
        b = (2+m) % 12
        middle = (330+30*m) % 360  # 雨水=330
        before = phase(Fraction(middle)-Fraction(15,2))
        after = phase(Fraction(middle)+Fraction(15,2))
        assert before[0] == after[0] == b
        yield b, before[1], after[1]


def orbits():
    groups = {tuple(sorted((x, he(x), chong(x), hai(x)))) for x in range(12)}
    return tuple(sorted(groups))


def phase_family():
    """Reversed cyclic pairing with unknown offset; compare all 12 phases."""
    for a in range(12):
        f = lambda x: (a-x)%12
        yield a, tuple(Z[x] for x in range(12) if f(x)==x), len(pairs(f))


def check():
    assert set(named(pairs(he))) == set('子丑 寅亥 卯戌 辰酉 巳申 午未'.split())
    assert set(named(pairs(chong))) == set('子午 丑未 寅申 卯酉 辰戌 巳亥'.split())
    assert set(named(pairs(hai))) == set('子未 丑午 寅巳 卯辰 申亥 酉戌'.split())
    assert all(he(chong(x)) == chong(he(x)) == hai(x) for x in range(12))
    assert all(f(f(x))==x for f in (he,chong,hai) for x in range(12))
    union = pairs(he)|pairs(chong)|pairs(hai)
    assert len(union)==18
    assert len(orbits())==3 and all(len(g)==4 for g in orbits())
    assert union == {p for g in orbits() for p in combinations(g,2)}
    rows = list(phase_rows())
    assert all((b+g0)%12==2 and (b+g1)%12==1 for b,g0,g1 in rows)
    assert {Z[b] for b,g0,g1 in rows if b==g0} == {'丑','未'}
    assert {Z[b] for b,g0,g1 in rows if g0==chong(b)} == {'辰','戌'}
    assert all(g1==he(b) and b!=g1 for b,g0,g1 in rows)
    assert all(len(fixed)==(0 if a%2 else 2) and n==(6 if a%2 else 7)
               for a,fixed,n in phase_family())
    return rows


if __name__ == '__main__':
    for f in (he,chong,hai):
        print(f.__name__, *named(pairs(f)))
    print('orbits', *named(orbits()))
    print('month | before middle | after middle')
    for row in check():
        print(*(Z[i] for i in row))
    print('offset | fixed points | unordered pairs including self')
    for row in phase_family():
        print(*row)
