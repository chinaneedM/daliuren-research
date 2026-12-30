"""Source comparison only. No chart engine, dates, forecasts or ritual instructions."""
from collections import Counter
from dataclasses import dataclass

Z = '子丑寅卯辰巳午未申酉戌亥'
MOVE = dict(zip(Z, '戌卯巳丑午申辰酉亥未子寅', strict=True))  # Mingjian, 640
GAPS = '癸艮甲乙巽丙丁坤庚辛乾壬'  # gap AFTER each branch, in the same cyclic order
CORNERS = '艮巽坤乾'
EDGES = {g: (Z[i], Z[(i+1)%12]) for i,g in enumerate(GAPS)}
# Editorial field extraction, not text emendations. Door, house, maiden, two residual rods.
WITNESSES = {
    '明鉴立成': ('丙丙丙庚庚庚壬壬壬甲甲甲', '乙乙乙丁丁壬辛辛甲癸癸丙', '庚辛乾壬癸艮甲乙巽丙丁坤'),
    '演义录文': ('丙丙丙庚庚庚壬壬壬甲甲甲', '乙乙庚丁丁壬辛辛辛癸癸丙', '庚辛乾壬癸艮甲乙巽丙丁坤',
                 '丑丑丑辰辰辰未未未戌戌戌', '申申辰亥亥未寅寅戌巳巳巳'),
    '书格图06': ('.......壬壬甲甲甲','.......辛甲癸癸丙','.......乙巽丙丁坤'),
}
FIELDS = ('天门','地户','玉女','取一','取二')


@dataclass(frozen=True)
class Result:
    landed: str
    events: tuple
    free: str
    maiden: str

    def values(self):
        return ''.join(x for _,x in self.events) + self.maiden + self.free


def formed(landed, allow_corners=False):
    return {g for g, (a,b) in EDGES.items() if a in landed and b in landed
            and (allow_corners or g not in CORNERS)}


def trace(day, allow_corners=False, repair='move', mapping=MOVE):
    """Track the six landing sites in order. A seventh step REUSES rod 1."""
    if day not in Z or len(day) != 1 or repair not in ('move','none','stop_on_opposite'):
        raise ValueError('out-of-domain case')
    i = Z.index(day)
    steps, previous, landed = [], set(), ''
    for n in range(7):
        if n == 6:
            if day not in '子卯午酉' or repair == 'none':
                break
            landed = landed[1:]
        start = Z[(i+n)%12]
        landing = start if n == 6 and repair == 'stop_on_opposite' else mapping[start]
        landed += landing
        current = formed(landed, allow_corners)
        # Keep simultaneous outcomes as a set. Do not decide their order.
        steps.append((n+1, landed, frozenset(current-previous)))
        previous = current
    return steps


def solve(day):
    steps = trace(day)
    hits = [(n, tuple(add)[0]) for n,_,add in steps if len(add)==1]
    landed = steps[-1][1]
    if any(len(x)>1 for _,_,x in steps) or len(hits)!=2 or len(set(landed))!=6:
        raise ValueError('ambiguous formation')
    used = {b for _,g in hits for b in EDGES[g]}
    if len(used)!=4 or not used.issubset(landed):
        raise ValueError('invalid final pairs')
    free = ''.join(x for x in landed if x not in used)
    return Result(landed, tuple(hits), free, GAPS[(GAPS.index('庚')+Z.index(day))%12])


def compare():
    counts, differences = Counter(), []
    for work, columns in WITNESSES.items():
        for field, column in zip(FIELDS, columns):
            for day, printed in zip(Z, column, strict=True):
                if printed == '.':
                    continue
                counts[work] += 1
                expected = solve(day).values()[FIELDS.index(field)]
                if expected != printed:
                    differences.append((work,day,field,printed,expected))
    return dict(counts), differences


def rival_counts():
    # Hypothesis only: read the compact string in pairs and take A -> B in each.
    # Complete the other six arrows bijectively. No table fields enter the first two filters.
    from itertools import permutations
    pairs = ('子戌','卯丑','寅巳','申亥','午辰','未酉')
    starts, ends = zip(*pairs)
    counts = Counter()
    survivors = []
    for targets in permutations(starts):
        m = dict(pairs)
        m.update(zip(ends,targets))
        counts['possible'] += 1
        formed_by_day = []
        for day in Z:
            steps = trace(day,mapping=m)
            hits = [(n,g) for n,_,added in steps for g in added]
            if len(hits)!=2 or hits[0][0]==hits[1][0]:
                break
            if (hits[1][0]==7)!=(day in '子卯午酉'):
                break
            used = {b for _,g in hits for b in EDGES[g]}
            if len(used)!=4 or not used.issubset(steps[-1][1]):
                break
            formed_by_day.append(''.join(g for _,g in hits))
        if len(formed_by_day)!=12:
            continue
        counts['structure'] += 1
        survivors.append(''.join(m[z] for z in Z))
        if ''.join(x[0] for x in formed_by_day)==WITNESSES['明鉴立成'][0]:
            counts['also_door'] += 1
        if all(x[0]==a and x[1]==b for x,a,b in
               zip(formed_by_day[7:], *(c[7:] for c in WITNESSES['书格图06'][:2]))):
            counts['also_five_rows'] += 1
    return dict(counts),survivors


if __name__ == '__main__':
    for day in Z:
        r = solve(day)
        print(day, r.landed, r.events, r.maiden, r.free)
    print(compare())
    print(rival_counts())
