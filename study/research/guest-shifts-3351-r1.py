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


def plate(name,j,h):
    return name+str(1+(Z.index(h)-Z.index(j))%12)


def guest(j):
    return move(j,5 if Z.index(j)%2 else -3)


def audit():
    index={k:(u,t) for k,b,u,x,t in entries() if k.startswith('乙酉')}
    def read(j,h):
        k=plate('乙酉',j,h)
        up,t=index[k]
        return dict(k=k,j=j,h=h,up=up,tables=t,fits=up=='申子丑巳',
                    exact=(j+h=='丑酉' and up=='申子丑巳'),both=r(h,'乙')==r(t['S'][0],'乙')=='克')
    shifts={}
    for j in Z:
        cycle=[j]
        for _ in range(12):
            cycle.append(guest(cycle[-1]))
        assert len(set(cycle[:-1]))==12 and cycle[12]==j
        shifts[j]=dict(sequence=''.join(cycle),firstChou=cycle.index('丑')+1,methods={
            'same':read(j,'酉'),'dayFromGeneral':read(move(j,-5),'酉'),
            'dayFromHour':read(move('酉',-5),'酉'),'hourThreeAhead':read(j,move('酉',3)),
            'hourFiveBack':read(j,move('酉',-5)),'jin':read(guest(j),'酉'),
            'includeBase':read(move(j,-4),'酉'),'oppositeDirection':read(move(j,5),'酉')})
    return dict(hourFixed=[read(j,'酉') for j in Z],shifts=shifts)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
