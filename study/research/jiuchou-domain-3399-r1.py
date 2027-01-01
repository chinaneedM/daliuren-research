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
    found={k[:2] for k,*_ in entries() if k[0] in '乙戊己辛壬' and k[1] in M}
    assert found==set(DAYS)
    rows={}
    totals={}
    for k,b,u,x,t in chosen():
        y=seat(k,'丑')
        stem=x[0]=='丑'
        branch=x[1]=='丑'
        assert not (stem and branch)
        rows[k]=dict(b=b,up=u,chouSeat=y,stem=stem,branch=branch,tables=t)
        for n,w in t.items():
            c=totals.setdefault(n,Counter())
            c['chouOnMiddle']+=int(y in M)
            c['stem']+=int(stem)
            c['branch']+=int(branch)
            if not known(w):
                c['missing']+=1
                continue
            f=w[0]=='丑'
            strict=f and y in M
            c['chouFirst']+=int(f)
            c['strict']+=int(strict)
            c['strictBranch']+=int(strict and branch)
            c['extension']+=int(branch and not f)
            c['anyChou']+=int('丑' in w)
            c['initialSeatMiddle']+=int(seat(k,w[0]) in M)
    return dict(rows=rows,totals=totals)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
