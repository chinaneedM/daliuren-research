from pathlib import Path
import json
import runpy

E=runpy.run_path(str(Path(__file__).with_name('empty-gain-3116-r1.py')))
S=E['S']
L=E['L']
Z=S['Z']

r=S['relations']
gods=E['T']['D']['A']['gods']
HOME=runpy.run_path(str(Path(__file__).with_name('seated-generals-3153-r1.py')))['HOME']

move=S['shift']


def entries():
    t=L['X']['tables']()
    for k,xy,_ in S['plates']():
        base=L['Q']['HOMES'][k[0]]+k[1]
        up=''.join(x[0] for x in L['Q']['analyze'](k)['lessons'])
        assert xy==up[::2]
        yield k,base,up,xy,{n:v[k] for n,v in t.items()}


def known(w):
    return L['X']['D']['kind'](w)=='三支'


M=set('子卯午酉')


def middle(w):
    return known(w) and set(w)<=M

PH=S['E']
BIRTH=dict(zip('木火土金水','亥寅申巳申'))
TOMB=dict(zip('木火土金水','未戌辰丑辰'))


def seat(k,z):
    return move(z,int(k[2:])-1)



def top(k,z):
    return move(z,1-int(k[2:]))



from collections import Counter


def hit(a,b):
    return r(a,b)=='克'


def code(k,w,gs):
    ground=''.join(seat(k,z) for z in w)
    upper=''.join(HOME[g] for g in gs)
    return {key:''.join(str(int(hit(a,b))) for a,b in zip(s,t))
            for key,s,t in [('lower',ground,w),('outer',upper,w),('inner',w,upper)]}

TRI={'润下':'申子辰','炎上':'寅午戌','曲直':'亥卯未','从革':'巳酉丑'}
SIDE=dict(zip(TRI,['亥子丑','巳午未','寅卯辰','申酉戌']))


def type_of(w,groups=TRI):
    return next((n for n,z in groups.items() if set(w)==set(z)),'')


def order(w,g):
    return ('+' if w in g*2 else '-')+str(g.index(w[0]))



def step(w):
    if known(w):
        for i in [1,-1]:
            if move(w[0],i)==w[1] and move(w[1],i)==w[2]:
                return i
    return 0



LABELS={"甲子2":[125,"连茹"],"甲子12":[309,"进茹"],"乙丑2":[345,"退茹"],"乙丑12":[530,"进茹"],"丙寅2":[567,"退茹"],"丙寅12":[762,"进茹"],"丁卯2":[806,"退茹"],"丁卯12":[1034,"顺茹"],"戊辰2":[1080,"退茹"],"己巳2":[1343,"连茹"],"庚午2":[1561,"逆茹"],"辛未2":[1732,"退茹"],"壬申2":[1927,"退茹"],"壬申12":[2133,"连茹"],"癸酉2":[2177,"退茹"],"癸酉12":[2383,"进茹"],"甲戌2":[2428,"退茹"],"甲戌12":[2652,"进茹"],"乙亥12":[2793,"连茹"],"丙子2":[2818,"退茹"],"丙子12":[2968,"进茹"],"丁丑2":[2997,"退茹"],"丁丑12":[3155,"进茹"],"戊寅2":[3201,"退茹"],"戊寅12":[3407,"进茹"],"己卯2":[3449,"退茹"],"己卯12":[3655,"进茹"],"庚辰2":[3701,"退茹"],"庚辰12":[3909,"进茹"],"辛巳2":[3951,"退茹"],"辛巳12":[4159,"进茹"],"壬午2":[4196,"退茹"],"壬午12":[4389,"进茹"],"癸未2":[4435,"退茹"],"甲申2":[4664,"退茹"],"甲申12":[4849,"进茹"],"乙酉2":[4885,"退茹"],"乙酉12":[5072,"进茹"],"丙戌2":[5112,"退茹"],"丙戌12":[5318,"进茹"],"丁亥2":[5360,"退茹"],"丁亥12":[5556,"连茹"],"戊子2":[5593,"连茹"],"戊子12":[5774,"连茹"],"己丑2":[5803,"退茹"],"己丑12":[5953,"进茹"],"庚寅2":[5983,"退茹"],"庚寅12":[6132,"进茹"],"壬辰12":[6557,"进茹"],"癸巳2":[6595,"退茹"],"癸巳12":[6783,"连茹"],"甲午2":[6821,"退茹"],"甲午12":[7002,"进茹"],"乙未12":[7222,"进茹"],"丙申2":[7258,"退茹"],"丙申12":[7439,"连茹"],"丁酉2":[7475,"连茹"],"丁酉12":[7665,"进茹"],"戊戌2":[7701,"退茹"],"戊戌12":[7888,"进茹"],"己亥2":[7925,"退茹"],"己亥12":[8112,"进茹"],"庚子2":[8141,"连茹"],"庚子12":[8289,"进茹"],"辛丑2":[8319,"退茹"],"辛丑12":[8466,"进茹"],"壬寅2":[8496,"退茹"],"壬寅12":[8682,"进茹"],"癸卯2":[8728,"退茹"],"癸卯12":[8934,"进茹"],"甲辰2":[8976,"退茹"],"甲辰12":[9189,"进茹"],"乙巳2":[9231,"退茹"],"乙巳12":[9419,"进茹"],"丙午2":[9457,"退茹"],"丙午12":[9642,"进茹"],"丁未12":[9868,"进茹"],"戊申2":[9901,"退茹"],"己酉12":[10201,"进茹"],"庚戌2":[10230,"退茹"],"庚戌12":[10375,"进茹"],"辛亥2":[10404,"退茹"],"辛亥12":[10566,"进茹"],"壬子2":[10592,"退茹"],"壬子12":[10735,"进茹"],"癸丑2":[10765,"退茹"],"癸丑12":[10906,"进茹"],"甲寅2":[10934,"退茹"],"甲寅12":[11079,"进茹"],"乙卯2":[11108,"退茹"],"乙卯12":[11255,"进茹"],"丙辰2":[11285,"退茹"],"丁巳2":[11517,"退茹"],"丁巳12":[11747,"进茹"],"戊午2":[11793,"退茹"],"辛酉12":[12715,"进茹"],"壬戌2":[12756,"退茹"],"壬戌12":[12944,"进茹"],"癸亥2":[12986,"退茹"],"癸亥12":[13179,"进茹"]}


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in LABELS and not any(map(step,t.values())):
            continue
        tag=LABELS.get(k,[0,''])[1]
        direction={'进茹':1,'顺茹':1,'逆茹':-1,'退茹':-1}.get(tag,0)
        words={}
        for w in sorted(set(t.values())):
            d=step(w)
            words[w]=dict(tables=[n for n in t if t[n]==w],d=d,side=type_of(w,SIDE),
                 fit='待' if not known(w) else '无题' if not tag else '不连' if not d else
                     '反' if direction and direction!=d else '同',
                 day_at=w.index(k[1])+1 if k[1] in w else 0)
        rows[k]=dict(title=LABELS.get(k),up=u,words=words)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
