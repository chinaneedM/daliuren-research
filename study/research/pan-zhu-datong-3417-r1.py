
from pathlib import Path
from datetime import date,timedelta
from fractions import Fraction as F
import json
import runpy
P=runpy.run_path(str(Path(__file__).with_name('guimu-datong-3406-r1.py')))
cycle=P['cycle']
jdn=P['jdn']
qi=P['qi']
CASES={'甲子2':('庚戌',1,2,1),'癸酉5':('己巳',1,1,9),'乙巳5':('甲子',8,16,17)}


FIRST={'1450-01-19':'丁未','1491-02-04':'戊申','1504-09-05':'己丑','1551-01-21':'庚申'}


def audit():
    rows={}
    for key,(year,m,term,h) in CASES.items():
        day=next(i for i in range(60) if cycle(i)==key[:2])
        rows[key]={}
        for y in range(1368,1645):
            if cycle(y-1984-int(m==1))!=year:
                continue
            anchor=date(y,m,15 if m==1 else 31)
            dt=anchor+timedelta(days=(day-jdn(anchor)-49+30)%60-30)
            assert cycle((dt-date(2000,1,7)).days)==key[:2]
            models={}
            for name,variable in [('D',False),('S',True)]:
                origin=(jdn(anchor)+49)%60
                left=(qi(y,term,variable)-origin+30)%60-30+(anchor-dt).days
                width=(qi(y,term+1,variable)-qi(y,term,variable))%60
                assert abs(left-(anchor-dt).days)<14
                right=left+width
                codes='full' if left<=F(h,24) and right>=F(h+2,24) else (
                      'part' if right>F(h,24) and left<F(h+2,24) else 'none')
                models[name]=dict(left=round(float(left),5),right=round(float(right),5),status=codes)
            if dt.isoformat() in FIRST:
                first=FIRST[dt.isoformat()]
                offset=(day-next(i for i in range(60) if cycle(i)==first))%60
                assert offset<30 and cycle(jdn(dt-timedelta(days=offset))+49)==first
                models['lunar']=dict(first=first,day=offset+1)
            rows[key][dt.isoformat()]=models
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
