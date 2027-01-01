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


def down(a,b,x,y):
    return r(a,y)==r(b,x)=='克'


def up(a,b,x,y):
    return r(y,a)==r(x,b)=='克'

RAW={
    '血支':['丑寅卯辰巳午未申酉戌亥子',[189,203,218,233,247,262,277,291,306,320,335,336]],
    '血忌':['丑未寅申卯酉辰戌巳亥午子',[189,209,217,237,245,265,273,293,301,322,329,336]],
    '五墓':['未未未戌戌戌丑丑丑辰辰辰',[196,209,223,239,253,266,270,283,297,314,327,341]],
    '三邱':['丑丑丑辰辰辰未未？戌戌？',[189,202,216,233,246,260,277,290,304,320,334,347]]
}


def audit():
    months=[]
    for i in range(12):
        build=move('寅',i)
        f={'血支':move(build,-1),'血忌':move('丑',i//2+6*(i%2)),
           '五墓':TOMB['木火金水'[i//3]]}
        f['三邱']=move(f['五墓'],6)
        diffs=[a for a in RAW if RAW[a][0][i]!=f[a]]
        months.append(dict(n=i+1,build=build,derived=f,diffs=diffs))
    cases={}
    for k,b,u,x,t in entries():
        if k!='乙丑10':
            continue
        cases[k]=dict(base=b,up=u,tables=t,dayTomb=TOMB[PH[k[0]]],branchTomb=TOMB[PH[k[1]]],
                      firstMatches={a:[v['n'] for v in months if v['derived'][a]==t['S'][0]] for a in RAW})
    return dict(raw=RAW,months=months,cases=cases)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
