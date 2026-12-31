"""Research-only four-remainder rate and lunar projection controls.
Not a reconstruction of a complete historical lunar ephemeris.
"""
from fractions import Fraction as F
from datetime import date, timedelta
from math import sin, cos, asin, atan2, radians, degrees, sqrt, acos, pi
import json
import swisseph as s
from scipy.optimize import brentq

YEAR=F('365.24218864')
FULL=F(1296000) # modern arcseconds; 360 degree circle
FLAGS=s.FLG_MOSEPH|s.FLG_SPEED
SITE=(116.4,39.9,0)

def arc(d,m,sec=0,micro=0,fine=0):
    return F(d*3600+m*60)+F(sec)+F(micro,60)+F(fine,3600)
def signed(x):return (x+180)%360-180
def rate_controls():
    # Xinfa: printed fundamental mean rates (arcseconds/day, sexagesimal).
    L=arc(13,10,35); A=arc(13,3,53,56); D=arc(13,13,45,39)
    S=arc(0,59,8,20); P=L-A; R=L-D
    rates={'sidereal_like':L,'anomalistic':A,'draconic':D,'synodic':L-S,'apogee':P,'ascending_node':R}
    periods={k:float(FULL/abs(v)) for k,v in rates.items()}
    # Separate, more finely printed apogee rate in the same chapter.
    p=arc(0,6,40,55,6)
    # Ming history, decimal day units. Never read ancient degree as modern degree.
    ming={'purple':F('10227.1792'),'apogee':F('3231.9684'),'node':F('6793.4432')}
    du=[F(28),F('8.848492'),F('18.59910776')]
    periods_ming={k:float(v/YEAR) for k,v in ming.items()}
    old_circles={k:float(v/u) for (k,v),u in zip(ming.items(),du)}
    half=F('5333.6217')-F('1936.9001');assert half*2==ming['node']
    # Qiyao: annual degree amounts, assuming a nominal 360-degree round.
    rh=F(58,3); ke=F('40.7')
    return {'xinfa_rates_arcsec_day':{k:float(v) for k,v in rates.items()},'xinfa_period_days':periods,'xinfa_apogee_fine_period_days':float(FULL/p),'xinfa_apogee_rate_difference_arcsec_day':float(P-p),'ming_period_days':{k:float(v) for k,v in ming.items()},'ming_period_years':periods_ming,'ming_circle_old_degree':old_circles,'ming_node_epoch_difference_days':float(half),'qiyao_nominal_years':[float(360/rh),float(360/ke)],'qiyao_recurrence_residual_deg':[float(93*rh-5*360),float(62*ke-7*360)],'qiyao_18year_shortfall_deg':float(360-18*rh)}

def project(u,i):
    U,I=map(radians,(u,i));return degrees(atan2(cos(I)*sin(U),cos(U)))%360,degrees(asin(sin(I)*sin(U)))
def project_vector(u,i):
    U,I=map(radians,(u,i));x,y,z=cos(U),sin(U)*cos(I),sin(U)*sin(I)
    return degrees(atan2(y,x))%360,degrees(atan2(z,sqrt(x*x+y*y)))
def projection_controls():
    rows=[]
    for i in (5,5+17/60,6*360/365.2575):
        c=cos(radians(i)); maximum=degrees(atan2(1-c,2*sqrt(c)))
        sample=[]
        for n in range(3600):
            u=n/10;l,b=project(u,i);ll,bb=project_vector(u,i)
            assert abs(signed(l-ll))<1e-10 and abs(b-bb)<1e-10
            sample.append(abs(signed(l-u)))
        assert abs(max(sample)-maximum)<1e-6
        rows.append({'inclination_deg':i,'max_lon_difference_arcmin':maximum*60,'grid_max_arcmin':max(sample)*60,'at_45':project(45,i),'at_90':project(90,i)})
    return rows

def pos(j,p,topo=False):return s.calc_ut(j,p,FLAGS|(s.FLG_TOPOCTR if topo else 0))[0]
def angle(a,b):
    a,d,b,e=map(radians,(*a[:2],*b[:2]));return degrees(acos(max(-1,min(1,sin(d)*sin(e)+cos(d)*cos(e)*cos(a-b)))))
def local(j):return j+SITE[0]/360+s.time_equ(j)
def lat_ut(y,m,d,h):
    j=s.julday(y,m,d,h,s.GREG_CAL);return brentq(lambda t:local(t)-j,j-1,j)
def tag(t):
    y,m,d,h=s.revjul(t,s.GREG_CAL);return f'{y:04d}-{m:02d}-{d:02d} {h:.6f}h'
def modern_controls():
    start=s.julday(1650,1,1,0,s.GREG_CAL);N=365
    dates=[start+i for i in range(N+1)]
    keys={'mean_node':s.MEAN_NODE,'true_node':s.TRUE_NODE,'mean_apogee':s.MEAN_APOG,'osculating_apogee':s.OSCU_APOG}
    data={k:[pos(t,p)[0] for t in dates] for k,p in keys.items()}
    av={k:sum(signed(b-a) for a,b in zip(v,v[1:]))/N for k,v in data.items()}
    diffs={k:max(abs(signed(a-b)) for a,b in zip(data[k],data[j])) for k,j in [('true_node','mean_node'),('osculating_apogee','mean_apogee')]}
    # Only named mean elements compared to the long-period historical rates.
    s.set_topo(*SITE)
    j=lat_ut(1631,11,6,6+3/60)
    old_moon=(100+7/60,-(2+47/60+46/3600));old_jup=(100+32/60,-2)
    old_sep=angle(old_moon,old_jup)
    event={'candidate_LAT':tag(local(j)),'UT':tag(j),'text_angular_separation_deg':old_sep,'text_lon_difference_arcmin':25,'text_lat_difference_arcmin':47+46/60}
    for top in (False,True):
        a,b=pos(j,s.MOON,top),pos(j,s.JUPITER,top)
        flag=FLAGS|(s.FLG_TOPOCTR if top else 0)
        radii=[s.pheno_ut(j,p,flag)[3]/2 for p in (s.MOON,s.JUPITER)]
        sep=angle(a,b);assert sep>sum(radii)
        event['topocentric' if top else 'geocentric']={'moon_lonlat':a[:2],'jupiter_lonlat':b[:2],'separation_deg':sep,'sum_angular_radii_deg':sum(radii)}
    fl,ts=s.lun_eclipse_when(s.julday(1631,11,1,0,s.GREG_CAL),s.FLG_MOSEPH)
    return {'modern_mean_motion_deg_day':av,'modern_mean_element_period_days':{k:360/abs(av[k]) for k in ('mean_node','mean_apogee')},'modern_max_mean_vs_other_deg':diffs,'occultation_example':event,'eclipse':{'flag':fl,'max_UT':tag(ts[0]),'max_LAT':tag(local(ts[0]))}}

def main():
    print(json.dumps({'version':s.version,'rates':rate_controls(),'projection':projection_controls(),'modern':modern_controls()},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
