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



DAYS='戊子 戊午 壬子 壬午 乙卯 乙酉 己卯 己酉 辛卯 辛酉'.split()
TITLES={'己卯3':3472,'己卯7':3548,'壬午11':4366,'乙酉4':4922,'辛卯10':6297,
        '乙卯3':11123,'戊午5':11862,'戊午6':11885}


def chosen():
    for k,b,u,x,t in entries():
        if k[:2] in DAYS:
            yield k,b,u,x,t


def audit():
    months=[]
    sources=[191,201,225,235,245,255,279,289,299,309,333,343]
    for i in range(12):
        big=move('卯',-3*i)
        small=move('寅',i)
        j=move('亥',-i)
        assert big!=small and big=='卯子酉午卯子酉午卯子酉午'[i]
        months.append(dict(month=i+1,source=sources[i],big=big,small=small,general=j,smallIsMiddle=small in M))
    rows={}
    for k,b,u,x,t in chosen():
        if '丑' not in x and not any(known(w) and w[0]=='丑' and seat(k,'丑') in M for w in t.values()):
            continue
        plans=[]
        for v in months:
            h=seat(k,v['general'])
            if h not in M:
                continue
            assert top(k,h)==v['general']
            big,small=v['big'],v['small']
            w=t['S']
            alt='丑亥酉' if k in ('乙卯3','己卯3') else w
            plans.append(dict(month=v['month'],hour=h,matchBig=h==big,matchSmall=h==small,
                              bothInLessons={big,small}<=set(u),bothInS={big,small}<=set(w),
                              bothInUnion={big,small}<=set(u+w),
                              bothInAlt={big,small}<=set(alt),bothInAltUnion={big,small}<=set(u+alt)))
        rows[k]=plans
    return dict(months=months,rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
