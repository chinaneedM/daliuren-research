"""Vondrak rotation generator for fixed control epochs. Swiss Ephemeris 2.10.03."""
import ctypes as ct, json, swisseph as s
lib=ct.CDLL(s.get_library_path())
lib.swi_precess.argtypes=[ct.POINTER(ct.c_double),ct.c_double,ct.c_int32,ct.c_int];lib.swi_precess.restype=ct.c_int
lib.swi_epsiln.argtypes=[ct.c_double,ct.c_int32];lib.swi_epsiln.restype=ct.c_double
EPOCHS=[('age3500',2026-3500),('age4500',2026-4500),('age4600',2026-4600),('4600BP1950',1950-4600),('age4700',2026-4700),('age5000',2026-5000),('age6500',2026-6500),('age9000',2026-9000)]
def rows():
 for name,y in EPOCHS:
  jd=2451545+365.25*(y-2000)
  cols=[]
  for i in range(3):
   v=(ct.c_double*3)(*(float(j==i) for j in range(3)))
   assert lib.swi_precess(v,jd,0,-1)==0
   cols.append(list(v))
  m=[[cols[j][i] for j in range(3)] for i in range(3)]
  for i in range(3):
   for j in range(3):assert abs(sum(a*b for a,b in zip(m[i],m[j]))-(i==j))<1e-12
  yield [name,y,round(lib.swi_epsiln(jd,0),12),*[round(x,12) for r in m for x in r]]
if __name__=='__main__':print(json.dumps(list(rows()),separators=(',',':')))
