"""D8 independent finite inversion: titles and lesson shapes stay separate."""
from datetime import date, timedelta

Z = '子丑寅卯辰巳午未申酉戌亥'
S = '甲乙丙丁戊己庚辛壬癸'
LODGE = '寅辰巳未巳未申戌亥丑'
EL = dict(zip(S + Z, '木木火火土土金金水水' + '水土木木土火火土金金土水'))
KE = dict(zip('木火土金水', '土金水木火'))
N = '贵蛇朱六勾龙空虎常玄阴后'
# Original four lessons, right to left; hour variant is not a new chart.
ROWS = (
    ('迟丙辰', '丙辰', '午', '申丙 亥申 未辰 戌未', '申亥寅', '申六 亥贵 寅玄'),
    ('宋代戊午', '戊午', '酉', '巳戊 巳巳 午午 午午', '巳申寅', '巳朱 申后 寅龙'),
    ('仇指南', '己未', '辰', '亥己 卯亥 亥未 卯亥', '亥卯未', '亥蛇 卯玄 未龙'),
    ('仇粹言', '己未', '巳', '亥己 卯亥 亥未 卯亥', '亥卯未', '亥蛇 卯玄 未龙'),
    ('宋指南', '己未', '辰', '子己 巳子 子未 巳子', '巳戌卯', '巳虎 戌朱 卯玄'),
    ('熊癸亥', '癸亥', '午', '辰癸 未辰 寅亥 巳寅', '辰未戌', '辰后 未朱 戌青'.replace('青','龙')),
    ('迟丙子', '丙子', '酉', '巳丙 巳巳 子子 子子', '巳申寅', '巳勾 申蛇 寅虎'),
)


def shift(z, d):
    return Z[(Z.index(z) + d) % 12]


def lessons(gz, d):
    a, b = shift(LODGE[S.index(gz[0])], d), shift(gz[1], d)
    return ' '.join((a+gz[0], shift(a,d)+a, b+gz[1], shift(b,d)+b))


def invert(gz, hour, ink):
    return tuple(g for g in Z if lessons(gz, Z.index(g)-Z.index(hour)) == ink)


def direct(gz, ink, delta):
    # Deliberately refuses non-direct cases (e.g. fuyin), not a full solver.
    pairs = ink.split()
    thieves = set(u for u,l in pairs if KE[EL[l]] == EL[u])
    superior = set(u for u,l in pairs if KE[EL[u]] == EL[l])
    pool = thieves or superior
    if len(pool) > 1:
        pool = {u for u in pool if Z.index(u)%2 == S.index(gz[0])%2}
    if len(pool) != 1 or delta % 12 == 0:
        return None
    f, = pool
    return ''.join(shift(f, n*delta) for n in range(3))


def nobles(marks):
    return tuple((g,s) for g in Z for s in (1,-1)
                 if all(shift(g,s*N.index(t)) == b for b,t in marks.split()))


def sex(day):
    # Historical anchor: 1631-05-01 = 甲辰; Gregorian proleptic labels.
    n = ((day-date(1631,5,1)).days+40)%60
    return S[n%10]+Z[n%12]


def find_day(gz):
    # Union of 朔四月 and loose 立夏至芒种 bounds, not exact crossing times.
    dates = tuple(date(1631,5,1)+timedelta(days=i) for i in range(38))
    d, = (d for d in dates if sex(d)==gz)
    return d


def rows():
    for name,gz,h,ink,seq,marks in ROWS:
        g, = invert(gz,h,ink)
        delta = (Z.index(g)-Z.index(h))%12
        yield name, find_day(gz).isoformat(), g, delta, direct(gz,ink,delta), nobles(marks)


def check():
    rs = list(rows())
    assert [r[2] for r in rs] == list('酉酉申酉酉酉酉')
    assert [r[3] for r in rs] == [3,0,4,4,5,3,0]
    assert [r[1] for r in rs] == ['1631-05-13','1631-05-15','1631-05-16','1631-05-16','1631-05-16','1631-05-20','1631-06-02']
    assert all(r[4] == item[4] for r,item in zip(rs,ROWS) if r[4] is not None)
    assert [r[4] is None for r in rs] == [False,True,False,False,False,False,True]
    assert all(len(r[-1])==1 for r in rs)
    # Same g and same h cannot produce two different rotations on one day.
    assert set(invert('己未','辰',ROWS[2][3])).isdisjoint(invert('己未','辰',ROWS[4][3]))
    # For fixed Qiu chart, every hour maps to exactly one general; no uniqueness without hour.
    assert len({invert('己未',h,ROWS[2][3])[0] for h in Z})==12
    return rs


if __name__ == '__main__':
    for row in check():
        print(*row)
