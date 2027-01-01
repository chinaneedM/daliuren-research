import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['double-attack-3123','year-cross-3124','season-gate-3125','wealth-grave-3126']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Relations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_pairs(self):
        a,c,d=[{k for k,v in self.x.items() if v[tag]} for tag in ('direct','cross','reverse')]
        self.assertEqual([len(x) for x in (a,c,d,a&c,a&d,c&d)],[36,28,32,10,0,0])
        self.assertTrue({'辛未5','丁亥8'}<=a)
        self.assertTrue({'甲子5','癸巳2','壬午12','庚子8','乙亥4','辛丑9'}<=c)
        self.assertIn('甲子9',d)
        self.assertFalse(any(r['xg']==r['yb']=='生' for r in self.x.values() if r['cross']))
        self.assertEqual(sum(len(set(self.x[k]['tops']))==4 for k in c),20)

    def test_annual(self):
        self.assertEqual(len(self.y),1728)
        self.assertEqual([sum(r[i]=='1' for r in self.y.values()) for i in range(2,8)],
                         [74,74,672,672,144,14])
        self.assertFalse(any(r[6]=='1' and '1' in r[2:4] for r in self.y.values()))
        self.assertEqual(self.y['子寅9'],'辰午100000')
        self.assertEqual(self.y['辰午9'],'申戌000000')
        self.assertEqual(self.y['午子5'],'寅申001111')
        self.assertEqual(self.y['寅午3'],'子辰001000')

    def test_tomb(self):
        self.assertEqual([sum(r['first'][n] is True for r in self.z.values()) for n in 'KTDFSY'],
                         [45,36,45,46,44,44])
        self.assertFalse(any(any(r['first'].values()) for k,r in self.z.items() if k[0]=='甲'))
        self.assertEqual({k for k,r in self.z.items() if k[0]=='乙' and '1' in r['positions']
                          and any(r['first'].values())},{'乙丑10','乙未10','乙亥10','乙酉10','乙巳10'})
        self.assertTrue(self.z['甲辰8']['ding'])
        self.assertEqual(self.z['乙丑10']['positions'],'14')
        self.assertEqual(self.z['乙丑10']['direction'],'1')
        self.assertEqual(self.z['丁卯6']['season'],'冬')
        self.assertEqual({k for k,r in self.z.items() if not r['positions'] and r['first']['D']},
                         {'庚申10','辛酉2'})

    def test_wealth(self):
        self.assertEqual([sum(r['wealth'] and (r['first'][n] or '-')[0]==r['tomb']
                              for r in self.w.values()) for n in 'KTDFSY'],[14,14,14,15,13,13])
        self.assertEqual(X['L']['X']['tables']()['S']['甲午3'],'寅子戌')
        self.assertEqual(self.w['甲午3']['first']['S'],'寅辰')
        self.assertEqual(self.w['甲午3']['first']['D'],'戌子')
        self.assertEqual(self.w['甲午5']['first']['F'],'戌寅')
        self.assertIsNone(self.w['甲午5']['first']['D'])
        for n in 'KTDFSY':
            self.assertEqual(sum(r['door'] and set(r['first'][n] or '-')<=set('卯酉')
                                 for r in self.w.values()),16)
            self.assertEqual(self.w['乙卯12']['first'][n],'辰卯')
