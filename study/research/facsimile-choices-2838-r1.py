"""Independent replay of the research comparisons. No production imports or image inference."""
from collections import Counter
from pathlib import Path
import json

DATA = Path(__file__).resolve().parents[1] / 'data'
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
HOMES = dict(zip(STEMS, "寅辰巳未巳未申戌亥丑"))
ELEMENTS = dict(zip(STEMS + BRANCHES, "木木火火土土金金水水水土木木土火火土金金土水"))
CONQUERS = dict(zip("木土水火金", "土水火金木"))
RANK = {x: i for i, group in enumerate(("寅巳申亥", "子卯午酉", "辰戌丑未")) for x in group}
CYCLE = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]


def read(path):
    return json.loads((DATA / path).read_text(encoding='utf-8'))


def advance(x, n):
    return BRANCHES[(BRANCHES.index(HOMES.get(x, x)) + n) % 12]


def over(a, b):
    return CONQUERS[ELEMENTS[a]] == ELEMENTS[b]


def analyze(key):
    stem, branch = key[:2]
    delta = (1 - int(key[2:])) % 12
    lower = [stem, advance(stem, delta), branch, advance(branch, delta)]
    upper = [advance(x, delta) for x in lower]
    pairs = list(zip(upper, lower))
    thief = [i for i, (a, b) in enumerate(pairs) if over(b, a)]
    positions = thief or [i for i, (a, b) in enumerate(pairs) if over(a, b)]
    raw = ''.join(upper[i] for i in positions)
    pool = ''.join(dict.fromkeys(raw))
    ground = {x: advance(x, -delta) for x in pool}

    def parity(choices):
        return ''.join(x for x in choices if BRANCHES.index(x) % 2 == STEMS.index(stem) % 2) or choices

    def best(choices, score):
        if not choices:
            return ''
        value = min(score(x) for x in choices)
        return ''.join(x for x in choices if score(x) == value)

    def rank(x):
        return RANK[ground[x]]

    keep = parity(pool)
    hits = {}
    for x in keep:
        trail = []
        # Start at the seat, walk forward, stop BEFORE the home branch.
        for distance in range(delta):
            spot = advance(ground[x], distance)
            under = spot + ''.join(s for s in STEMS if HOMES[s] == spot)
            marks = ''.join(y for y in under if (over(y, x) if thief else over(x, y)))
            if marks:
                trail.append(spot + '=' + marks)
        hits[x] = trail
    depth = {x: sum(len(mark.split('=')[1]) for mark in path) for x, path in hits.items()}
    return dict(key=key, delta=delta, lessons=[a+b for a, b in pairs],
                layer='贼' if thief else '克' if positions else '无',
                positions=''.join(str(i+1) for i in positions), raw=raw, ground=ground,
                eligible=keep, marks=hits, depths=depth,
                parity_first=best(keep, rank), rank_first=parity(best(pool, rank)),
                depth_after_parity=best(keep, lambda x: -depth[x]))


def all_choices():
    return [analyze(day + str(lesson)) for day in CYCLE for lesson in range(1, 13)]


def summarize(rows, field):
    counters = {method: Counter() for method in ('parity_first', 'rank_first', 'depth_after_parity')}
    projections, shared = Counter(), Counter()
    for r in rows:
        x = r[field][0]
        assert x in BRANCHES, (r['key'], field)
        for method, count in counters.items():
            pred = r[method]
            count['excluded' if x not in pred else 'unique' if len(pred) == 1 else 'tied'] += 1
        p, d = r['parity_first'], r['depth_after_parity']
        shared['both' if x in p and x in d else 'rank_only' if x in p
               else 'depth_only' if x in d else 'neither'] += 1
        if x not in r['eligible']:
            label = '候选外'
        elif x in p and len(p) > 1:
            label = '复等'
        else:
            label = ('见机', '察微', '季')[RANK[r['ground'][x]]]
        projections[label] += 1
    return {**{m: {k: v[k] for k in ('unique', 'tied', 'excluded')}
               for m, v in counters.items()},
            'class_projection': dict(projections), 'rank_depth_membership': dict(shared)}


def audit():
    observed = read('shehai-three-scans-82-2838-r1.json')
    old = read('jingwei-parity-2812-r1.json')['rows']
    z = read('zhizhi-eighty-two-2820-r1.json')['rows']
    pool = [r for r in all_choices() if len(r['ground']) > 1]
    assert [r['key'] for r in pool] == [r['key'] for r in old]
    for current, historic in zip(pool, old):
        for name in ('layer', 'positions', 'raw', 'ground', 'eligible', 'parity_first',
                     'rank_first', 'depth_after_parity'):
            assert current[name] == historic[name], (current['key'], name)
    multi = [r for r in pool if len(r['eligible']) > 1]
    assert len(multi) == len(observed['rows']) == 82
    for calc, row in zip(multi, observed['rows']):
        for name in calc:
            assert calc[name] == row[name], (row['key'], name)
        record = z[row['key']]
        for branch, v in record['retained'].items():
            assert calc['marks'][branch] == v['marks']
            assert calc['depths'][branch] == v['depth']
        assert row['J'] == record['J'] and row['G'] == record['G']
        assert row['417_before'] == record['Z']
    scores = {name: summarize(observed['rows'], name) for name in ('NCL', 'G', 'M')}
    assert scores == observed['scores']
    return scores


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, sort_keys=True))
