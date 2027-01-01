import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
J=runpy.run_path(str(ROOT/'research/jia-gui-3078-r1.py'))
Q=J['A']


class Qiu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q=Q['audit']()
        cls.j=J['audit']()

    def test_results(self):
        for r,name in [(self.q,'qiu-chou-3077'),(self.j,'jia-gui-3078')]:
            self.assertEqual(r,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_direction(self):
        for t in self.q.values():
            self.assertEqual(set(t['home']),{'甲子6','乙巳5','丙戌5'})
            self.assertTrue(set(Q['TARGET'])<=set(t['night']))
            self.assertFalse(set(Q['TARGET'])&set(t['day']))
            a=t['examples']
            self.assertFalse(a['乙巳5']['day_grave'])
            self.assertEqual(a['乙未5']['home_top'],'亥')
            self.assertFalse(a['丙戌5']['night_attack'])
            self.assertEqual(a['乙巳5']['word'],a['丙戌5']['word'])
            for k in Q['TARGET']:
                self.assertFalse(a[k]['seat_attack'])
                self.assertEqual(a[k]['seat'],dict(木='未',金='丑')[Q['G'][a[k]['word'][0]]])

    def test_profiles(self):
        for n,v in self.j.items():
            sys=v['by_system']
            self.assertEqual(len({s['first'] for s in sys.values()}),1)
            for p,profile in sys.items():
                self.assertEqual(set(profile['triple']),{'乙'+b+'8'+('夜' if p=='C' else '昼') for b in '丑卯巳亥'})
                self.assertEqual(set(profile['gui']),{'癸'+b+'6'+('昼' if p=='B' else '夜')
                    for b in ('丑卯巳未亥' if n in 'SY' else '丑卯巳未酉亥')})
            for k,r in v['controls'].items():
                if k.startswith('壬') or k in ('甲辰12','甲申6'):
                    self.assertTrue(all(x['clamp'][0]=='1' for x in r['events']))
                if k in ('甲辰5','甲申5'):
                    self.assertEqual([x['clamp'][0] for x in r['events']],['1' if n=='F' else '0']*2)
                for e in r.get('events',[]):
                    self.assertFalse(any(i==j=='1' for i,j in zip(e['clamp'],e['inner'])))
            g=v['controls']['癸酉6']['events']
            self.assertEqual(g[1]['inner'],'000' if n in 'SY' else '101')
            self.assertEqual(g[1]['clamp'],'110' if n in 'SY' else '010')
