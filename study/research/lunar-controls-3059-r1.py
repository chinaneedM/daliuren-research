"""Research-only phase/ingress controls. Modern Swiss ephemeris, not historical lunar tables.
Printed month sizes from SESSION-2980. Gregorian date labels; candidate Beijing 116.4 E.
"""
import json, math
from datetime import date, timedelta
from statistics import median
import swisseph as s
from scipy.optimize import brentq

F=s.FLG_MOSEPH|s.FLG_SPEED
LON=116.4
SIZES=(29,30,30,29,30,29,30,30,29,29,30,29)
FIRST=date(1650,3,2)-timedelta(days=29)

def jd(d): return s.julday(d.year,d.month,d.day,0,s.GREG_CAL)
def ut_local(j,apparent): return j-LON/360 if not apparent else brentq(lambda t:t+LON/360+s.time_equ(t)-j,j-1,j)
def label(j):
    y,m,d,h=s.revjul(j,s.GREG_CAL)
    return f'{y:04d}-{m:02d}-{d:02d} {h:09.6f}'
def local(j,apparent):return j+LON/360+(s.time_equ(j) if apparent else 0)
def signed(x):return (x+180)%360-180
def positions(j):return tuple(s.calc_ut(j,p,F)[0][0] for p in (s.SUN,s.MOON))
def val(j,kind):
    sun,moon=positions(j)
    return (moon-sun)%360 if kind=='phase' else (moon if kind=='moon_ingress' else sun)
def round_minute(x):return math.floor(x*60+0.5)/60

def events(kind,step,apparent):
    # Sample local midnight endpoints, use their UTs for the reference root.
    # Treat the printed-calendar coordinate as an equal-day index for interpolation.
    start=jd(FIRST);stop=start+sum(SIZES)
    days=range(sum(SIZES)+1)
    local_grid=[start+i for i in days]
    uts=[ut_local(t,apparent) for t in local_grid]
    p=[positions(t) for t in uts]
    rows=[]
    for i,(a,b) in enumerate(zip(uts,uts[1:])):
        v=val(a,kind); w=v+signed(val(b,kind)-v)
        assert w>v and w-v<step
        target=(math.floor(v/step)+1)*step
        if target>w:continue
        root=brentq(lambda t:signed(val(t,kind)-target),a,b,xtol=1e-9)
        f=(target-v)/(w-v)
        predicted=local_grid[i]+f
        def vr(pair):
            sun,moon=map(round_minute,pair)
            return (moon-sun)%360 if kind=='phase' else (moon if kind=='moon_ingress' else sun)
        va=v+signed(vr(p[i])-v); wb=w+signed(vr(p[i+1])-w)
        fr=(target-va)/(wb-va)
        round_pred=local_grid[i]+fr
        true=local(root,apparent)
        rows.append(dict(date=str(FIRST+timedelta(days=i)),target=target%360,local=label(true),ut=label(root),true_local_jd=true,interpolation_min=(predicted-true)*1440,rounded_min=(round_pred-true)*1440,rounded_change_day=int(math.floor(round_pred+.5))!=int(math.floor(true+.5)),min_to_midnight=min((true+.5)%1,1-(true+.5)%1)*1440))
    return rows

def stats(rows,k):
    e=[abs(x[k]) for x in rows];return {'n':len(e),'median_abs_min':median(e),'max_abs_min':max(e),'worst':max(rows,key=lambda x:abs(x[k]))}

def main():
    phases=events('phase',90,False); ing=events('moon_ingress',30,False); terms=events('solar_ingress',30,False)
    phases_lat=events('phase',90,True)
    # For printed dates, also compute new moons up to end of month 12, anchored to 1/1.
    moons=[x for x in phases if x['target']==0]; lat_moons=[x for x in phases_lat if x['target']==0]
    heads=[FIRST+timedelta(days=sum(SIZES[:i])) for i in range(12)]
    matches=[(str(d),m['local'],int(math.floor(m['true_local_jd']+.5))==int(jd(d)+.5)) for d,m in zip(heads,moons)]
    assert len(moons)==len(lat_moons)==len(heads)==12
    # Count lunar ingress events relative to solar 30-deg crossings on same local calendar interval.
    out={'version':s.version,'start':str(FIRST),'days':sum(SIZES),'head_matches':matches,'head_lat_matches':[(str(d),m['local'],int(math.floor(m['true_local_jd']+.5))==int(jd(d)+.5)) for d,m in zip(heads,lat_moons)],'phase_by_type':{str(k):stats([x for x in phases if x['target']==k],'interpolation_min') for k in [0,90,180,270]},'lmt':{},'lat_phases':{'stats':stats(phases_lat,'interpolation_min'),'rounded_stats':stats(phases_lat,'rounded_min'),'cross_day_count':sum(x['rounded_change_day'] for x in phases_lat),'rows':phases_lat}}
    for key,rows in [('phases',phases),('moon_ingress',ing),('solar_ingress',terms)]:out['lmt'][key]={'stats':stats(rows,'interpolation_min'),'rounded_stats':stats(rows,'rounded_min'),'cross_day_count':sum(x['rounded_change_day'] for x in rows),'rows':rows}
    # Synthetic same-motion case: no relative rate -> no unique crossing.
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
