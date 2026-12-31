"""D8: calendar controls and conditional sky-region constraints, not a comet orbit.

Pure standard library. Julian civil dates; JDN 2451551 = Jiazi.
Star data are rounded modern ICRS/J2000 reference coordinates with linear PM.
IAU 1976 precession from J2000; coarse regional test only.
"""
from math import asin, atan2, cos, degrees, radians, sin

STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'


def jdn(y, m, d):
    """Integer JDN for Julian-calendar noon, no Gregorian cutover."""
    a = (14-m)//12
    yy, mm = y+4800-a, m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083


def gz(y, m, d):
    n = (jdn(y,m,d)-2451551)%60
    return STEMS[n%10]+BRANCHES[n%12]


def month_day(ymd, start, next_start):
    n = jdn(*ymd)-jdn(*start)
    if not 0 <= n < jdn(*next_start)-jdn(*start):
        return None
    return n+1


def hms(h,m,s):
    return 15*(h+m/60+s/3600)


def dms(sign,d,m,s):
    return sign*(d+m/60+s/3600)


# RA, Dec degrees, pm_RA*cos(Dec), pm_Dec in mas/year.
# Modern identifiers are hypotheses for the historical names.
STARS = {
    'alpha Crt': (hms(10,59,46.46516),dms(-1,18,17,55.6304),-462.303,128.614),
    'gamma Crv': (hms(12,15,48.37081),dms(-1,17,32,30.9496),-158.61,21.86),
    'sigma Leo': (hms(11,21,8.1943),dms(1,6,1,45.558),-91.76,-12.83),
    'alpha Com': (hms(13,9,59.285),dms(1,17,31,46.04),-433.13,141.24),
    'gamma Vir': (hms(12,41,39.64344),dms(-1,1,26,57.7421),-614.76,61.34),
    'delta Leo': (hms(11,14,6.50142),dms(1,20,31,25.3853),143.42,-129.88),
}


def position(star, jd, proper_motion=True):
    """Mean equatorial coordinates of date; no nutation or radial motion."""
    ra, dec, pmra, pmdec = STARS[star]
    t = (jd-2451545.0)/36525
    if proper_motion:
        years = 100*t
        ra += pmra*years/3_600_000/cos(radians(dec))
        dec += pmdec*years/3_600_000
    a,d = radians(ra),radians(dec)
    zeta = radians((2306.2181*t+0.30188*t*t+0.017998*t**3)/3600)
    z = radians((2306.2181*t+1.09468*t*t+0.018203*t**3)/3600)
    th = radians((2004.3109*t-0.42665*t*t-0.041833*t**3)/3600)
    A = cos(d)*sin(a+zeta)
    B = cos(th)*cos(d)*cos(a+zeta)-sin(th)*sin(d)
    C = sin(th)*cos(d)*cos(a+zeta)+cos(th)*sin(d)
    return degrees(atan2(A,B)+z)%360, degrees(asin(max(-1,min(1,C))))


def strip_distance(ra, dec, left, right):
    """Min angular distance to a full declination RA strip of width <180 deg.

    Includes polar limits. Not distance to a named asterism polygon.
    """
    width = (right-left)%360
    if not 0 < width < 180:
        raise ValueError('need a nonempty strip narrower than 180 degrees')
    if (ra-left)%360 <= width:
        return 0.0
    sep = min(abs((ra-edge+180)%360-180) for edge in (left,right))
    if sep >= 90:
        return 90-abs(dec)
    return degrees(asin(abs(cos(radians(dec))*sin(radians(sep)))))


def candidate_rows(pm=True):
    jd = jdn(232,12,3)
    pos = {n:position(n,jd,pm) for n in STARS}
    left,right = pos['alpha Crt'][0],pos['gamma Crv'][0]
    return [(n,*pos[n],strip_distance(*pos[n],left,right)) for n in STARS]


def chronology():
    # Explicit month starts from the modern comparative calendar, not a recovered almanac.
    fang = (231,8,21)
    # Shu sixth month and Wei seventh-month reward (same comparative month starts).
    shu_sixth_start, seventh_start, eighth_start = (231,7,17),(231,8,16),(231,9,14)
    comet = (232,12,3)
    return {
        'fang_gz':gz(*fang),
        'fang_wei_seventh_day':month_day(fang,seventh_start,eighth_start),
        'days_after_last_shu_sixth':jdn(*fang)-jdn(*seventh_start)+1,
        'shu_sixth_length':jdn(*seventh_start)-jdn(*shu_sixth_start),
        'comet_gz':gz(*comet),
        'comet_next_gz':gz(232,12,4),
        'comet_wei_eleventh_day':month_day(comet,(232,11,30),(232,12,30)),
        'huaxin_gz':gz(232,1,30),
        'huaxin_days_after_fang':jdn(232,1,30)-jdn(*fang),
    }


if __name__ == '__main__':
    print(chronology())
    for pm in (True,False):
        print('proper_motion',pm)
        for n,a,d,s in candidate_rows(pm):
            print(f'{n:10s} RA={a:8.3f} DEC={d:8.3f} min_strip_distance={s:7.3f}')
