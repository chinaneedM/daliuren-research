"""Rebuild the 179-case comparison from readings, with no filling of gaps."""
from collections import Counter
from pathlib import Path
import json
import runpy

Q = runpy.run_path(str(Path(__file__).with_name('facsimile-choices-2838-r1.py')))
read = Q['read']
advance = Q['advance']


def index(filename):
    rows = read(filename)['rows']
    result = {r['key']: r for r in rows}
    assert len(result) == len(rows)
    return result


def load_cases():
    old = index('jingwei-parity-2812-r1.json')
    a = index('zhizhi-facsimile-crosscheck-2836-r1.json')
    b = index('shehai-three-scans-82-2838-r1.json')
    table = index('manual-choices-179-2839-r1.json')
    assert set(table) == set(a) and not a.keys() & b.keys()
    rows = [r for r in Q['all_choices']() if len(r['ground']) > 1]
    assert [r['key'] for r in rows] == list(old) and old.keys() == a.keys() | b.keys()
    for r in rows:
        k = r['key']
        assert (len(r['eligible']) == 1) == (k in a)
        if k in a:
            ref, t = a[k], table[k]
            r.update(NCL=ref['ncl'][-1], UW=ref['uw'][-1], M=t['sequence'],
                     **{'417': ref['g417'][-1]})
        else:
            r.update({i: b[k][i] for i in ['NCL', 'UW', 'M', '417']})
            t = b[k]['manual']
        assert t['line'] == r['lessons'][0][0] and t['column'] == k[1]
        offset = Q['STEMS'].index(k[0])
        assert t['pages'] == [540 + offset, 534 + offset]
        assert t['mark'] in ('明', '同')
        r['mark'] = t['mark']
        r['pages'] = t['pages']
        assert len(r['M']) == 3 and all(x in Q['BRANCHES'] for x in r['M'])
        possible = {old[k][f] for f in ('J', 'G')} - {'□'}
        assert possible == {old[k]['observed']}
        r['E'] = old[k]['observed']
    return rows


def step_sequence(r, initial):
    return ''.join(advance(initial, r['delta'] * i) for i in range(3))


def compare(rows):
    counts, records = Counter(), []
    broken, partial = {}, {}
    for s in ('NCL', 'UW', '417', 'M'):
        broken[s] = [r['key'] for r in rows if '□' not in r[s] and
                     r[s] != step_sequence(r, r[s][0])]
        partial[s] = [r['key'] for r in rows if '□' in r[s]]
    for r in rows:
        n, m, e = r['NCL'][0], r['M'][0], r['E']
        kind = ('all' if m == n == e else 'EN' if e == n else 'NM' if n == m
                else 'EM' if e == m else 'none')
        counts[kind] += 1
        if kind != 'all':
            records.append({**{x: r[x] for x in ('key', 'M', 'NCL', 'E')}, 'agree': kind})
    return dict(marks=dict(Counter(r['mark'] for r in rows)), same_first=dict(counts),
                same_M_NCL=sum(r['M'] == r['NCL'] for r in rows),
                same_three_scans=sum(r['NCL'] == r['417'] == r['UW'] for r in rows),
                partial=partial, non_successive=broken, disagreement=records)


def audit():
    rows = load_cases()
    result = compare(rows)
    assert result == read('manual-choices-179-2839-r1.json')['comparison']
    return result


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
