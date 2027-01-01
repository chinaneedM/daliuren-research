"""Fit the first vertical edge to a square whose top runs 巳午未申."""
import json

Z='子丑寅卯辰巳午未申酉戌亥'
# Physical rightmost column, top to bottom. Titles give the hour and general.
F={'480/76':['戌','申','午未申酉'],'480/100a':['卯','子','巳午未申'],
   '480/100b':['卯','寅','未申酉戌'],'480/114':['申','卯','卯辰巳午'],
   '480/115':['寅','子','午未申酉'],'481/5':['寅','巳','亥子丑寅']}


def read(z,step):
    return ''.join(Z[(z+i*step)%12] for i in range(4))


def audit():
    options={}
    pages={}
    for k,(h,m,w) in F.items():
        d=(Z.index(m)-Z.index(h))%12
        pages[k]=dict(delta=d,printed=w,top=read(5+d,1),wrongTop=(Z.index(w[0])-5)%12)
    for a in (2,5,8,11):
        for sign in (1,-1):
            options[Z[a]+str(sign)]=[k for k,v in pages.items() if read(a+v['delta'],sign)==v['printed']]
    return dict(pages=pages,options=options)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
