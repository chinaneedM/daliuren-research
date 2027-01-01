from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('pohua-example-3360-r1.py')))
Z=P['Z']
move=P['move']
tiger=P['tiger']
seat=P['seat']
take=P['take']
entries=P['entries']
gods=P['gods']
MONTHS=P['MONTHS']
PROFILES=P['PROFILES']

HEADINGS={'庚午11':[1684,'魄化飞魄'],'己卯5':[3510,'魄化飞魂'],'壬辰2':[6371,'魄化']}
PAIR='卯辰巳午未申'


def audit():
    rows={}
    totals={}
    for k,b,u,x,t in entries():
        for p in PROFILES:
            for i in (0,1):
                z=tiger(k,p,i)
                y=seat(k,z)
                first=z==t['S'][0]
                place=y in b
                if i==0:
                    for name,ok in [('first',first),('place',place),('both',place and first)]:
                        if ok:
                            a=totals.setdefault(p+name,[0,0])
                            a[0]+=1
                            a[1]+=int(k in HEADINGS)
                if k not in HEADINGS:
                    continue
                cases=[]
                for m,(w,_,_) in enumerate(MONTHS,1):
                    j=move('子',-m)
                    h=seat(k,j)
                    if (h in PAIR)!=(i==0):
                        continue
                    cases.append(dict(m=m,h=h,j=j,upper=z in w,lower=y in w,
                                      both=first and place and z in w,death=w,
                                      generals=gods(k,t['S'],p)[i]))
                rows.setdefault(k,dict(head=HEADINGS[k],base=b,up=u,tables=t,models={} ))['models'][p+str(i)]=dict(
                     noble=take(k,p,i),white=z,seat=y,first=first,place=place,cases=cases)
    return dict(rows=rows,dayTotals=totals)


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
