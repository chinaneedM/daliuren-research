import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["jiuchou-domain-3399","jiuchou-titles-3400","jiuchou-time-3401","jiuchou-pictures-3402"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Jiuchou(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_domain(self):
        self.assertEqual(len(self.x['rows']),120)
        for n,t in self.x['totals'].items():
            self.assertEqual((t['stem'],t['branch'],t['chouOnMiddle']),(10,10,40))
            self.assertEqual(t['strict']+t['extension'],12 if n=='T' else 13)
            self.assertEqual(t['strictBranch'],3 if n=='F' else 0)

    def test_titles(self):
        v=self.y['tests']
        self.assertEqual([len(v[k]['shared']) for k in ('onStem','onBranch','either','strict')],[5,3,8,0])
        self.assertEqual(len(v['either']['others']),12)

    def test_hours(self):
        self.assertTrue(all(m['big']!=m['small'] for m in self.z['months']))
        self.assertTrue(all(len(r)==4 for r in self.z['rows'].values()))
        self.assertEqual([sum(p[q] for r in self.z['rows'].values() for p in r)
                          for q in ['matchBig','matchSmall','bothInLessons','bothInS','bothInUnion','bothInAlt','bothInAltUnion']],
                         [28,10,6,0,14,0,14])

    def test_readings(self):
        for k in ['戊寅11','己卯3','己卯6','己卯12']:
            self.assertTrue(self.w[k]['isDayBranch'])
            self.assertFalse(self.w[k]['isChen'])
        self.assertTrue(self.w['乙亥12']['isChen'])
        self.assertEqual(self.w['乙卯3']['gods']['A'][1],'白玄后')
        self.assertEqual([self.w[k]['match'] for k in ('乙卯3','己卯3','辛卯3')],[['F'],['F'],list('KTDSY')])
