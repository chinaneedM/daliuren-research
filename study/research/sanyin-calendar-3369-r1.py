from datetime import date
from pathlib import Path
import json
import runpy

A=runpy.run_path(str(Path(__file__).with_name('sanyin-age-3368-r1.py')))
C=A['C']
cycle=A['cycle']
# year, lunar New Year civil month/day, February dates of Beginning of Spring and Rain Water
HKO=[
    [1901,2,19,4,19],
    [1911,1,30,5,20],
    [1921,2,8,4,19],
    [1923,2,16,5,19],
    [1933,1,26,4,19],
    [1935,2,4,5,19],
    [1945,2,13,4,19],
    [1947,1,22,4,19],
    [1957,1,31,4,19],
    [1967,2,9,4,19],
    [1969,2,17,4,19],
    [1979,1,28,4,19],
    [1981,2,5,4,19],
    [1991,2,15,4,19],
    [2001,1,24,4,18],
    [2003,2,1,4,19],
    [2013,2,10,4,18],
    [2015,2,19,4,19],
    [2025,1,29,3,18],
    [2027,2,6,4,19],
    [2037,2,15,3,18],
    [2047,1,26,4,19],
    [2049,2,2,3,18],
    [2059,2,12,4,19],
    [2061,1,21,3,18],
    [2071,1,31,4,18],
    [2081,2,9,3,18],
    [2083,2,17,3,18],
    [2093,1,27,3,18],
    [2095,2,5,3,18]]


def audit():
    era=A['audit']()
    src={y:(m,d,start,end) for y,m,d,start,end in HKO}
    out={}
    for y in range(1901,2101):
        current=cycle(y-1984)
        people=era[current]
        if not any(people.values()):
            continue
        for d in range(3,21):
            dt=date(y,2,d)
            name=cycle(C['jdn'](dt)+49)
            assert name==cycle((dt-date(2000,1,7)).days)
            if name!='癸丑':
                continue
            m,f,a,b=src[y]
            delta=(dt-date(y,m,f)).days
            assert delta<29
            out[str(dt)]=dict(current=current,people=people,monthOne=delta>=0,
                              lunarDay=delta+1 if delta>=0 else None,
                              sameDay=d in (a,b),inside=a<d<b,full=delta>=0 and a<d<b,
                              data=list(src[y]),link=f'https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/{y}.pdf')
    assert len(out)==len(src)==len(HKO)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
