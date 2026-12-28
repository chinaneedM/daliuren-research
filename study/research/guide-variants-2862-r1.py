"""Replay four disputed columns independently of the indexed transmission field."""
from pathlib import Path
import runpy

P = runpy.run_path(str(Path(__file__).with_name('guide-labels-2861-r1.py')))
Q = P['Q']
a = Q['advance']
b = Q['BRANCHES']


def roles(day, upper, generals):
    base = Q['CYCLE'].index(day) // 10 * 10
    stems = {p[1]: p[0] for p in Q['CYCLE'][base:base+10]}
    elements = '木火土金水'
    def relation(x):
        return '兄子財官印'[(elements.index(Q['ELEMENTS'][x])-elements.index(Q['ELEMENTS'][day[0]])) % 5]
    return dict(upper=upper, generals=''.join(generals[x] for x in upper),
                role=''.join(map(relation, upper)), hidden=''.join(stems.get(x, '□') for x in upper))


def replay(k, hour, printed):
    day = k[:2]
    choice = Q['analyze'](k)
    shift = choice['delta']
    up = ''.join(pair[0] for pair in choice['lessons'])
    noble = {'辛': '午寅', '丙': '亥酉', '丁': '亥酉'}[day[0]][int(hour not in '卯辰巳午未申')]
    seat = a(noble, -shift)
    sign = -1 if seat in '巳午未申酉戌' else 1
    generals = {a(noble, i*sign): g for i, g in enumerate('貴蛇朱六勾青空虎常玄陰后')}
    if choice['raw']:
        first, = choice['eligible']
        triple = first + a(first, shift) + a(first, shift*2)
    else:
        # Only the yin-day, full-four, non-remote Mao-star example in this audit.
        assert day == '丁亥' and len(set(up)) == 4
        assert not any(Q['over'](day[0], x) or Q['over'](x, day[0]) for x in up)
        triple = a('酉', -shift) + up[0] + up[2]
    return dict(key=k, general=a(hour, shift), noble=noble, seat=seat,
                lessons=choice['lessons'], upper_generals=''.join(generals[x] for x in up),
                from_print=roles(day, printed, generals), inferred=roles(day, triple, generals))


def compare(columns):
    images = Q['read']('guide-labels-2861-r1.json')['images']
    earlier = {e['id']: e for e in P['P']['index']()}
    results = {}
    for case, (hour, label, generals, class_row) in columns.items():
        printed = images[case][2]
        v = replay(P['P']['key'](earlier[case]), hour, printed)
        assert v['upper_generals'] == class_row
        assert v['inferred']['upper'] == earlier[case]['three_transmissions']
        def defects(aligned):
            out = []
            for observed, inferred, field in [(label.translate(str.maketrans('鬼父比', '官印兄')), aligned['role'], '亲'),
                                              (generals, aligned['generals'], '将'), (printed, aligned['upper'], '支')]:
                assert len(observed) == len(inferred) == 3
                out.extend(field + str(i) for i, (l, r) in enumerate(zip(observed, inferred), 1) if l != r)
            return out
        v['if_keep_branch'] = defects(v['from_print'])
        v['if_replayed'] = defects(v['inferred'])
        results[case] = v
    return results


if __name__ == '__main__':
    d = Q['read']('guide-variants-2862-r1.json')
    assert d['results'] == compare(d['columns'])
    for case, r in d['results'].items():
        print(case, r['from_print']['upper'], r['inferred']['upper'], r['if_replayed'])
