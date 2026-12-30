"""Checks on dated study witnesses only. Chart labels are independent inputs."""
Z = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
J = '贵蛇朱六勾青空虎常玄阴后'

# Read by branch coordinates from Harvard DRS49412623, pp. 57–59.
TIAN = '丙丁戊己庚辛壬癸甲乙甲乙'
EARTH = '甲乙丙丁戊己庚辛壬癸甲乙'
PERSON = '壬癸甲乙丙丁戊己庚辛壬癸'
# SRC0750 Daizhige lines 70–77, candidate after re-aligning flattened rows.
LINEAR = '丙丁戊己庚辛壬癸甲乙丙丁'
# Harvard pp.76–77. Order by day stem.
YANG = '未申酉亥丑子丑寅卯巳'
YIN = '丑子亥酉未申未午巳卯'
# In order of upper branch, not lower palace. See SESSION-2973 on normalization.
PANELS = (
    ('丙子','亥','子','玄常虎空青勾六朱蛇贵后阴'),
    ('戊戌','戌','寅','蛇贵后阴玄常虎空青勾六朱'),
    ('癸丑','丑','辰','六朱蛇贵后阴玄常虎空青勾'),
)


def strip(start):
    return ''.join(G[(G.index(start)+i)%10] for i in range(12))


def window(start):
    # absolute position of 甲, measured from 子=0, before reducing onto 12 palaces
    out=['·']*12
    for i,ch in enumerate(G):
        out[(start+i)%12]=ch
    return ''.join(out)


def conflict(a,b):
    return ''.join(z for z,x,y in zip(Z,a,b,strict=True) if x!='·' and y!='·' and x!=y)


def palace(upper,general,hour):
    return Z[(Z.index(upper)-Z.index(general)+Z.index(hour))%12]


def placement(noble,direction):
    if direction not in [-1,1]:
        raise ValueError(direction)
    return ''.join(J[direction*(i-Z.index(noble))%12] for i in range(12))


def recover(data):
    if sorted(data)!=sorted(J):
        raise ValueError('incomplete chart')
    return [(p,s) for p in Z for s in (1,-1) if placement(p,s)==data]


def replay(case):
    day,general,hour,data=case
    (p,direction),=recover(data)
    at=palace(p,general,hour)
    k=G.index(day[0])
    label={YANG[k]:'阳',YIN[k]:'阴'}[p]
    return p,at,direction,label


def forecast(case,invert=False):
    day,general,hour,_=case
    use_yin=(Z.index(hour)<6) != invert
    p=(YIN if use_yin else YANG)[G.index(day[0])]
    at=palace(p,general,hour)
    return placement(p,1 if at in '亥子丑寅卯辰' else -1)


if __name__=='__main__':
    for row in (TIAN,LINEAR):
        print(row,'前旬不同',conflict(row,window(-2)) or '无','后旬不同',conflict(row,window(8)) or '无')
    for case in PANELS:
        print(case[0],replay(case),*[len(conflict(case[3],forecast(case,i))) for i in (False,True)])
