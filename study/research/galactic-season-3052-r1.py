"""Exploratory B02 geometry, not glyph fitting or a historical dating method.
Long-term mean precession via Swiss Ephemeris 2.10.03; fixed ICRS Galactic plane.
Epochs are astronomical Julian years (1 BCE=0); age relative to 2026.0.
No actual paleolithic calendars, observed Milky Way brightness or climate modeled.
"""
import ctypes as ct
import json
from math import sin,cos,asin,acos,atan2,hypot,radians as R,degrees as D
import swisseph as swe
LIB=ct.CDLL(swe.get_library_path())
LIB.swi_precess.argtypes=[ct.POINTER(ct.c_double),ct.c_double,ct.c_int32,ct.c_int]
LIB.swi_precess.restype=ct.c_int
LIB.swi_epsiln.argtypes=[ct.c_double,ct.c_int32]
LIB.swi_epsiln.restype=ct.c_double
# D3 celestial J2000 coordinates, fixed 3051 catalog; nu Cep supplemental public catalog.
GROUPS={
 'Tianjin': {'97165':(-63.7563,45.1308),'99639':(-56.6748,46.8157),'100453':(-54.4429,40.2567),'102098':(-49.642,45.2803),'102488':(-48.4472,33.9703),'103413':(-45.7066,41.1671),'104732':(-41.7659,30.2269),'104887':(-41.3021,38.0453),'105138':(-40.5205,34.8969)},
 'Zaofu': {'107259':(-34.1231,58.78),'109492':(-27.2863,58.2013),'109556':(-27.1226,59.4145),'110991':(-22.7072,58.4152),'107418':(15*(21+45/60+26/3600),61+7/60+14/3600)}
}
NGP=(192.85948,27.12825)
FOUR_STARTS=(315,45,135,225)
EQUINOX_SOLSTICE=(0,90,180,270)

def jd(y):return 2451545.0+365.25*(y-2000)
def unit(a,d):
 a,d=R(a),R(d);return (cos(d)*cos(a),cos(d)*sin(a),sin(d))
def mean_vector(v,y):
 a=(ct.c_double*3)(*v);assert LIB.swi_precess(a,jd(y),0,-1)==0
 assert abs(sum(x*x for x in a)-1)<1e-9
 return tuple(a)
def polar(v):return D(atan2(v[1],v[0]))%360,D(atan2(v[2],hypot(v[0],v[1])))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def clamp(x):return min(1,max(-1,x))
def star_angle(a,d,y,pm=(0,0)):
 # pm in arcsec/yr, RA already projected by cos(dec).
 u=unit(a,d);aa,dd=R(a),R(d);t=y-2000
 east=(-sin(aa),cos(aa),0);north=(-sin(dd)*cos(aa),-sin(dd)*sin(aa),cos(dd))
 v=[x+R(t/3600)*(pm[0]*e+pm[1]*n) for x,e,n in zip(u,east,north)]
 length=hypot(*v);v=mean_vector([x/length for x in v],y)
 return D(acos(clamp(v[2])))
def sun_ra(lam,eps):return atan2(cos(eps)*sin(R(lam)),cos(R(lam)))
def plane_angle(g,lat,lst):
 # Angle between the *planes* (acute). 0 parallel, 90 perpendicular.
 zen=(cos(R(lat))*cos(lst),cos(R(lat))*sin(lst),sin(R(lat)))
 return D(acos(clamp(abs(dot(g,zen)))))
def tilts(y,lat,terms,offset=0):
 eps=LIB.swi_epsiln(jd(y),0);g=mean_vector(unit(*NGP),y)
 return [plane_angle(g,lat,sun_ra(l,eps)+R(180+offset*15)) for l in terms]
def lower_bound(y,lat):
 # minimum acute plane angle over all local sidereal times.
 _,d=polar(mean_vector(unit(*NGP),y))
 return abs(abs(lat)-abs(d))
def alt_pattern_error(a):
 # Test both assignments of alternating horizontal/vertical. Minimax discrepancy.
 return min(max(abs(x-(90*((i+k)%2))) for i,x in enumerate(a)) for k in (0,1))
def epoch_row(y):
 g=polar(mean_vector(unit(*NGP),y));d=star_angle(*GROUPS['Tianjin']['102098'],y)
 return {'year':y,'age_2026':2026-y,'deneb':d,'deneb_pm':star_angle(*GROUPS['Tianjin']['102098'],y,(.003,.002)), 'galactic_pole_dec':g[1],'min_tilt_35':lower_bound(y,35),'four_starts_35':tilts(y,35,FOUR_STARTS),'two_equinox_two_solstice_35':tilts(y,35,EQUINOX_SOLSTICE),'starts_error_35':alt_pattern_error(tilts(y,35,FOUR_STARTS)),'groups':{k:{'pole_distances':{i:star_angle(*x,y) for i,x in group.items()}} for k,group in GROUPS.items()}}
def main():
 assert abs(star_angle(0,90,2000))<1e-8
 assert abs(plane_angle(unit(0,0),0,0))<1e-8
 assert abs(plane_angle(unit(0,0),0,R(90))-90)<1e-8
 targets=[2026-a for a in (21000,20000,19000,18000,17441,17000,16000,15000,14000)]
 rows=[epoch_row(y) for y in targets]
 y=1-15416
 assert y in targets
 scans=range(2026-30000,2026-10000+1,10)
 closest=min((star_angle(*GROUPS['Tianjin']['102098'],z),z) for z in scans)
 closest_pm=min((star_angle(*GROUPS['Tianjin']['102098'],z,(.003,.002)),z) for z in scans)
 # Compare three latitudes, three observing times and both seasonal groups.
 grid=[{'lat':lat,'hour_offset':off,'four_starts':tilts(y,lat,FOUR_STARTS,off),'equinox_solstice':tilts(y,lat,EQUINOX_SOLSTICE,off),'min_possible_tilt':lower_bound(y,lat)} for lat in (25,35,45) for off in (-2,0,2)]
 bounds=[{'year':z,'min_tilt':lower_bound(z,35),'starts_error':alt_pattern_error(tilts(z,35,FOUR_STARTS))} for z in (y-420,y,y+420)]
 # Cross-check analytic lower bound against 1-degree hour-angle grid.
 for lat in (0,25,35,45):
  for z in targets:
   g=mean_vector(unit(*NGP),z)
   n=min(plane_angle(g,lat,R(t)) for t in range(360));a=lower_bound(z,lat)
   assert a-1e-8<=n<=a+.501, (z,lat,n,a)
 # Broader search of alternating pattern with a common observing time and latitude.
 best={}
 for terms,name in ((FOUR_STARTS,'four_starts'),(EQUINOX_SOLSTICE,'equinox_solstice')):
  for lat in (25,35,45):
   best[f'{name}_{lat}']=min((alt_pattern_error(tilts(z,lat,terms)),z) for z in scans)
 print(json.dumps({'swiss':swe.version,'epochs':rows,'deneb_min_10yr_grid':closest,'deneb_pm_min_10yr_grid':closest_pm,'target_year':y,'target_lat_time_grid':grid,'target_420yr_bounds':bounds,'pattern_scan':best},indent=2))
if __name__=='__main__':main()
