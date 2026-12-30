"""Historical counterfactual only. No chart runtime dependencies."""

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
ELEMENTS = '水土木木土火火土金金土水'
CONTROLS = {'木土','土水','水火','火金','金木'}


def displacement(upper, lower):
    return (BRANCHES.index(upper) - BRANCHES.index(lower)) % 12


def advance(start, delta):
    return BRANCHES[(BRANCHES.index(start) + delta) % 12]


def trace(seat, delta=displacement('卯','申')):
    def pair(bottom):
        one = advance(bottom,delta)
        return one+advance(one,delta)
    uppers = pair(seat)+pair('丑')
    elements = dict(zip(BRANCHES,ELEMENTS))
    elements['辛'] = '金'  # the assumed seat changes, the day stem does not
    edges = list(zip('辛'+uppers[0]+'丑'+uppers[2],uppers))
    thieves = [(n,hi) for n,(lo,hi) in enumerate(edges,1)
               if elements[lo]+elements[hi] in CONTROLS]
    controls = [hi for lo,hi in edges if elements[hi]+elements[lo] in CONTROLS]
    pool = {hi for n,hi in thieves} or set(controls)
    peers = {hi for hi in pool if BRANCHES.index(hi)%2 == 1}
    reduced = peers if len(pool)>1 and peers else pool
    result = None
    if len(reduced)==1:
        initial = next(iter(reduced))
        result = initial + pair(initial)
    return uppers, thieves, ''.join(controls), result


if __name__=='__main__':
    print('辰时反推将',advance('辰',displacement('卯','申')))
    for s in BRANCHES:
        print(s,*trace(s))
