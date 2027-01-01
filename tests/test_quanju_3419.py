import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["quanju-titles-3419","runxia-generals-3420","yanshang-seats-3421","quzhi-stems-3422"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Quanju(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_titles(self):
        self.assertEqual(len(X['LABELS']),115)
        for n,count in zip('KTDFSY',[108,101,109,113,108,107]):
            self.assertEqual(sum(n in t['tables'] and t['match']=='正'
                             for v in self.x.values() for t in v['words'].values()),count)
        self.assertFalse(self.x['丁亥10']['words']['午戌寅']['chain'])
        self.assertEqual(self.x['甲辰5']['words']['戌午寅']['tables'],['F'])

    def test_generals(self):
        for n in 'KTDFSY':
            g=[(r,h) for r in self.y.values() if n in r['tables'] for h in r['generals'].values()]
            self.assertTrue(all(('六' in h['g'])==('后' in h['g'])==('白' in h['g']) for _,h in g))
            self.assertFalse(any('六' in h['g'] and '玄' in h['g'] for _,h in g))
            self.assertEqual(sum(bool(r['joins'] and h['six']) for r,h in g),16)
            self.assertEqual(sum(h['same'] for _,h in g),6)
            self.assertEqual(sum(h['same'] and r['tri']=='润下' for r,h in g),3)

    def test_horse(self):
        self.assertEqual(len(self.z['days']),60)
        for d,v in self.z['days'].items():
            self.assertEqual(v['fixed'],'午寅戌'[Z['Z'].index(d[1])%3])
        self.assertEqual([k for k,v in self.z['rows'].items() if v['actual']==v['fixed']],['甲申5'])
        self.assertEqual(set(self.z['rows']['辛酉9']['tables'].values()),{'寅午戌'})

    def test_stems(self):
        for n in 'KTDFSY':
            g=[(k,o['base'],v['group']) for k,o in self.w.items()
               for v in o['words'].values() if n in v['names']]
            self.assertEqual({k[0] for k,b,q in g if q=='三合'},set('乙丁己辛壬癸'))
            self.assertTrue(all(k[2:] in ('5','9') and set(b)&set('亥卯未')
                                for k,b,q in g if q=='三合'))
            self.assertEqual({k for k,b,q in g if q=='方' and k[0] in '甲戊丙庚'},
                             {'丙子12','戊子12','庚子12'})
