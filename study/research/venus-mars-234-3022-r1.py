"""A08: independent Venus-Mars check. Dates Julian, Luoyang candidate site.
Optional research dependency: pyswisseph==2.10.3.2 (Swiss Ephemeris 2.10.03).
No ephemeris files required for Moshier. This is not production software.
"""
from math import acos, cos, sin, radians, degrees, floor
import json

STEMS='甲乙丙丁戊己庚辛壬癸'; BRANCHES='子丑寅卯辰巳午未申酉戌亥'
LON,LAT=112.45,34.62


def day_name(jd_noon):
    # JDN 2451551 = Gregorian 2000-01-07 甲子, not a lunar month anchor.
    n=(floor(jd_noon+0.5)+49)%60
    return STEMS[n%10]+BRANCHES[n%12]


def sep(a,b):
    x,y=radians(a[1]),radians(b[1]); d=radians(a[0]-b[0])
    return degrees(acos(max(-1,min(1,sin(x)*sin(y)+cos(x)*cos(y)*cos(d)))))


def calculate():
    import swisseph as s
    if s.version!='2.10.03':
        raise RuntimeError('pin engine version or label as a new reproduction: '+s.version)
    flags=s.FLG_MOSEPH
    s.set_topo(LON,LAT,0)
    def local(m,d,h):
        return s.julday(234,m,d,0,s.JUL_CAL)+(h-LON/15)/24
    def position(jd,p,f):
        a,actual=s.calc_ut(jd,p,f)
        if not actual&s.FLG_MOSEPH:
            raise RuntimeError('unexpected ephemeris')
        return a
    def row(jd,topo=False):
        f=flags|(s.FLG_TOPOCTR if topo else 0)
        eq=[position(jd,p,f|s.FLG_EQUATORIAL) for p in (s.VENUS,s.MARS,s.SUN)]
        ec=[position(jd,p,f) for p in (s.VENUS,s.MARS)]
        alt=[s.azalt(jd,s.EQU2HOR,(LON,LAT,0),0,15,q[:3])[1] for q in eq]
        return {'ut_jd':round(jd,8),'dt_s':round(s.deltat(jd)*86400,3),
                'separation':round(sep(eq[0],eq[1]),6),
                'dec_diff':round(eq[0][1]-eq[1][1],6),'beta_diff':round(ec[0][1]-ec[1][1],6),
                'venus_alt':round(alt[0],6),'mars_alt':round(alt[1],6),'sun_alt':round(alt[2],6)}
    dates=[]
    for m,d in ((2,25),(3,20),(3,21),(4,26)):
        jd=s.julday(234,m,d,12,s.JUL_CAL)
        dates.append({'date':f'0234-{m:02d}-{d:02d} Julian','noon_jd':jd,'day':day_name(jd),
                      '19_lmt_geocentric':row(local(m,d,19)), '19_lmt_topocentric':row(local(m,d,19),True)})
    # A sampling grid, not continuous proof of extrema. Geometric altitude; twilight
    # cut is illustrative, not ancient naked-eye visibility or a known weather state.
    samples=[]
    for d in (20,21):
        for minute in range(0,1440,10):
            samples.append((d,minute,row(local(3,d,minute/60),True)))
    visible=[x for x in samples if min(x[2]['venus_alt'],x[2]['mars_alt'])>0 and x[2]['sun_alt']<-6]
    near=[x for x in visible if x[2]['separation']<1]
    assert near and all(x[2]['dec_diff']>0 and x[2]['beta_diff']>0 for x in near)
    closest=min(samples,key=lambda x:x[2]['separation'])
    sensitivity=[]
    try:
        for d in (20,21):
            jd=local(3,d,19); dt=s.deltat(jd)
            for shift in (-7200,0,7200):
                s.set_delta_t_userdef(dt+shift/86400)
                try:
                    a=row(jd,True)
                    sensitivity.append({'day':d,'dt_shift_s':shift,**a})
                finally:
                    s.set_delta_t_userdef(s.DELTAT_AUTOMATIC)
    finally:
        s.set_delta_t_userdef(s.DELTAT_AUTOMATIC)
    return {'engine':s.version,'site':[LON,LAT,0],'date_system':'Julian; LMT=UT+longitude/15h',
            'dates':dates,'closest_10min_topocentric':closest,'near_twilight_sample_count':len(near),
            'near_min_dec_beta': [min(x[2][k] for x in near) for k in ('dec_diff','beta_diff')],
            'dt_sensitivity_19_lmt':sensitivity}


if __name__=='__main__':
    print(json.dumps(calculate(),ensure_ascii=False,indent=2))
