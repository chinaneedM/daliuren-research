#!/usr/bin/env python3
B='子丑寅卯辰巳午未申酉戌亥';S='甲乙丙丁戊己庚辛壬癸'
def run(day,seq):
 i=next(i for i in range(60) if S[i%10]==day[0] and B[i%12]==day[1]);z=i-i%10
 void=[B[(z+10)%12],B[(z+11)%12]]
 ds=[(B.index(seq[j+1])-B.index(seq[j]))%12 for j in range(2)]
 assert ds[0]==ds[1]
 d=ds[0]
 return dict(day=day,xun=S[z%10]+B[z%12],void=''.join(void),D=d,stages=[(x,B[(B.index(x)-d)%12],x in void,B[(B.index(x)-d)%12] in void) for x in seq])
assert run('丙子','申亥寅')==dict(day='丙子',xun='甲戌',void='申酉',D=3,stages=[('申','巳',True,False),('亥','申',False,True),('寅','亥',False,False)])
assert run('癸巳','戌未辰')==dict(day='癸巳',xun='甲申',void='午未',D=9,stages=[('戌','丑',False,False),('未','戌',True,False),('辰','未',False,True)])
print('PASS: two bounded continuity and void-coordinate controls')
