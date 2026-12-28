"""Independent HB headings and conditional reconstructions of selected contrasts."""
from collections import Counter
from pathlib import Path
import json
import runpy

P = runpy.run_path(str(Path(__file__).with_name('daquan-copies-2854-r1.py')))
G, read, readings = P['G'], P['read'], P['readings']
Q = G['Q']
special = G['K']['H']['transmission']


def charts(hb):
    old = read('daquan-charts-2852-r1.json')['plates']
    tables = {b: readings(G['expand'](b, old[b])) for b in 'KTD'}
    h = read('daquan-copies-2854-r1.json')['H']
    tables['H'] = readings(P['expand'](h, 23))
    tables['HB'] = readings(P['expand'](hb, 25))
    return tables


def evaluate(hb):
    books = charts(hb)
    reading = books['HB']
    pairs = {k: G['common'](a, reading) for k, a in books.items() if k != 'HB'}
    verified = [k for k in reading if all(G['kind'](v[k]) == '三支' for v in books.values())]
    apart = {k: [a[k] for a in books.values()] for k in verified
             if len({a[k] for a in books.values()}) > 1}
    f = G['K']['combine'](read('cuiyan-full-2851-r1.json')['cells'])
    short = G['K']['H']['L']['combine'](read('tanyuan-full-table-2847-r1.json')['rows'])[0]
    keys = read('daquan-contrasts-2853-r1.json')['result']['rows']
    choices = {k: reading[k][0] for k in keys if G['kind'](reading[k]) == '三支'}
    probes = {}
    for group in ('戊丑', '丁丑', '辛卯', '辛子', '壬未', '壬辰', '壬子', '癸巳', '癸午', '癸寅'):
        for k in G['expand_cell'](group, hb[group][1]):
            r = Q['analyze'](k)
            # Do not resolve competing direct choices with a model trained on another chart.
            if not r['ground']:
                method, triple = special(r)
            elif len(r['eligible']) == 1:
                method = '单选'
                triple = ''.join(Q['advance'](r['eligible'], r['delta']*n) for n in range(3))
            else:
                method, triple = '多选', None
            probes[k] = dict(group=group, lessons=r['lessons'], raw=r['raw'], left=r['eligible'],
                             readings={b: a[k] for b, a in books.items()}, F=f[k], yuan=short[k],
                             check=[method, triple])
    return dict(totals=dict(Counter(G['kind'](s) for s in reading.values())), pairs=pairs,
                all_read=len(verified), apart=apart,
                missing=[k for k in keys if k not in choices],
                dissent=[k for k, x in choices.items() if books['D'][k][0] != x], probes=probes)


def audit():
    d = read('daquan-tongwentang-2855-r1.json')
    assert d['result'] == evaluate(d['HB'])
    return d


if __name__ == '__main__':
    r = audit()['result']
    print(json.dumps([r['totals'], r['all_read'], len(r['apart']), r['missing'], r['dissent']],
                     ensure_ascii=False))
