import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['danger-wealth-3168','water-ding-3169','two-horses-3170','match-general-3171']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class TestWaterDing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_danger(self):
        d,h=self.x['danger'],self.x['hurry']
        self.assertEqual((len(d),len(h)),(28,12))
        self.assertEqual(sum(v['listed'] for v in d.values()),10)
        self.assertEqual({v['branchToTop'] for v in d.values()},{'生'})
        self.assertEqual({k for k,v in d.items() if v['listed'] and v['mask']=='1'},{'甲戌3','辛卯10'})
        self.assertEqual({k for k,v in h.items() if v['hurts']},{'戊子6','辛卯8'})
        self.assertEqual({k for k,v in h.items() if v['tomb']},{'乙未10'})
        for v in self.x['empty']['丙子9']['words'].values():
            self.assertEqual((v['mask'],v['generals']),('120',['朱阴空','贵常勾']))

    def test_sites(self):
        t=self.y['obs']
        self.assertEqual(len(t),144)
        for v in t.values():
            self.assertNotIn(v['required'],v['control'])
            self.assertEqual(len(v['control']),4 if v['target']=='亥' else 2)
        for n,count in zip('KTDFSY',[47,38,46,47,45,45]):
            a={k for k,v in t.items() if v['words'][n]['core']}
            b={k for k,v in t.items() if v['words'][n]['wide']}
            self.assertEqual(len(a),count)
            self.assertEqual(b-a,{'壬'+u+'6' for u in '申辰寅子戌'})
            self.assertEqual(t['癸丑7']['words'][n]['p'],'干支初末')
            self.assertEqual(t['癸未1']['words'][n]['p'],'干初')
        self.assertEqual(t['癸丑7']['control'],'申酉')

    def test_horses(self):
        a,b=[{k for k,v in self.z.items() if v[field]} for field in 'DH']
        self.assertEqual((len(a),len(b),len(a|b)),(12,12,22))
        self.assertEqual(a&b,{'己丑','癸亥'})
        self.assertTrue(all(self.z[k]['same'] for k in a&b))
        self.assertTrue(self.z['癸巳']['same'])
        self.assertNotIn('癸巳',a|b)
        self.assertFalse(any(v['months'] for v in self.z.values()))

    def test_match(self):
        a,b=self.w['birth'],self.w['ox']
        self.assertEqual(len(a),19)
        self.assertEqual(sum('寅' in v['variants'] for v in a.values()),11)
        self.assertEqual(set(b),{'乙丑2夜','己丑2夜','丙子12夜','壬子12昼'})
        for k,v in b.items():
            self.assertEqual({f for f in v['first'].values() if f is not None},{k[1]=='丑'})
        for w in self.w['gui']['癸亥3']['words'].values():
            self.assertEqual(w['word'],'未巳卯')
            self.assertEqual(w['generals'][1],'常阴贵')
