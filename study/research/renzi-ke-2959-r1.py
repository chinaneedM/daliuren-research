"""What can the five coarse labels identify? Read local minutes separately."""
from pathlib import Path
import runpy

Q=runpy.run_path(str(Path(__file__).with_name('early-qing-terms-2958-r1.py')))
clock=Q['A']['clock']
# Monthly headers on images 17, 18/19, 19, 22, 23. No printed minute here.
HEAD={'处暑':('亥','正',2),'白露':('巳','正',0),'秋分':('酉','正',1),
      '冬至':('卯','初',2),'大寒':('未','正',2)}
# Image 10. Last item lifts 子初 onto the evening part of the same axis.
LOCAL={
 '处暑':{'朝鲜':('子','初',0,14,1),'盛京':('子','初',0,4,1),'浙江福建':('亥','正',3,1,0)},
 '白露':{'朝鲜':('巳','正',3,2,0),'盛京':('巳','正',2,7,0),'浙江福建':('巳','正',1,4,0),
         '江南':('巳','正',1,None,0),'山东':('巳','正',0,12,0),'江西':('巳','初',3,12,0)},
 '秋分':{'朝鲜':('戌','初',0,2,0),'盛京':('酉','正',3,7,0)}
}


def local(term):
    if term in LOCAL:
        return {p:clock(v[:4])+1440*v[4] for p,v in LOCAL[term].items() if v[3] is not None}
    return {p:v for p,v in Q['printed']('康熙十一',term).items() if v is not None}


def minute(term, shifts=None):
    """Signed distance above START of printed quarter, without wrapping a discrepancy."""
    if shifts is None:
        shifts=Q['mei']()
    start=clock((*HEAD[term],0))
    return {p:t-start-shifts[p] for p,t in local(term).items()}


def identified(terms=tuple(HEAD),places=None):
    """Offsets = Mei vector + a shared, integer c. Return inclusive bounds for c."""
    values=[f for term in terms for p,f in minute(term).items() if places is None or p in places]
    if not values:
        raise ValueError('no observations')
    return max(values)-14,min(values)


if __name__=='__main__':
    for term in HEAD:
        print(term,minute(term),identified([term]))
    print('共移分数的闭区间',identified())
