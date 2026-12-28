"""Replay the rule as a reading hypothesis, independent of all observed outcomes."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import runpy

C = runpy.run_path(str(Path(__file__).with_name('compare-transmissions-2839-r1.py')))
Q = C['Q']
read = Q['read']


def choose(r):
    """Key/lessons/eligibility and the forward count are the only inputs."""
    pool = r['eligible']
    if len(pool) == 1:
        return pool, '比定'
    deep = r['depth_after_parity']
    if len(deep) == 1:
        return deep, '深'
    ranks = {x: Q['RANK'][r['ground'][x]] for x in deep}
    best = ''.join(x for x in deep if ranks[x] == min(ranks.values()))
    if len(best) == 1:
        return best, ('孟', '仲', '季')[ranks[best]]
    soft = Q['STEMS'].index(r['key'][0]) % 2
    last = r['lessons'][2 * soft][0]
    if last not in best:
        return None, '待定'
    return last, '辰上' if soft else '日上'


def signature(r):
    # Includes the direction, polarity, board rotation, and the surviving upper branches.
    # This does NOT assert identical day, all four lessons or supplementary information.
    return (r['layer'], Q['STEMS'].index(r['key'][0]) % 2, r['delta'],
            ''.join(sorted(r['eligible'], key=Q['BRANCHES'].index)))


def evaluate(rows):
    different, controls, results = [], [], []
    signatures = defaultdict(list)
    for r in rows:
        chosen, why = choose(r)
        p, d = r['parity_first'], r['depth_after_parity']
        if len(r['eligible']) == 1:
            group = 'single'
        elif len(d) > 1:
            group = 'tie'
        elif len(p) == 1 and d != p:
            group = 'split'
        else:
            assert p == d
            group = 'both'
        if group != 'single':
            signatures[signature(r)].append(r)
        record = dict(key=r['key'], group=group, prediction=chosen, by=why,
                      rank=p, depth=d, **{x: r[x][0] for x in ('M', 'NCL', 'E')})
        results.append(record)
        if group == 'split':
            different.append(record)
        if chosen != record['M']:
            controls.append(record)
    divergent = {}
    by_source = {}
    for src in ('M', 'NCL', 'E'):
        compare = Counter((r['group'], r[src] == r['prediction']) for r in results)
        by_source[src] = {g: [compare[g, True], compare[g, False]]
                          for g in ('single', 'both', 'split', 'tie')}
        divergent[src] = [[x['key'] for x in members] for members in signatures.values()
                          if len({x[src][0] for x in members}) > 1]
    return dict(stages=dict(Counter(r['by'] for r in results)),
                agreement=by_source, discriminating=different, manual_exceptions=controls,
                signature_count=len(signatures), split_groups=divergent,
                double_ties=[r for r in results if r['by'] in ('日上', '辰上', '待定')])


def audit():
    rows = C['load_cases']()
    ref = read('manual-shehai-2840-r1.json')
    result = evaluate(rows)
    assert result == ref['replay']
    index = {r['key']: r for r in rows}
    for ex in ref['examples']:
        r = index[ex['key']]
        assert ex['sequence'] == r['M']
        assert ex['sequence'] == C['step_sequence'](r, choose(r)[0])
        assert ex['recount'] == r['depths']
        assert ex['path'] == r['marks']
        assert Q['advance'](ex['time'], r['delta']) == ex['general']
    return result


if __name__ == '__main__':
    out = audit()
    print(json.dumps(out, ensure_ascii=False, indent=2))
