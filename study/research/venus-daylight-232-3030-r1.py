"""Optional research-only Swiss Ephemeris check of Venus, not the unknown comet.

Moshier geocentric positions and geometric altitudes; no claim of naked-eye
visibility. Site and thresholds are explicit comparison assumptions.
"""
from math import acos, cos, degrees, radians, sin
from pathlib import Path
import runpy
import swisseph as swe

M = runpy.run_path(str(Path(__file__).with_name('comet-and-chronology-3029-r1.py')))
M['STARS'].update({
    'phi Sgr': (M['hms'](18,45,39.389543),M['dms'](-1,26,59,26.8175),49.919,-0.090),
    'beta1 Cap': (M['hms'](20,21,0.666598),M['dms'](-1,14,46,53.067367),44.133,0.360),
})
SITE = (112.45,34.62,0)
FLAGS = swe.FLG_MOSEPH | swe.FLG_EQUATORIAL


def angle(a,b):
    r,d = map(radians,a[:2]); R,D = map(radians,b[:2])
    return degrees(acos(max(-1,min(1,sin(d)*sin(D)+cos(d)*cos(D)*cos(r-R)))))


def sample(jd):
    sun = swe.calc_ut(jd,swe.SUN,FLAGS)[0]
    ven = swe.calc_ut(jd,swe.VENUS,FLAGS)[0]
    hs = swe.azalt(jd,swe.EQU2HOR,SITE,0,0,sun[:3])[1]
    hv = swe.azalt(jd,swe.EQU2HOR,SITE,0,0,ven[:3])[1]
    p = swe.pheno_ut(jd,swe.VENUS,swe.FLG_MOSEPH)
    return hs,hv,angle(sun,ven),p[4]


def local_jd(offset=0,hour=12):
    return swe.julday(232,12,3,hour-SITE[0]/15,swe.JUL_CAL)+offset


def strip(jd):
    # Mean equator of date, no nutation. Compare historical candidate determinative
    # star meridians, not the outline of the six-star figure.
    tt = jd+swe.deltat(jd)
    left = M['position']('phi Sgr',tt)[0]
    right = M['position']('beta1 Cap',tt)[0]
    v = swe.calc_ut(jd,swe.VENUS,FLAGS|swe.FLG_NONUT)[0]
    return left,v[0],right,M['strip_distance'](*v[:2],left,right)


def days(n=90):
    # Days with a sampled simultaneous geometric altitude >= 10 degrees.
    # It is neither a photometric threshold nor evidence for actual observation.
    for day in range(n):
        rows = [sample(local_jd(day,k/4)) for k in range(96)]
        good = [r for r in rows if min(r[0],r[1])>=10]
        noon = rows[48]
        yield day,len(good),noon[2],noon[3]


if __name__ == '__main__':
    print('Swiss',swe.version,'local noon',sample(local_jd()),'RA strip',strip(local_jd()))
    rows=list(days())
    for d,n,a,m in rows[::10]:
        print(d,n,round(a,4),round(m,4))
    for n in (80,81,90):
        rr=rows[:n]
        print('first days',n,'with sample',sum(r[1]>0 for r in rr),'elongation range',min(r[2] for r in rr),max(r[2] for r in rr),'magnitude range',min(r[3] for r in rr),max(r[3] for r in rr))
    assert rows[0][1]>0 and 30<rows[0][2]<50
