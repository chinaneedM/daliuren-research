"""HKO civil-date filter. Lunar month 2 (March) or 8 (September), leap eighth tagged."""
from datetime import date
from pathlib import Path
import json
import runpy

P=runpy.run_path(str(Path(__file__).with_name('lodge-image-3321-r1.py')))
C=runpy.run_path(str(Path(__file__).with_name('four-build-calendar-3288-r1.py')))
# year, month, civil day, lunar day, equinox civil day
HKO=[
    [1907,3,19,6,22],
    [1918,3,21,9,21],
    [1941,3,20,23,21],
    [1952,3,22,27,21],
    [1964,3,19,6,20],
    [1975,3,22,10,21],
    [1987,3,19,20,21],
    [1998,3,21,23,21],
    [2021,3,20,8,20],
    [2032,3,22,11,20],
    [2044,3,19,20,20],
    [2055,3,22,25,20],
    [2067,3,19,5,20],
    [2078,3,21,8,20],
    [1902,3,21,12,21],
    [1925,3,20,26,21],
    [1936,3,22,29,21],
    [1948,3,19,9,21],
    [1959,3,22,14,21],
    [1971,3,19,23,21],
    [1982,3,21,26,21],
    [2005,3,20,11,20],
    [2016,3,22,14,20],
    [2028,3,19,24,20],
    [2039,3,22,28,21],
    [2051,3,19,7,20],
    [2062,3,21,11,20],
    [2085,3,20,25,20],
    [2096,3,22,28,19],
    [1911,9,24,3,24],
    [1934,9,23,15,24],
    [1957,9,22,29,23],
    [1968,9,24,3,23],
    [1991,9,24,17,23],
    [2014,9,23,30,23],
    [2037,9,22,13,23],
    [2048,9,24,17,22],
    [2071,9,24,1,23],
    [2094,9,23,14,22]]
LEAP={2071}
WINDOWS=[(3,[19,20,21,22],['丁卯','癸卯']),(9,[22,23,24],['丁酉'])]


def audit():
    index={(y,m,d):(l,e) for y,m,d,l,e in HKO}
    assert len(index)==len(HKO)
    out={}
    for m,ds,names in WINDOWS:
        for y in range(1901,2101):
            for d in ds:
                when=date(y,m,d)
                n=C['cycle']((when-date(2000,1,7)).days)
                assert n==C['cycle'](C['jdn'](when)+49)
                if n not in names:
                    continue
                day,term=index[y,m,d]
                month=m-1
                styles={h:''.join(P['predict'](h)[month,day]) for h in ('','奎氐',P['HOLD'])} if y not in LEAP else {}
                target={'丁卯':2,'丁酉':5}.get(n)
                out[str(when)]=dict(name=n,month=month,lunarDay=day,leap=y in LEAP,termDay=term,
                        onTerm=term==d,byDate=target==day and y not in LEAP if target else None,
                        readings=styles,source=f'https://www.hko.gov.hk/tc/gts/time/calendar/pdf/files/{y}.pdf')
    assert len(out)==len(index)
    return out


if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
