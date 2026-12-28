"""Conditional calendar and full diagram checks for the Sun / Yang record."""
from datetime import date, datetime, timedelta
from pathlib import Path
import runpy

P = runpy.run_path(str(Path(__file__).with_name('guimao-texts-2858-r1.py')))
Q = P['Q']
cycle = Q['CYCLE']


def day_in_month(first, target, length):
    shift = (cycle.index(target) - cycle.index(first)) % 60
    if shift >= length:
        raise ValueError('day outside this lunar month')
    return 1 + shift


def labels(start, mode):
    # Nights before and after the civil date, and the first hour of each next day.
    i = cycle.index(start)
    labels = []
    for shift, night in [(-1, True), (0, False), (0, True), (1, False)]:
        j = i + shift
        day = cycle[(j + int(night and mode == '子初换日')) % 60]
        base = j + int(night and mode != '同日干配两子')
        labels.append(day + '甲丙戊庚壬'[base % 5] + '子')
    return labels


def comparison():
    first, target = '甲申', '癸卯'
    d = day_in_month(first, target, 30)
    date0 = date(1650, 3, 2)
    eq = datetime(1650, 3, 20, 11, 43) + timedelta(hours=8)
    out = {}
    for method, eq_day in [('時憲術', '壬寅'), ('大統術', '甲辰')]:
        m = day_in_month(first, eq_day, 30)
        general = '戌' if d > m else '亥'
        r = Q['analyze'](target + str(1 + (-Q['BRANCHES'].index(general)) % 12))
        assert len(r['parity_first']) == 1
        seq = ''.join(Q['advance'](r['parity_first'], r['delta']*k) for k in range(3))
        out[method] = dict(equinox_day=m, stamp=eq_day, general=general,
                           offset=d-m, key=r['key'], lessons=r['lessons'],
                           positions=r['positions'], raw=r['raw'], triple=seq)
    return dict(lunar_day=d, civil=(date0+timedelta(days=d-1)).isoformat(),
                reference=eq.isoformat(timespec='minutes'), tables=out,
                windows={k: labels(target, k) for k in ('子初换日', '子正换日时干连续', '同日干配两子')})


if __name__ == '__main__':
    result = comparison()
    assert result == Q['read']('guimao-calendar-2859-r1.json')['result']
    print(result)
