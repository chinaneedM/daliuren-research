"""Cross-index pearl sequences, the single decan wonder and stem methods."""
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


B=runpy.run_path(str(Path(__file__).with_name('boundary-stems-3143-r1.py')))
M=B['M']
# Original-language blocks in the reading edition. Heading line and body locator.
LOC={
 '癸酉12':(2383,False,2390),'乙酉12':(5072,False,5086),'丙戌12':(5318,True,5322),
 '丁酉12':(7665,False,7673),'戊戌12':(7888,True,7896),'己酉12':(10201,True,10208),
 '庚戌12':(10375,True,10379),'辛酉12':(12715,True,12723),'壬戌12':(12944,True,12952),
 '丁卯2':(806,True,824),'己卯2':(3449,True,3453),'辛卯2':(6162,False,6166),
 '癸卯2':(8728,True,8736),'乙卯2':(11108,True,11112)}


def audit():
    result={}
    scope={}
    fits={}
    for k,b,u,xy,t in entries():
        start=move(k[1],-M['ST'].index(k[0]))
        qi='丑亥亥子子丑'[Z.index(start)//2]
        day='午巳辰卯寅丑未申酉戌'[M['ST'].index(k[0])]
        for n,w in t.items():
            row=scope.setdefault(n,dict(known=0,anyDecan=0,dayOnly=0,pearl={}))
            if not known(w):
                continue
            row['known']+=1
            row['anyDecan']+=int(qi in w)
            row['dayOnly']+=int(qi not in w and day in w)
            if set(w)==set('亥子丑'):
                row['pearl'][k]=w
        w=t['S']
        if set(w)!=set('亥子丑'):
            continue
        names=gods(k,u+w)
        if w=='亥子丑':
            fits[k]=dict(dateStem=k[0]=='乙',lessons=u=='巳午戌亥',
                         dayGenerals=names[0]=='青空阴后后贵蛇',
                         firstWonder=w[0]==qi,dayAndNight=names)
        line,title,body=LOC[k]
        methods=B['paths'](k[0],w)
        methods['decan']=M['decan'](k,w)
        result[k]=dict(w=w,up=u,start='甲'+start,wonder=qi,position=w.index(qi)+1,
                       day=day,alsoDay=day in w,methods=methods,
                       matched={m:M['classify'](v) for m,v in methods.items()},
                       titleLine=line,titleNamesThree=title,bodyLine=body)
    return dict(scope=scope,rows=result,diagram=fits)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
