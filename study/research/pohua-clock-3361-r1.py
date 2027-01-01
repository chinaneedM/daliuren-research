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

CASES=P['CASES']


def audit():
    rows={}
    for k,b,u,x,t in entries():
        if k not in CASES:
            continue
        n,h,z=CASES[k]
        j=P['jia'](k,h)
        assert j==move('子',-n)
        rows[k]=dict(hour=h,general=j,search=[a for a in Z if P['jia'](k,a)==j],profiles={})
        for p in PROFILES:
            trial=[]
            for i in (0,1):
                white=tiger(k,p,i)
                w=gods(k,t['S'],p)[i]
                fits=white==z and (k!='癸巳4' or w[2]=='蛇')
                trial.append(dict(noble=take(k,p,i),tiger=white,seat=seat(k,white),seq=w,ok=fits))
            rows[k]['profiles'][p]=trial
    results={}
    for p in PROFILES:
        results[p]={}
        for start in Z+'DN':
            day=''.join(move(start,n) for n in range(6)) if start in Z else (Z if start=='D' else '')
            hits=[k for k,v in rows.items() if v['profiles'][p][int(v['hour'] not in day)]['ok']]
            results[p][start]=dict(day=day,hits=hits)
    return dict(rows=rows,results=results,
                allThree={p:[s for s,v in d.items() if len(v['hits'])==3] for p,d in results.items()})


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
