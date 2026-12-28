"""Alternate counting intervals for already eligible candidates, with optional fixed tie breaking."""
from collections import Counter
from pathlib import Path
import runpy

F = runpy.run_path(str(Path(__file__).with_name('facsimile-choices-2838-r1.py')))
decide = runpy.run_path(str(Path(__file__).with_name('manual-shehai-2840-r1.py')))['choose']
read, advance, over = (F[k] for k in ('read', 'advance', 'over'))
MODES = ('seat', 'interior', 'both', 'home', 'minus_one')
FIELDS = ('G', 'NCL', 'M')


def walk(r, x):
    # Step zero is the ground seat, the last entry is the returning palace.
    direction = (lambda y: over(y, x)) if r['layer'] == '贼' else (lambda y: over(x, y))
    marks = []
    for i in range(r['delta'] + 1):
        p = advance(r['ground'][x], i)
        symbols = p + ''.join(k for k, v in F['HOMES'].items() if p == v)
        marks.append(''.join(y for y in symbols if direction(y)))
    assert r['delta'] > 0 and advance(r['ground'][x], r['delta']) == x
    return [marks[0], ''.join(marks[1:-1]), marks[-1]]


def project(r):
    parts = {x: walk(r, x) for x in r['eligible']}
    counts = {m: {} for m in MODES}
    for x, path in parts.items():
        s, i, h = map(len, path)
        for name, n in zip(MODES, (s+i, i, s+i+h, i+h, s+i-1)):
            counts[name][x] = n
    winners = {name: ''.join(x for x, n in d.items() if n == max(d.values()))
               for name, d in counts.items()}
    assert counts['seat'] == r['depths'] and winners['seat'] == r['depth_after_parity']
    assert winners['minus_one'] == winners['seat']
    resolved = {m: list(decide(dict(r, depth_after_parity=winners[m]))) for m in MODES}
    return dict(resolved=resolved, key=r['key'], parts=parts, counts=counts, top=winners,
                initials={n: r[n][0] for n in FIELDS})


def compare(r, mode):
    base, now = r['top']['seat'], r['top'][mode]
    if base == now:
        return 'same'
    if len(base) == len(now) == 1:
        return 'reverse'
    if len(base) == 1:
        return 'become_tie'
    if len(now) == 1:
        return 'resolve'
    return 'changed_tie'


def audit():
    input_rows = read('shehai-three-scans-82-2838-r1.json')['rows']
    pool = {r['key']: r for r in F['all_choices']() if len(r['eligible']) > 1}
    assert list(pool) == [r['key'] for r in input_rows]
    rows = []
    for r in input_rows:
        assert all(r[k] == v for k, v in pool[r['key']].items())
        rows.append(project(r))
    stats = {}
    for m in MODES:
        histogram = {}
        for n in FIELDS:
            hist = Counter('excluded' if r['initials'][n] not in r['top'][m] else
                           'unique' if len(r['top'][m]) == 1 else 'tied' for r in rows)
            histogram[n] = [hist[k] for k in ('unique', 'tied', 'excluded')]
        stats[m] = dict(unique=sum(len(r['top'][m]) == 1 for r in rows),
                        shifts=dict(Counter(compare(r, m) for r in rows)),
                        vs_initials=histogram,
                        resolved_agreement={n: sum(r['resolved'][m][0] == r['initials'][n] for r in rows)
                                            for n in FIELDS},
                        changed_after_resolution=[r['key'] for r in rows
                                                  if r['resolved'][m][0] != r['resolved']['seat'][0]])
    return dict(rows=rows, stats=stats)


if __name__ == '__main__':
    result = audit()
    assert read('counting-limits-2844-r1.json')['audit'] == result
    for mode, stats in result['stats'].items():
        print(mode, stats)
