import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['tai-month-3185','mutual-tai-3186','empty-tai-3187','seat-mount-3188']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tai(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_months(self):
        for e,total,first,real in [('子',36,20,13),('午',24,14,9)]:
            t=self.x[e]
            self.assertEqual(len(t),60)
            self.assertTrue(all((v['birth']-v['death'])%12==6 for v in t.values()))
            rows=[v for v in t.values() if v['role']=='克']
            hits=[v for v in rows if v['first']['S']==v['xy'][0]]
            self.assertEqual((len(rows),len(hits),sum(v['mask']=='0' for v in hits)),(total,first,real))
        self.assertEqual(set(self.x['子']['庚辰6']['first'].values()),{'午'})

    def test_earth(self):
        t=self.y
        self.assertEqual((len(t),sum(v['listed'] for v in t.values())),(18,11))
        self.assertEqual([sum(m in v['mask'] for v in t.values()) for m in ('子子','子午','午子','午午')],
                         [9,9,11,11])
        self.assertEqual({v['mask'][0] for v in t.values() if v['listed'] and len(v['mask'])==1},
                         {'子子','午午','子午'})
        for k,v in t.items():
            self.assertEqual(v['xy'],next(xy for a,xy,_ in Y['S']['plates']() if k==a))
            h='寅辰巳未巳未申戌亥丑'['甲乙丙丁戊己庚辛壬癸'.index(k[0])]
            z='子丑寅卯辰巳午未申酉戌亥'
            self.assertEqual((z.index(h)-z.index(k[1]))%12,
                             (z.index(v['xy'][0])-z.index(v['xy'][1]))%12)

    def test_damage(self):
        t=self.z['子']
        self.assertEqual(len(t),120)
        f=lambda field:{k for k,v in t.items() if v[field]}
        self.assertEqual([len(f(a)) for a in ('attack','wide','local','byRole')],[28,84,31,18])
        self.assertEqual(f('byRole'),f('grouped'))
        self.assertEqual(f('grouped')-f('paired'),{'甲戌10','乙亥9'})
        self.assertEqual(f('grouped')-f('attack'),{'戊午6','癸巳8','辛亥8'})

    def test_seats(self):
        for j,allowed,counts in [('六','寅卯辰巳午未',[42,52,0]),('后','戌亥子丑寅卯午未申酉',[84,51,80])]:
            t=list(self.w[j].values())
            self.assertEqual(len(t),240)
            self.assertEqual(set(x['q'] for x in t),set(allowed))
            self.assertEqual([sum(bool(x[f]) for x in t) for f in 'ABC'],counts)
            self.assertFalse(any(x['A']==x['B']!=0 for x in t))
            self.assertEqual(sum(x['A']==x['C']!=0 for x in t),6 if j=='后' else 0)
