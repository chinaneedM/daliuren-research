"""Compare the original 82, then isolate signatures whose initials split in Daquan."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import runpy

G = runpy.run_path(str(Path(__file__).with_name('daquan-charts-2852-r1.py')))
K, Q, read = G['K'], G['Q'], G['read']
C = K['H']['R']['C']


def evaluate():
    plates = read('daquan-charts-2852-r1.json')['plates']
    sources = {b: G['expand'](b, plates[b]) for b in 'KTD'}
    f = K['combine'](read('cuiyan-full-2851-r1.json')['cells'])
    short, _ = K['H']['L']['combine'](read('tanyuan-full-table-2847-r1.json')['rows'])
    groups, tally, rows = defaultdict(list), Counter(), {}
    split = {}
    tests, candidates = {}, {}
    for r in C['C']['load_cases']():
        if len(r['eligible']) == 1:
            continue
        k = r['key']
        charts = {b: sources[b][k][0] for b in 'KTD'}
        initials = {s[0] for s in charts.values() if G['kind'](s) == '三支'}
        assert len(initials) == 1 and G['kind'](charts['D']) == '三支'
        x = charts['D'][0]
        rank, deep = r['parity_first'], r['depth_after_parity']
        assert x in r['eligible']
        groups[C['signature'](r)].append(k)
        if len(deep) > 1:
            label = '深平'
        elif rank == deep:
            label = '同定'
        else:
            assert len(rank) == 1 and x in (deep, rank)
            label = '取深' if x == deep else '取序'
            tests[k] = label
        tally[label] += 1
        rows[k] = dict(lessons=r['lessons'], eligible=r['eligible'], ground=r['ground'],
                       counts=r['depths'], rank=rank, deep=deep, outcome=label, charts=charts,
                       F=f[k], jingwei=r['E'], xiyi=r['NCL'], manual=r['M'], yuan=short[k][0])
    for sig, keys in groups.items():
        if len({rows[k]['charts']['D'][0] for k in keys}) > 1:
            split[sig[-1]] = keys
    anchors = {}
    for stem in '乙丁己辛癸':
        anchor = {}
        for day in '丑卯巳':
            k = stem + day + '3'
            r = Q['analyze'](k)
            anchor[day] = [r['raw'], r['eligible'], f[k],
                           *[sources[b][k][0] for b in 'KTD']]
        anchors[stem] = anchor
    for book, table in sources.items():
        unknown = [k for k in rows if G['kind'](table[k][0]) != '三支']
        candidates[book] = dict(unknown=unknown,
            exceptions=[k for k in rows if k not in unknown and
                        C['C']['step_sequence'](Q['analyze'](k), table[k][0][0]) != table[k][0]])
    return dict(rows=rows, totals=dict(tally), tests=tests, pools=len(groups), split=split,
                anchors=anchors, reading=candidates)


def audit():
    data = read('daquan-contrasts-2853-r1.json')
    r = evaluate()
    assert r == data['result']
    return r


if __name__ == '__main__':
    r = audit()
    print(json.dumps({k: r[k] for k in ('totals', 'pools', 'split', 'reading')}, ensure_ascii=False))
