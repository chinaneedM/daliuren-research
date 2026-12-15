"""Research only; Eclipse Predictions by Fred Espenak (EclipseWise.com).
Inputs transcribed from 1145Jun22A and 1147Oct26A prime pages.
Run python study/data/ji_yuan_2295_bessel_screen.py; output CSV to stdout.
Not a production eclipse engine; no terrain or weather.
"""
import math
import csv
import sys
R=math.pi/180
CASES=[
(131,2,902.9,[-.04318,.51548,.00002,-.00001],[.38926,.02676,-.00017,0],[23.3984,-.002,0],[.56050,-.00008,-.00001],[209.7132,14.9992,0],.0045986,(46+36.5/60,147+56/60,160.1/3600)),
(160,11,894.7,[.20871,.48243,.00004,-.00001],[.69687,-.21858,.00005,0],[-14.6264,-.0129,0],[.56103,-.00011,-.00001],[348.8858,15.0012,0],.0047298,(27+36.3/60,27+57.2/60,662.5/3600))]
PLACES=[("Linan",30.25,120.17),("Pingjiang",31.3,120.62),("Yuetai_candidate",34.8,114.35)]
def state(c,lat,lon,t,subtract_again=False):
    i,t0,dt,x,y,d,l1,mu,f1,check=c
    def poly(a):return sum(v*t**k for k,v in enumerate(a))
    p=lat*R;u=math.atan(.99664719*math.tan(p))
    rc=math.cos(u);rs=.99664719*math.sin(u);d=poly(d)*R
    H=(poly(mu)+lon-(dt*1.002738*15/3600 if subtract_again else 0))*R
    xi=rc*math.sin(H)
    eta=rs*math.cos(d)-rc*math.sin(d)*math.cos(H)
    z=rs*math.sin(d)+rc*math.cos(d)*math.cos(H)
    dist=math.hypot(poly(x)-xi,poly(y)-eta)
    gap=dist-(poly(l1)-z*f1)
    alt=math.asin(math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.cos(H))/R
    return dist,gap,alt
def rows():
    for c in CASES:
        i,t0,dt,*_=c
        check=c[-1]
        control=state(c,*check)[0]
        wrong=state(c,*check,subtract_again=True)[0]
        assert control<.0001 and wrong>.04
        for name,lat,lon in PLACES:
            daylight=[];visible=[]
            for j in range(-10800,10801):
                t=j/3600
                _,gap,alt=state(c,lat,lon,t)
                ut=t0+t-dt/3600
                if alt>=-.833:
                    daylight.append((gap,alt,ut))
                    if gap<=0:visible.append(ut)
            gap,alt,ut=min(daylight)
            yield [i,name,lat,lon,round(control,9),round(wrong,9),round(gap,9),round(alt,9),int(bool(visible)),round(visible[0],9) if visible else "",round(visible[-1],9) if visible else ""]
if __name__=="__main__":
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(["i","site","lat","lon","control_axis_residual","double_dt_residual","min_daylight_gap","alt_at_min_gap","visible_grid","first_ut1_hour","last_ut1_hour"])
    out.writerows(rows())
