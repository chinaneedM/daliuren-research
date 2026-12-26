import datetime as dt
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; L='寅辰巳未巳未申戌亥丑'; G='贵蛇朱合勾龙空虎常玄阴后'
N=('丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯')
cycle=[S[i%10]+B[i%12] for i in range(60)]
def h(x,d): return B[(B.index(x)+d)%12]
def profile(day,hour,m,tr):
    i=S.index(day[0]); d=(B.index(m)-B.index(hour))%12; a=h(L[i],d); c=h(day[1],d); u=a+h(a,d)+c+h(c,d); n=N[0 if hour in '卯辰巳午未申' else 1][i]; e=h(n,-d); s=1 if e in '亥子丑寅卯辰' else -1
    labs={h(h(e,k*s),d):g for k,g in enumerate(G)}; head=h(day[1],-i); ds=lambda x:(B.index(x)-B.index(head))%12
    return [d,u,day[0]+a+day[1]+c,n,e,s,head,h(head,10)+h(head,11),''.join(labs[x] for x in tr),''.join(labs[x] for x in u),''.join(S[ds(x)] if ds(x)<10 else '空' for x in tr),''.join(h(x,-d) for x in tr),h('辰',-d),''.join(S[(2*(i%5)+B.index(x))%10] for x in tr)]
rows=[('庚子','酉','申','戌酉申'),('庚子','亥','申','午卯子'),('辛亥','巳','寅','巳寅亥'),('丁巳','卯','子','亥申巳'),('甲子','巳','寅','午卯子')]
expected=[[11,'未午亥戌','庚未子亥','未','申',-1,'午','辰巳','玄阴后','贵蛇常玄','戊丁丙','亥戌酉','巳','丙乙甲'],[9,'巳寅酉午','庚巳子酉','未','戌',-1,'午','辰巳','蛇勾虎','朱龙阴蛇','甲癸庚','酉午卯','未','壬己丙'],[9,'未辰申巳','辛未亥申','午','酉',-1,'辰','寅卯','蛇勾虎','后朱阴蛇','乙空辛','申巳寅','未','癸庚己'],[9,'辰丑寅亥','丁辰巳寅','亥','寅',1,'寅','子丑','贵玄空','龙朱合贵','癸庚丁','寅亥申','未','辛戊乙'],[9,'亥申酉午','甲亥子酉','丑','辰',1,'子','戌亥','龙朱后','阴虎常龙','庚丁甲','酉午卯','未','庚丁甲']]
assert [profile(*r) for r in rows]==expected
for first,next_,day,length,offset in [('戊申','戊寅','己卯',30,31),('辛丑','庚午','己亥',29,58),('戊午','丁亥','丁巳',29,59)]:
    assert (cycle.index(next_)-cycle.index(first))%60==length
    assert (cycle.index(day)-cycle.index(first))%60==offset and offset>=length
for day,offset in [('庚子',14),('丙午',20),('庚戌',24)]: assert (cycle.index(day)-cycle.index('丙戌'))%60==offset
base=dt.date(2000,1,7); start=dt.date(1820,5,12)
assert cycle[(start-base).days%60]=='丙戌'
assert [cycle[(start+dt.timedelta(days=i)-base).days%60] for i in (14,20,24)]==['庚子','丙午','庚戌']
print('PASS: 5 profiles, 3 missing-date cases, 3 exam chronology points')
