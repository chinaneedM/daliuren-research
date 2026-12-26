#!/usr/bin/env python3
"""Independent bounded checks. No general-selection, shehai or prediction engine."""
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; R='寅辰巳未巳未申戌亥丑'; E=[4,2,0,0,2,1,1,2,3,3,2,4]
def D(upper, lower): return (B.index(upper)-B.index(lower))%12
def h(x,d): return B[(B.index(x)+d)%12]
def elem(x): return S.index(x)//2 if x in S else E[B.index(x)]
def ke(a,b): return (elem(b)-elem(a))%5==2
def core(day,d):
 s,b=day; a=h(R[S.index(s)],d); c=h(b,d); upp=[a,h(a,d),c,h(c,d)]; low=[s,a,b,c]; z=[i+1 for i,(l,u) in enumerate(zip(low,upp)) if ke(l,u)]; k=[i+1 for i,(l,u) in enumerate(zip(low,upp)) if ke(u,l)]; return ''.join(upp),z,k
# New local queries on pinned text fields, not a replacement for old full tables.
assert D('未','戌')==9 and core('癸巳',9)==('戌未寅亥',[],[1]); assert ke('戌','癸')
assert ''.join([ '戌',h('戌',9),h(h('戌',9),9)])=='戌未辰'
assert D('子','丑')==11 and D('丑','子')==1
assert core('甲辰',1)==('卯辰巳午',[2],[]) and core('甲辰',11)==('丑子卯寅',[1,2],[3])
assert core('癸丑',10)==('亥酉亥酉',[3],[]) and D('亥','丑')==10
assert D('卯','辰')==11 and D('子','卯')==9
assert D('午','未')==11 and h('未',11)=='午' and (B.index('午')+B.index('未'))%12==1
for u,d in [('丑',8),('酉',4)]:
 assert D(u,'巳')==d and h('巳',d)==u and set('巳'+u)<set('巳酉丑')
assert '未戌丑'[::-1]=='丑戌未' and [B.index(x)%2 for x in '未戌丑']==[B.index(x)%2 for x in '丑戌未']==[1,0,1]
assert D('卯','亥')==D('午','寅')==4 and D('巳','辰')==D('午','巳')==1
print('PASS: 8 groups; direction, role, alternative group, parity and explicit time controls')
