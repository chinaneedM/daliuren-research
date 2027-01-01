"""A procedural source can coincide with an upper. No transmission tables."""
import json

G='甲乙丙丁戊己庚辛壬癸'
Z='子丑寅卯辰巳午未申酉戌亥'
H=dict(zip(G,'寅辰巳未巳未申戌亥丑'))
GROUPS=['甲乙寅卯','戊己辰戌丑未','壬癸亥子','丙丁巳午','庚辛申酉']


def attacks(a,b):
    return any(a in v and b in GROUPS[(i+1)%5] for i,v in enumerate(GROUPS))


def move(x,d):
    return Z[(Z.index(H.get(x,x))+d)%12]




def select(i,j):
    g,b=G[i%10],Z[i%12]
    d=(1-j)%12
    a,c=move(g,d),move(b,d)
    low=g+a+b+c
    up=''.join(move(x,d) for x in low)
    if any(attacks(x,y) or attacks(y,x) for x,y in zip(low,up)):
        return '直接',up,None
    if d==0:
        return '伏无克',up,None
    if d==6:
        return '无依',up,'寅亥申巳'[Z.index(b)%4]+c+a
    if H[g]==b:
        return '八专',up,(move(a,2) if i%2==0 else move(up[-1],-2))+a+a
    if any(attacks(x,g) or attacks(g,x) for x in up[1:]):
        return '遥',up,None
    if len(set(up))==3:
        return '别责',up,(move(G[(i+5)%10],d) if i%2==0 else move(b,4))+a+a
    assert len(set(up))==4
    return '昴星',up,(move('酉',d)+c+a if i%2==0 else move('酉',-d)+a+c)


def audit():
    rows={}
    counts={}
    for i in range(60):
        for j in range(1,13):
            k=G[i%10]+Z[i%12]+str(j)
            label,up,w=select(i,j)
            counts[label]=counts.get(label,0)+1
            if w:
                equal=''.join(str(h+1) for h,x in enumerate(up) if x==w[0])
                rows[k]=dict(method=label,up=up,w=w,equal=equal)
    return dict(counts=counts,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
