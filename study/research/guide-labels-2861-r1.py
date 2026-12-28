"""Keep printed headings independent of geometrical and editorial classifications."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy

P = runpy.run_path(str(Path(__file__).with_name('guide-choices-2857-r1.py')))
Q = P['Q']
signals = ('元首', '重審', '比用', '知一', '涉害')


def group(r):
    raw = r['raw']
    if not raw:
        return '无直接贼克'
    if len(raw) == 1:
        return '单贼' if r['layer'] == '贼' else '单克'
    if len(set(raw)) == 1:
        return '多位同神'
    if len(r['eligible']) == 1:
        return '比后取一'
    return '比后仍多'


def evaluate(images):
    entries = P['index']()
    assert len(images) == len(entries) == 125
    counts, repeated, differences = {}, defaultdict(list), {}
    layers = defaultdict(list)
    readings = {}
    for e in entries:
        case = e['id']
        page, labels, printed = images[case]
        assert len(printed) == 3 and set(printed) <= set(Q['BRANCHES'])
        start, end = int(page.split('–')[0]), int(page.split('–')[-1])
        assert 127 <= start <= end <= 223
        k = P['key'](e)
        r = Q['analyze'](k)
        g = group(r)
        layers[g].append(case)
        repeated[k].append(case)
        reading = e['three_transmissions']
        if printed != reading:
            differences[case] = [printed, reading]
        tags = [s for s in signals if s in labels.split('、')]
        readings[case] = [k, g, r['positions'], r['raw'], r['eligible'], tags]
        if g in ('比后取一', '多位同神', '单克', '单贼'):
            assert reading[0] == r['eligible']
    for g, cases in layers.items():
        count = Counter(tag for i in cases for tag in readings[i][-1])
        none = sum(not readings[i][-1] for i in cases)
        counts[g] = [len(cases), len({readings[i][0] for i in cases}),
                     *[count[tag] for tag in signals], none]
    repeats = {k: ids for k, ids in repeated.items() if len(ids) > 1}
    return dict(columns=['cases', 'distinct', *signals, 'none'], counts=counts,
                reading_columns=['key', 'group', 'positions', 'raw', 'eligible', 'signals'],
                readings=readings, differences=differences, repeats=repeats,
                changed_tags=[k for k, ids in repeats.items()
                              if len({tuple(readings[i][-1]) for i in ids}) > 1],
                changed_print=[k for k, ids in repeats.items() if len({images[i][2] for i in ids}) > 1])


def audit():
    d = Q['read']('guide-labels-2861-r1.json')
    assert d['result'] == evaluate(d['images'])
    return d['result']


if __name__ == '__main__':
    print(audit()['counts'])
