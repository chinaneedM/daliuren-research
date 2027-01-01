from datetime import date
from pathlib import Path
import json
import runpy

C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
annual=runpy.run_path(str(Path(__file__).with_name('paired-age-3373-r1.py')))['annual']
TERMS={1912:8,1935:8,1946:8,1958:8,1969:8,1992:7,2015:8,2026:7,2038:7,2049:7,2072:6,2095:7}
ON_DAY={1969:[6,26,23,23],1992:[7,9,22,23],2095:[7,8,22,23]}


def audit():
    rows={}
    for y in range(1901,2101):
        for d in range(6,10):
            dt=date(y,8,d)
            gz=C['cycle'](C['jdn'](dt)+49)
            assert gz==C['cycle']((dt-date(2000,1,7)).days)
            if gz!='乙卯':
                continue
            row=dict(year=C['cycle'](y-1984),term=TERMS[y],offset=d-TERMS[y],
                     source=f'https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/{y}.pdf')
            if d==TERMS[y]:
                m,l,heat,limit=ON_DAY[y]
                row.update(lunar=[m,l],fromLunar='午巳'[m-6],fromTerms='午',
                           boundaries=[f'07-{heat}',f'08-{limit}'],ages={})
                for mode in ['fixed','xun']:
                    candidates=[]
                    for a in range(1,61):
                        for side in '男女':
                            b,z=annual(y-1984,a,side,mode=='xun')
                            if b[1]=='卯' and z=='卯':
                                candidates.append([a,side,b])
                    row['ages'][mode]=candidates
            rows[str(dt)]=row
    assert set(ON_DAY)=={int(k[:4]) for k,v in rows.items() if not v['offset']}
    assert len(rows)==len(TERMS)
    return rows


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
