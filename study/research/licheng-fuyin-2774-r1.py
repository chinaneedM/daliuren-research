"""Check the first ten Fuyin panels and three ordinary textual differences."""
from hashlib import sha256
from pathlib import Path
import json

root=Path(__file__).resolve().parents[1]
data=json.loads((root/'data/licheng-fuyin-2774-r1.json').read_text(encoding='utf-8'))
G,B='甲乙丙丁戊己庚辛壬癸','子丑寅卯辰巳午未申酉戌亥'
lodge=dict(zip(G,'寅辰巳未巳未申戌亥丑'))
element=dict(zip(G+B,'木木火火土土金金水水水土木木土火火土金金土水'))
control=dict(zip('木火土金水','土金水木火'))
xing=dict(zip(B,'卯戌巳子辰申午丑寅酉未亥'))
def shift(x,d):
    return B[(B.index(x)+d)%12]

def fuyin(day):
    stem,b=day
    a=lodge[stem]
    attack=control[element[stem]]==element[a] or control[element[a]]==element[stem]
    first,other=(a,b) if attack or G.index(stem)%2==0 else (b,a)
    middle=other if xing[first]==first else xing[first]
    last=xing[middle]
    if last in (middle,first):
        last=shift(middle,6)
    return first+middle+last

def generals(u,day_noble,night_noble):
    def name(n):
        sense=1 if n in '亥子丑寅卯辰' else -1  # D0 only
        return '贵蛇朱合勾青空虎常玄阴后'[(B.index(u)-B.index(n))*sense%12]
    return name(day_noble)+name(night_noble)

fixed={}
for filename,digest in data['pins'].items():
    raw=(root/filename).read_bytes()
    assert sha256(raw).hexdigest()==digest
    tab=json.loads(raw)
    assert tab['source']['url']==data['comparison']
    blocks={x['day']:x for x in tab['raw_day_blocks']}
    for x in tab['rows']:
        day,j=x['day'],x['column']
        assert x['d']==(1-j)%12
        # Older records differ only in whether the three branch rows contain whitespace.
        parts=[''.join(blocks[day][p].split()) for p in ('first','middle','last')]
        assert all(len(z)==12 and set(z)<=set(B) for z in parts)
        assert x['observed_trans']==''.join(z[j-1] for z in parts)
        assert (day,j) not in fixed
        fixed[day,j]=x
assert len(fixed)==360
ordinary={'甲戌':('子','巳'),'乙未':('丑','辰'),'己亥':('丑','子')}
difference={}
seen=set()
for row in data['rows']:
    day,j=row['day'],row['ju']
    key=day,j
    assert key not in seen
    seen.add(key)
    ref=fixed[key]
    if j==1:
        chain=fuyin(day)
    else:
        first,seat=ordinary[day]
        d=ref['d']
        assert shift(seat,d)==first
        chain=first+shift(first,d)+shift(first,2*d)
    assert chain==row['diagram']==ref['prior_model_trans'],day
    if chain!=ref['observed_trans']:
        difference[day]=ref['observed_trans']
assert seen=={(s+b,1) for s,b in zip(G,B)}|{('甲戌',6),('乙未',4),('己亥',12)}
assert difference=={'乙丑':'辰丑辰','甲戌':'子子寅','乙未':'丑未未','己亥':'丑寅寅'}
assert {k for k,r in fixed.items() if not r['trans_match'] and k in seen}=={
    ('乙丑',1),('甲戌',6),('乙未',4),('己亥',12)}
# Four lessons in printed order 4321. A lower-god conflict is distinct from a middle-god conflict.
a=shift(lodge['乙'],9)
b=shift('未',9)
assert shift(b,9)+b+shift(a,9)+a==data['yiwei']['upper']==fixed['乙未',4]['observed_top']
assert b+'未'+a+'乙'==data['yiwei']['lower']=='辰未丑乙'
assert fixed['乙未',4]['observed_bottom']=='戌未丑乙'
void=set(B)-set(B[:10])
assert void==set('戌亥')
assert fuyin('乙丑')==data['yichou']['graph']=='辰丑戌'
assert {u:generals(u,'子','申') for u in '辰丑戌'}=={'辰':'勾勾','丑':'蛇虎','戌':'阴阴'}
assert [(x,x in void,generals(x,'子','申')[1]) for x in '戌丑辰']==[
    ('戌',True,'阴'),('丑',False,'虎'),('辰',False,'勾')]
assert fuyin('丁卯')==data['dingmao']['graph']=='卯子午'
assert not set('卯子午')&void
assert [generals(u,'亥','酉') for u in '卯子午']==['勾空','蛇玄','虎合']
assert list(generals('卯','亥','酉'))==data['dingmao']['first_generals']
assert generals('子','亥','酉')!='勾空'
print('PASS: ten Fuyin panels, three ordinary panels, four textual differences, separate Yiwei lesson and noble/void controls')
