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

# (line, palace of row, three-hills reading) in the monthly lists of volume 1.
SOURCE=[(189,'丑','三邱'),(202,'丑','三邱'),(216,'丑','三邱'),
        (233,'辰','三邱'),(246,'辰','三邱'),(260,'辰','三邱'),
        (277,'未','三邱'),(290,'未','三邱'),(304,'未','三□'),
        (320,'戌','三邱'),(334,'戌','三邱'),(347,'戌','')]
BURIAL=[196,209,223,239,253,266,270,283,297,314,327,341]
BPOS='未未未戌戌戌丑丑丑辰辰辰'
BASE=runpy.run_path(str(Path(__file__).with_name('tianyu-seasons-3338-r1.py')))


def audit():
    source=[]
    for i,(line,palace,reading) in enumerate(SOURCE):
        ph='木火金水'[i//3]
        opposite=move(TOMB[ph],6)
        source.append(dict(month=i+1,line=line,row=palace,read=reading,seasonTomb=TOMB[ph],
                           burialLine=BURIAL[i],burial=BPOS[i],otherEdition={9:'三丘',12:''}.get(i+1),
                           opposite=opposite,confirmed=reading=='三邱' and opposite==palace))
    a=BASE['audit']()['rows']
    checks={}
    for s,season in enumerate('春夏秋冬'):
        hill=source[3*s]['opposite']
        v={}
        for k,x in a.items():
            w=x['tables']['S']
            o=x['variants'][w[0]]
            if o['seasons'][s] not in '死囚':
                continue
            tomb=TOMB[PH[k[0]]]
            v[k]=dict(w=w,enemy=o['enemy'],tomb=tomb,hill=hill,seasonTomb=move(hill,6),
                 day=w[0]==tomb,oppositeDay=w[0]==move(tomb,6),season=w[0]==hill,
                 seasonBurial=w[0]==move(hill,6),dayAny=tomb in w,seasonAny=hill in w,
                 seasonBurialAny=move(hill,6) in w)
        checks[season]=v
    return dict(source=source,rows=checks)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
