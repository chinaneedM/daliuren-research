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
    rows={}
    for k,b,u,x,t in chosen():
        y=seat(k,'丑')
        w=t['S']
        f=w[0]
        rows[k]=dict(title=TITLES.get(k),up=u,base=b,triple=w,seat=y,
                     firstSeat=seat(k,f),lessons=[j+1 for j,z in enumerate(u) if z=='丑'],
                     matches=[n for n,z in t.items() if w==z],
                     rules=dict(onStem=x[0]=='丑',onBranch=x[1]=='丑',either='丑' in x,
                                four='丑' in u,passage='丑' in w,initial=f=='丑',
                                strict=f=='丑' and y in M,comment=(f=='丑' and y in M) or x[1]=='丑',
                                anySeat=y in M,initialOnMiddle=seat(k,f) in M))
    tests={}
    for rule in rows['乙卯3']['rules']:
        pred={k for k,v in rows.items() if v['rules'][rule]}
        tests[rule]=dict(count=len(pred),shared=sorted(pred&set(TITLES)),omitted=sorted(set(TITLES)-pred),
                         others=sorted(pred-set(TITLES)))
    return dict(rows={k:v for k,v in rows.items() if k in TITLES or v['rules']['either']},tests=tests)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
