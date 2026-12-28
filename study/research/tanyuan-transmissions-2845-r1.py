"""A held-out table. Readings and notes never enter the 2840 selection function."""
from collections import Counter, defaultdict
from pathlib import Path
import runpy
import json

C = runpy.run_path(str(Path(__file__).with_name('manual-shehai-2840-r1.py')))
Q = C['Q']
step = C['C']['step_sequence']


def locator(k, top):
    i, r = divmod(Q['BRANCHES'].index(top), 4)
    offset = 3 * Q['CYCLE'].index(k[:2]) + i
    if offset < 8:
        return [60, offset + 1, r + 1]
    if offset < 44:
        p, c = divmod(offset - 8, 12)
        return [61 + p, c + 1, r + 1]
    p, c = divmod(offset - 44, 11)
    return [64 + p, c + 1, r + 1]


def evaluate(observed, errata):
    cases = {r['key']: r for r in C['C']['load_cases']()}
    cells = {v['key']: v for v in observed}
    edits = {v['key']: v for v in errata}
    assert len(cases) == len(observed) == len(cells) and cases.keys() == cells.keys()
    assert len({tuple(v['cell']) for v in observed}) == len(cases)
    assert len(edits) == len(errata)
    assert set(edits) == {k for k, v in cells.items()
                          if v['label'] in ('改正涉害', '無依綴瑕')}
    group, labels, counts = defaultdict(list), defaultdict(Counter), Counter()
    columns, note_difference, rank_conflicts = {}, [], []
    forward, full = [], []
    for k, r in cases.items():
        cell = cells[k]
        seq, label = cell['seq'], cell['label']
        raw = Q['analyze'](k)
        init, why = C['choose'](raw)
        assert cell['top'] == raw['lessons'][0][0]
        assert cell['cell'] == locator(k, cell['top'])
        assert len(seq) == 3 and set(seq) <= set(Q['BRANCHES'])
        assert label.startswith('無依') == (raw['delta'] == 6)
        if len(raw['eligible']) == 1:
            assert label == ('無依比用' if raw['delta'] == 6 else
                             '比用' if raw['layer'] == '贼' else '知一')
        labels[label][why] += 1
        counts[why] += 1
        if step(raw, seq[0]) != seq:
            forward.append(k)
        if step(raw, init) != seq:
            full.append(k)
        for source in ('E', 'NCL', 'M'):
            if seq[0] != r[source][0]:
                group[source].append(k)
        if k not in edits:
            continue
        e = edits[k]
        assert e['counts'] == raw['depths'] and seq == e['seq']
        assert e['before'] == step(raw, r['E']) and r['E'] != seq[0]
        assert e['plate'] == (42 if e['col'] <= 7 else 43 if e['col'] < 20 else 44)
        value = [e['plate'], e['seq'], e['counts'], e['before'], e['small_initial']]
        assert columns.setdefault(e['col'], value) == value
        if e['small_initial'] != seq[0]:
            note_difference.append(k)
        if r['E'] not in raw['parity_first']:
            rank_conflicts.append(k)
    assert set(columns) == set(range(1, 21))
    return dict(by_step=dict(counts), by_label={k: dict(v) for k, v in labels.items()},
                different_initial=dict(group), non_successive=forward,
                different_prediction=full, note_disagrees=note_difference,
                before_outside_rank=rank_conflicts,
                outside_errata=[k for k in group['E'] if k not in edits],
                column_checks=sum(len(c[2]) for c in columns.values()),
                expanded_checks=sum(len(v['counts']) for v in errata))


def audit():
    data = Q['read']('tanyuan-transmissions-2845-r1.json')
    result = evaluate(data['cells'], data['edits'])
    assert result == data['result']
    return result


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
