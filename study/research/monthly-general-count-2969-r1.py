"""Textual alternatives only. Indices are relative to a printed term day.
No automatic selection of a calendar, cutoff, or late-zi convention.
"""
Z = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
CYCLE = [G[i%10]+Z[i%12] for i in range(60)]
P = Z[::-1]
N = (6,4,9,4,7,2,7,3,8,3,6,1)
# Witnesses: day endpoints, then hour labels. 甲 is not silently normalized.
SHISI = '辰丑巳亥丑未亥午戌辰午子'
TAIBAI = '午丑丑亥丑未亥午申辰申子'
T_HOUR = '亥戌酉甲未午巳辰卯寅丑子'
X_HOUR = '亥戌酉申未午巳辰戌寅丑子'

# Late imprint NCPSSD-71023316 p28, left. Only the first pair uses minutes.
# The rest use dates labelled by sexagenary pair. No assumption of 12 lunar months.
YIWEI = ('癸丑 戊辰 癸未 戊戌 癸丑 戊辰 甲申 己亥 乙卯 辛未 丙戌 壬寅 '
         '戊午 癸酉 己丑 甲辰 己未 甲戌 己丑 甲辰 己未 甲戌 戊子 癸卯').split()
# Each line gives jie date, day, first matching general date, result date,
# and the zhongqi date and day in the cited calendar.
EXAMPLES = {
    1775: (5,'癸丑',15,20,20,'戊辰'),
    1810: (1,'丙辰',8,13,16,'辛未'),
    1889: (4,'庚戌',5,10,19,'乙丑'),
}
# Ke and fen counted from each 60-minute half of a branch.
# Different imprints stay separate.
CLOCKS = {
    1775: [(5,2,6,1,2,12),(5,1,12,1,3,1)],
    1810: [(17,1,6,13,2,2),(17,1,10,13,2,9)],
    1889: [(21,3,7,17,3,8),(21,3,4,17,3,6)],
}


def add(day,n):
    return CYCLE[(CYCLE.index(day)+n)%60]


def distance(day,other):
    return (CYCLE.index(other)-CYCLE.index(day))%60


def advance(m,taibai=False,inclusive=True):
    p,n = P[m],N[m]
    direction = -1 if taibai and Z.index(p)%2 else 1
    return direction*(n-int(inclusive))


def endpoint(m,taibai=False,inclusive=True):
    return Z[(Z.index(P[m])+advance(m,taibai,inclusive))%12]


def anchor(day,p,allow_today=False):
    d=(Z.index(p)-Z.index(day[1]))%12
    return d if allow_today or d else 12


def year_rows(allow_today=False):
    for m,p in enumerate(P):
        day,middle=YIWEI[2*m:2*m+2]
        stop=distance(day,middle)
        base=anchor(day,p,allow_today)
        start=base+advance(m)
        yield m+1,day,middle,stop,base,add(day,base),start,add(day,start),p,start-stop


def clock(h,k,f):
    if not (0<=h<24 and 0<=k<4 and 0<=f<15):
        raise ValueError((h,k,f))
    return (h*4+k)*15+f


def replays(year):
    first,day,_,_,z,_=EXAMPLES[year]
    d=anchor(day,'亥')
    start=d+advance(0)
    start_min=start*1440+21*60
    for a,b,c,x,y,t in CLOCKS[year]:
        since=start_min-clock(a,b,c)
        gap=start_min-((z-first)*1440+clock(x,y,t))
        yield (first+d,add(day,d),first+start,add(day,start),since,gap)


if __name__=='__main__':
    for y in EXAMPLES:
        for row in replays(y):
            print(y,*row)
    for i in (False,True):
        print('include jie date as anchor?',i)
        for row in year_rows(i):
            print(*row)
    for b in (False,True):
        for incl in (True,False):
            print('yin reversed?',b,'inclusive?',incl,''.join(endpoint(i,b,incl) for i in range(12)))
