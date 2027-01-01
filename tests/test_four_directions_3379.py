import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["sanyang-hours-3379","four-reverse-3380","four-forward-3381","four-audit-3382"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class FourDirections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_windows(self):
        self.assertEqual(self.x['A']['full'][7],'酉')
        self.assertFalse(any(v['full'][6] for v in self.x.values()))
        self.assertFalse(any(self.x['B']['full']) or any(self.x['C']['full']))
        self.assertEqual(self.x['C']['six']['卯'],['癸巳4'])

    def test_reverse(self):
        c=self.y['counts']['0']
        self.assertEqual((c['aEnd'],c['bEnd'],c['aAny'],c['bAny']),(72,72,115,109))
        self.assertEqual(self.y['rows']['戊子10/1/申'][3:5],['阴白勾','卯午酉'])

    def test_forward(self):
        c=self.z['counts']['1']
        self.assertEqual((c['aEnd'],c['bEnd'],c['aCross'],c['bCross']),(67,73,55,55))
        self.assertEqual(self.z['rows']['乙酉1/10/卯'][3:5],['勾玄六','辰酉卯'])

    def test_independent(self):
        self.assertEqual([self.w[n] for n in ('three','reverse','forward')],[150,504,661])
        self.assertEqual(len(self.w['odd']),44)
        self.assertEqual(self.w['counts']['顺1']['odd'],1)
        self.assertFalse(self.w['changes']['逆'])
        self.assertEqual(len(self.w['changes']['顺']),12)
        self.assertEqual({k.split('/')[0] for k in self.w['changes']['顺']},{'癸酉2','己丑4'})
