import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["double-drain-3197","earth-count-3198","water-creatures-3199","direction-and-trine-3200"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class DoubleDrain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_chain(self):
        self.assertEqual(len(self.x),60)
        self.assertEqual([sum(m in r['mode'] for r in self.x.values()) for m in ['双生','盗','空']],[36,18,12])
        self.assertEqual(self.x['丁未4夜']['general'],'白')
        self.assertEqual({t['w'] for k,r in self.x.items() if k.startswith('庚') for t in r['words'].values()},{'辰申子'})

    def test_earth(self):
        for n in 'KTDFSY':
            a=self.y['丁未7'+n]
            self.assertNotIn([9,8],a['schemes'].values())
            self.assertEqual(a['rows']['昼']['full'],9)
            self.assertEqual(a['rows']['夜']['focused'],6 if n=='T' else 8)
            self.assertEqual(self.y['丁未4'+n]['rows']['夜']['times'],4)

    def test_water(self):
        for n,t in self.z['books'].items():
            self.assertEqual({k for k,v in t.items() if v['water'] and all(v['hit']) and v['group']=='克'},
                             set('戊辰5 戊辰9 戊子9 戊申5 戊申9'.split()))
            self.assertFalse(any(t['乙酉9']['hit']))
            self.assertTrue(all(t['乙丑5']['hit']) and not t['乙丑5']['water'])
        self.assertEqual(len(self.z['empty']),4)

    def test_scope(self):
        for t in self.w['books'].values():
            for v in t.values():
                self.assertEqual(v['each'].count(v['group']),{'同':3,'方':2,'合':1}[v['mode']])
        a=self.w['days']
        self.assertEqual({k[:2] for k in a},{'庚戌','辛亥','丙子','丁丑'})
        self.assertEqual(a['辛亥9']['mask'],'1212')
        self.assertFalse(any(set('寅卯')<=set(r['up']) for k,r in a.items() if k.startswith('庚戌')))
        self.assertEqual([(k,n) for k,r in a.items() if k.startswith('庚戌') for n,w in r['words'].items()
                          if set('寅卯')<=set(w)],[('庚戌2','D')])
