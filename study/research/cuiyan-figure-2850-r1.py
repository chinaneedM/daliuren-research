"""F is Cuiyan, G is Jingwei in the same volume. Read the 179 keys without filling."""
from collections import Counter
from pathlib import Path
import runpy
import json

C = runpy.run_path(str(Path(__file__).with_name('compare-transmissions-2839-r1.py')))
Q = C['Q']
read = Q['read']


def locate(k):
    # Plate split vertically in the volume. Each original leaf has two half-pages.
    n = int(k[2:])
    left = n == 1 or n > 7
    offset = Q['STEMS'].index(k[0]) + (not left)
    half = '上下'[offset % 2] + ('左' if left else '右')
    spot = ['左下', '右下', '左下', '左下二', '左上二', '左上',
            '右上', '左上', '右上', '右上二', '右下二', '右下'][n-1]
    return 96 + offset//2, half + '六' + k[0] + '圖' + spot + '格'


def index(cells):
    result = {}
    for k, seq, page, note in cells:
        title, header, gloss = note.split('，', 2)
        assert (page, title) == locate(k), k
        top = Q['analyze'](k)['lessons'][0][0]
        assert header in ('干上'+top, '干上〔'+top+'〕') and gloss
        assert k not in result and len(seq) == 3
        assert set(seq) <= set(Q['BRANCHES']+'□')
        result[k] = seq
    return result


def evaluate(cells, readings):
    f = index(cells)
    rows = C['load_cases']()
    g = C['index']('jingwei-parity-2812-r1.json')
    assert set(f) == set(g)
    changes = read('cuiyan-counts-2814-r1.json')['hypothetical_single_changes']
    p = {}
    for option in changes:
        k = option['key']
        p[k] = [f[k][0], option['instead_of'], option['candidate']]
    for k, value in readings.items():
        assert any(a != b for a, b in zip(f[k], value))
        assert all(a == '□' or a == b for a, b in zip(f[k], value))
    views = {}
    for name, table in [('figure', f), ('conjecture', {**f, **readings})]:
        skipped, diff, broken = [], [], []
        splits = Counter()
        counts = Counter()
        other = {i: [] for i in ('NCL', 'M')}
        for r in rows:
            k = r['key']
            v = table[k]
            initial = v[0]
            if initial == '□' or g[k]['G'] == '□':
                skipped.append(k)
            elif initial != g[k]['G']:
                diff.append([k, initial, g[k]['G']])
            else:
                counts['same_G'] += 1
            if initial == '□':
                continue
            for i in other:
                if initial != r[i][0]:
                    other[i].append(k)
            if '□' not in v and C['step_sequence'](r, initial) != v:
                broken.append(k)
            if initial not in r['parity_first']:
                counts['outside'] += 1
            if len(r['eligible']) == 1:
                splits['比'] += 1
            elif len(r['parity_first']) > 1:
                splits['並'] += 1
            else:
                splits['孟仲季'[Q['RANK'][r['ground'][initial]]]] += 1
        views[name] = dict(counts=dict(counts), skipped=skipped, diff=diff, broken=broken,
                           splits=dict(splits), other=other)
    return dict(views=views, candidates=p)


def audit():
    data = read('cuiyan-figure-2850-r1.json')
    result = evaluate(data['cells'], data['proposals'])
    assert result == data['result']
    return result


if __name__ == '__main__':
    print(json.dumps(audit()['views'], ensure_ascii=False, indent=2))
