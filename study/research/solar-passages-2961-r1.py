"""Editorial crosswalk. No ephemeris, casting routine, or default rule."""
from itertools import product

# Shanghai GJ2301177. Normalized graph forms, months 1 to 12.
# page, large 後 seen, start, next boundary in note, station, palace
JIAN=(
 (50,True,'雨水','春分','娵訾','亥'),
 (53,True,'春分','穀雨','降婁','戌'),
 (55,True,'穀雨','小滿','大梁','酉'),
 (57,True,'小滿','夏至','實沈','申'),
 (59,True,'夏至','大暑','鶉首','未'),
 (61,True,'大暑','處暑','鶉火','午'),
 (63,False,'處暑','秋分','鶉尾','巳'),
 (65,False,'秋分','霜降','壽星','辰'),
 (67,True,'霜降','小雪','大火','卯'),
 (69,True,'小雪','冬至','析木','寅'),
 (71,True,'冬至','大寒','星紀','丑'),
 (73,True,'大寒','雨水','玄枵','子'),
)
# GGZBCK418 image 6. Read the 2 x 3 blocks, top right downward.
ZHI=(
 ('亥','娵訾','雨水'),('戌','降婁','春分'),('酉','大梁','穀雨'),
 ('申','實沈','小滿'),('未','鶉首','夏至'),('午','鶉火','大暑'),
 ('巳','鶉尾','處暑'),('辰','壽星','秋分'),('卯','大火','霜降'),
 ('寅','析木','小雪'),('丑','星紀','冬至'),('子','元枵','大寒'),
)
# NLC416-12jh005348-45347 image 12. Read name with each branch.
GUIDE=(
 ('雨水','娵訾','亥','登明'),('春分','降婁','戌','河魁'),('穀雨','大梁','酉','從魁'),
 ('小滿','實沈','申','傳送'),('夏至','鶉首','未','小吉'),('大暑','鶉火','午','勝光'),
 ('處暑','鶉尾','巳','太乙'),('秋分','壽星','辰','天罡'),('霜降','大火','卯','太沖'),
 ('小雪','析木','寅','功曹'),('冬至','星紀','丑','大吉'),('大寒','玄枵','子','神后'),
)


def compare():
    # Preserve 元 / 玄. No equivalence rule used to join records.
    z={t:(p,n) for p,n,t in ZHI}
    g={t:(p,n) for t,n,p,_ in GUIDE}
    return [(t,p,z[t][0],g[t][0],n,z[t][1],g[t][1]) for _,_,t,_,n,p in JIAN]


def leap_witness():
    # Renzi image 18 and 19. The previous year's stem-branch positions play no role.
    # Origin = first day of leap month 7, start of 子正. Use header quarters alone.
    cs=-1440 + 22*60 + 2*15
    bl=15*1440 + 10*60
    qf=30*1440 + 18*60 + 15
    for a,b,c in product(range(15),repeat=3):
        yield cs+a, bl+b, qf+c


if __name__=='__main__':
    for row in compare():
        print(*row)
    print('序列数',sum(1 for _ in leap_witness()))
    print('各端最短间距/分',min(b-a for a,b,c in leap_witness()),min(c-b for a,b,c in leap_witness()))
