"""What Cuiyan's totals can and cannot distinguish. No figure is relabelled."""
from collections import Counter
from math import comb
from pathlib import Path
import json
import runpy

Q = runpy.run_path(str(Path(__file__).with_name('facsimile-choices-2838-r1.py')))


def replay():
    totals = Counter()
    direction = Counter()
    candidates = []
    none = []
    for r in Q['all_choices']():
        g = r['ground']
        if not g:
            totals['無直接'] += 1
        elif len(g) == 1:
            totals['重審' if r['layer'] == '贼' else '元首'] += 1
        elif len(r['eligible']) == 1:
            totals['比用'] += 1
            direction[r['layer']] += 1
            if r['layer'] == '贼':
                candidates.append([r['key'], r['raw'], r['eligible'], r['rank_first']])
        else:
            totals['涉害'] += 1
            p = Q['STEMS'].index(r['key'][0]) % 2
            if not any(Q['BRANCHES'].index(x) % 2 == p for x in g):
                none.append(r['key'])
    # No subset selected here is evidence for the author's actual attribution.
    first = [k for k, raw, x, rank in candidates if raw[0] == x]
    runs = [k for k, raw, x, rank in candidates if len(raw) == 3 and raw.count(x) == 2]
    tied = [k for k, raw, x, rank in candidates if len(rank) > 1]
    return dict(totals=dict(totals), by_direction=dict(direction), none=none,
                lower=candidates, subsets=comb(len(candidates), 2),
                first=first, first_subsets=comb(len(first), 2),
                double_of_three=runs, unfiltered_ties=tied)


def audit():
    data = Q['read']('cuiyan-counts-2849-r1.json')
    r = replay()
    assert r == data['result']
    p = data['figures']
    assert sum(p.values()) == sum(r['totals'].values()) - r['totals']['無直接']
    assert p['見機'] + p['察微'] + p['復等'] == r['totals']['涉害']
    demo = Q['analyze']('丁卯3')
    assert demo['depths'] == {'丑': 2, '亥': 6}
    assert {k: v-1 for k, v in demo['depths'].items()} == data['went_forward']
    return r


if __name__ == '__main__':
    print(json.dumps({k: v for k, v in audit().items() if k != 'lower'}, ensure_ascii=False))
