import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
T=runpy.run_path(str(ROOT/'research/tomb-inverse-3080-r1.py'))
W=T['D']


class WarTomb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w=W['audit']()
        cls.t=T['audit']()

    def test_replay(self):
        for obj,n in [(self.w,'five-war-3079'),(self.t,'tomb-inverse-3080')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_war(self):
        self.assertEqual(self.w['chains'],{'寅未子巳':5,'酉寅未子':5})
        self.assertEqual(len(self.w['candidates']),8)
        for n,v in self.w['tables'].items():
            self.assertEqual(v['special'],{})
            self.assertEqual(set(v['five']),{x+'酉8' for x in ('己' if n=='F' else '己辛癸')})
            self.assertEqual(set(v['substitute']),{'丁酉8','己酉8'})
            self.assertEqual(v['examples']['戊辰8']['mask'],'00111')

    def test_tomb(self):
        ex=self.t['examples']
        self.assertEqual(len(ex),24)
        for name,m in self.t['models'].items():
            self.assertEqual(sum(name in v['match'] for v in ex.values()),
                             {'五行':24,'十干':13,'寄支':15,'土从火':13}[name])
        m=self.t['models']['五行']
        self.assertEqual(len(set(sum(m.values(),[]))),36)
        for p,count in [('自',13),('互',11)]:
            self.assertEqual(len(m[p+'坐']),count)
            self.assertEqual({k[:2]+str((13-int(k[2:]))%12+1) for k in m[p+'坐']},set(m[p+'乘']))

    def test_night(self):
        ex=self.t['examples']
        a=ex['自乘甲申未']
        self.assertEqual((a['key'],a['void'],a['void_xy']),('甲申8','午未','10'))
        self.assertEqual(a['generals']['A'],['空贵','贵空'])
        self.assertEqual(a['generals']['C'],a['generals']['B'][::-1])
        self.assertEqual([ex['互乘'+s]['void_xy'] for s in ('甲申丑未','庚寅未丑','乙未辰未')],['01','10','10'])
