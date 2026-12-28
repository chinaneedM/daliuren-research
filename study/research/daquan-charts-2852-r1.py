"""Expand anonymous/collective headings without imputing from a chart rule or another book."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import runpy

K = runpy.run_path(str(Path(__file__).with_name('cuiyan-full-2851-r1.py')))
Q = K['Q']
read = Q['read']
STEMS, B = Q['STEMS'], Q['BRANCHES']
NUMBERS = '一二三四五六'
LOC = dict(zip('巳午未申辰酉卯戌寅丑子亥',
               '左上 上左二 上右二 右上 左上二 右上二 左下二 右下二 左下 下左二 下右二 右下'.split()))


def locate(book, group):
    stem, top = group
    i = STEMS.index(stem)
    page = {'K': 20+i, 'T': 13+i//2, 'D': 16+i}[book]
    return [page, '右左'[i%2] if book == 'T' else '', LOC[top]]


def expand_cell(group, items, trial=False):
    stem, top = group
    days = B[STEMS.index(stem)%2::2]
    j = 1 + (B.index(Q['HOMES'][stem]) - B.index(top)) % 12
    seen = {d: [] for d in days}
    common = []
    for n, s in enumerate(items):
        title, seq = s[:-3], s[-3:]
        assert len(seq) == 3 and set(seq) <= set(B+STEMS+'□')
        if not title and len(items) == 1:
            for d in days:
                seen[d].append((n, '全格'))
        elif not title or not set(title) <= set(B):
            common.append((n, title))
        else:
            for d in title:
                if d in seen:
                    seen[d].append((n, '日題'))
    rest = [d for d in days if not seen[d]]
    if rest and len(common) == 1:
        n, title = common[0]
        good = title == NUMBERS[len(rest)-1] + stem
        # Trial only: an unheaded column or a damaged numeral + stem, never a new triple.
        guess = (not title or title == '?' or
                 (len(title) == 2 and title[-1] == stem and title[0] in '丑酉'))
        if good or (trial and guess and all(len(v) <= 1 for v in seen.values())):
            for d in rest:
                seen[d].append((n, '數題' if good else '試繫'))
    result = {}
    for d, options in seen.items():
        key = stem + d + str(j)
        if len(options) != 1:
            result[key] = ['□□□', None, '重題' if options else '無題']
        else:
            n, how = options[0]
            result[key] = [items[n][-3:], n+1, how]
    return result


def expand(book, rows, trial=False):
    out = {}
    assert len(rows) == 120 and set(rows) == {s+b for s in STEMS for b in B}
    for group, cell in rows.items():
        assert cell[0] == locate(book, group) and cell[1]
        assigned = expand_cell(group, cell[1], trial)
        assert not out.keys() & assigned.keys()
        out.update(assigned)
    assert set(out) == {r['key'] for r in Q['all_choices']()}
    return out


def kind(s):
    if '□' in s:
        return '缺'
    if not set(s) <= set(B):
        return '非支'
    return '三支'


def common(a, b):
    ok = [k for k in a if kind(a[k]) == kind(b[k]) == '三支']
    diff = {k: [a[k], b[k]] for k in ok if a[k] != b[k]}
    initial = [k for k in diff if a[k][0] != b[k][0]]
    return dict(covered=len(ok), same=len(ok)-len(diff), initial=initial, variants=diff)


def evaluate(plates):
    tables, totals, trial = {}, {}, {}
    for book in ('K', 'T', 'D'):
        raw = expand(book, plates[book])
        loose = expand(book, plates[book], trial=True)
        tables[book] = {k: v[0] for k, v in raw.items()}
        totals[book] = dict(sequence=dict(Counter(kind(v[0]) for v in raw.values())),
                            title=dict(Counter(v[-1] for v in raw.values())))
        trial[book] = {k: v[0] for k, v in loose.items() if v != raw[k]}
    f = K['combine'](read('cuiyan-full-2851-r1.json')['cells'])
    tables['F'] = f
    comparisons = {a+b: common(tables[a], tables[b]) for a, b in combinations(tables, 2)}
    together = {}
    for k in tables['K']:
        values = [tables[i][k] for i in 'KTD']
        if all(kind(x) == '三支' for x in values):
            together[k] = ''.join(str(values.index(x)) for x in values)
    return dict(totals=totals, trial=trial, comparisons=comparisons,
                aligned=dict(Counter(together.values())))


def audit():
    data = read('daquan-charts-2852-r1.json')
    result = evaluate(data['plates'])
    assert result == data['result']
    return result


if __name__ == '__main__':
    r = audit()
    print(json.dumps([r['totals'], r['aligned']], ensure_ascii=False, indent=2))
