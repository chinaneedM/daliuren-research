"""Two published diagrams and their season, horse and day/night hypotheses."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name('guide-choices-2857-r1.py')))
Q = P['Q']
names = '贵蛇朱合勾龙空虎常玄阴后'


def replay(day, hour, month_general, month, first):
    a = Q['advance']
    b = Q['BRANCHES']
    assert day in Q['CYCLE'] and 1 <= month <= 12
    delta = (b.index(month_general) - b.index(hour)) % 12
    key = day + str(1 + (-delta) % 12)
    choice = Q['analyze'](key)
    assert first in choice['eligible']
    seat = {x: a(x, -delta) for x in b}
    day_pair = {'癸': '巳卯', '丁': '亥酉'}[day[0]]
    decade = Q['CYCLE'].index(day) // 10 * 10
    stems = {pair[1]: pair[0] for pair in Q['CYCLE'][decade:decade+10]}
    empty = ''.join(x for x in b if x not in stems)
    fallen = ''.join(x for x in b if seat[x] in empty)
    upper = ''.join(p[0] for p in choice['lessons'])
    triple = ''.join(a(first, i*delta) for i in range(3))
    deployments = {}
    for kind, noble in zip(('昼', '夜'), day_pair):
        direct = -1 if seat[noble] in '巳午未申酉戌' else 1
        m = {a(noble, i*direct): g for i, g in enumerate(names)}
        deployments[kind] = [''.join(m[x] for x in group) for group in (upper, triple, b)]
    mode = '昼' if hour in '卯辰巳午未申' else '夜'
    horse = next(a(g[0], 6) for g in ('寅午戌', '申子辰', '亥卯未', '巳酉丑') if day[1] in g)
    return dict(key=key, lessons=choice['lessons'], triple=triple, below=''.join(seat[x] for x in triple),
                eligible=choice['eligible'], tracks=choice['marks'], rank=choice['parity_first'],
                void=empty, fallen=fallen, hidden=''.join(stems.get(x, '□') for x in triple),
                nobles=day_pair, seats=''.join(seat[x] for x in day_pair), mode=mode,
                layouts=deployments, horse=horse, horse_seat=seat[horse],
                branch_month=1 + (b.index(seat[horse])-2) % 12, wanderer='丑子亥戌'[(month-1)//3])


def cases():
    return [replay('癸卯', '子', '戌', 2, '丑'), replay('丁丑', '巳', '午', 7, '申')]


if __name__ == '__main__':
    assert cases() == Q['read']('guimao-texts-2858-r1.json')['replay']
    for r in cases():
        print(r['key'], r['triple'], r['mode'], r['layouts'][r['mode']], r['horse'], r['horse_seat'])
