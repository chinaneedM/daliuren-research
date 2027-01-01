from pathlib import Path
import json
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
V=runpy.run_path(str(ROOT/'research/void-chains-3073-r1.py'))
M=V['M']


class MuVoid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=M['audit']()
        cls.v=V['audit']()

    def test_replay(self):
        for data,name in [(self.m,'mu-chains-3072'),(self.v,'void-chains-3073')]:
            self.assertEqual(data,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_mus(self):
        x=self.m['examples']
        self.assertEqual(len(x),17)
        self.assertEqual(sum(s=='□□□' for r in x.values() for s in r['readings'].values()),5)
        for k,r in x.items():
            self.assertLessEqual(set(r['readings'].values()),{r['expected'],'□□□'})
            self.assertTrue(r['mid_tombs_first'])
            self.assertFalse(r['mid_tombs_last'])
            self.assertEqual(r['last_seat'],r['expected'][1])
        for key in ['辛未8','丙子8']:
            self.assertEqual(x[key]['virtue_positions'],{'regular':1,'xu_if_bing_xin':2})
        self.assertEqual(x['辛未8']['element'],'克')
        self.assertFalse(x['辛未8']['mid_tombs_day'])
        self.assertEqual(x['戊戌8']['life'],{'申':True,'寅':False})
        self.assertEqual(self.m['negative']['己酉8'],['未子巳']*6)
        for n,d in self.m['chains'].items():
            for s in ['亥辰酉','丑酉巳','辰子申']:
                self.assertEqual(d[s],[])
            for w,keys in d.items():
                self.assertTrue(all(k[2:]==('8' if w[0] in '寅巳申亥' else '5') for k in keys))

    def test_marks(self):
        for n,v in self.v.items():
            self.assertEqual(v['daily_modes']['strict']['maximum'],1)
            self.assertEqual(v['counts']['equal'],1)
            self.assertEqual(v['counts']['link'],v['counts']['successor'])
            self.assertEqual(v['cases']['己未11']['seats'],'未未未')
            self.assertEqual(v['cases']['己未11']['word'],'酉酉酉')
            self.assertEqual(v['cases']['甲子10']['marks'],'012')
            self.assertEqual(v['cases']['己未1']['marks'],'030')
            self.assertEqual(v['cases']['辛卯4']['marks'],'010')
            self.assertEqual(v['cases']['辛未12']['marks'],'030')
            for k,r in v['cases'].items():
                for c,x,y in zip(r['marks'],r['word'],r['seats']):
                    self.assertEqual(M['MOVE'](y,1-int(k[2:])),x)
                    self.assertEqual(c in '13',x in r['void'])
                    self.assertEqual(c in '23',y in r['void'])
        s=self.v['S']
        self.assertEqual(s['daily_modes']['solid']['five'],['乙丑','己巳'])
        self.assertEqual(s['counts']['strict'],13)
        self.assertEqual(s['counts']['solid'],85)
        self.assertEqual(s['counts']['link'],71)
        self.assertEqual(s['cases']['乙未3']['marks'],'021')
