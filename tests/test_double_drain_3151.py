import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['double-drain-3151','void-warrior-3152','seated-generals-3153','chain-grudge-3154']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Drain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_drain(self):
        a=self.x
        self.assertEqual([sum(r[f] for r in a.values()) for f in ('direct','cross','births','both')],[54,40,13,35])
        self.assertEqual({k for k,v in a.items() if v['births'] and v['cross']},{'庚寅4','甲申4','己未12'})
        self.assertEqual(sum(r['direct'] and r['cross'] for r in a.values()),10)
        for r in a.values():
            self.assertEqual(r['direct'] and r['cross'],r['direct'] and r['same'])
        self.assertEqual(a['庚辰11']['base'],['克','克'])
        self.assertEqual(a['庚午5']['base'],['受生','受生'])

    def test_warrior(self):
        for k,r in self.y['cases'].items():
            self.assertEqual(r['mask'],'0' if k=='辛丑3' else '1')
            self.assertIn('玄',r['generals'])
            self.assertTrue(all(w[0] in (r['word'],'□') for w in r['words'].values()))
        for n,t in self.y['matches'].items():
            p={**t,**self.y['first_only'][n]}
            self.assertEqual({k for k,x in p.items() if x['on_branch'] and x['kind']=='受克'
                              and x['mask'] in '13'},{'甲子3昼','甲子3夜','丙子5昼'})
            self.assertEqual(p['庚午8夜']['mask'],'2')
            self.assertNotIn('3',[x['mask'] for x in p.values()])

    def test_gold(self):
        for b in '巳酉丑未':
            x=self.z['gold']['癸'+b+'5']
            self.assertEqual(x['earth'][0],'生生生克克克')
            self.assertEqual(set(x['voids'].values()),{'201' if b=='未' else '000'})
        for k,v in self.z['cases'].items():
            if k[0]=='戊' and k.endswith('1'):
                self.assertEqual(v['words']['S']['generals'],['勾白蛇','朱后青'])
                self.assertEqual(v['homes'][0][1]+v['homes'][1][2],'申寅')

    def test_cycle(self):
        self.assertEqual(len(self.w['cycles']),5)
        for n,total in zip('KTDFSY',[10,10,13,12,12,12]):
            t=self.w['books'][n]
            self.assertEqual(len(t),total)
            self.assertEqual(t['己巳10']['word'],'申亥寅')
            self.assertNotIn('己巳12',t)
            self.assertEqual({k for k in t if k.startswith('乙') and k.endswith('6')},
                             {'乙卯6','乙巳6','乙未6','乙亥6'})
            for r in t.values():
                self.assertEqual((r['toStem'],r['counter']),('克','克'))
