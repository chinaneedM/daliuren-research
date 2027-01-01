import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
D=runpy.run_path(str(ROOT/'research/dragon-growth-3089-r1.py'))
T=D['T']
H=runpy.run_path(str(ROOT/'research/horse-tiger-3088-r1.py'))


class TigerDragon(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t=T['audit']()
        cls.h=H['audit']()
        cls.d=D['audit']()

    def test_replay(self):
        for obj,n in [(self.t,'tiger-five-3087'),(self.h,'horse-tiger-3088'),(self.d,'dragon-growth-3089')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_five(self):
        for p,v in self.t.items():
            self.assertEqual(sum(v['rings'].values()),288)
            self.assertEqual(sum(v['direct'].values()),24)
            self.assertIn('甲申夜顺' if p=='C' else '甲申昼顺',v['rings'])
            self.assertIn('己5卯昼' if p=='B' else '己5卯夜',v['direct'])
            for n,t in v['five'].items():
                self.assertEqual(sum(t['counts'].values())+sum(t['missing'].values()),288)
                self.assertEqual(sum(m for k,m in t['counts'].items() if '无' not in k),
                                 dict(K=121,T=107,D=127,F=127,S=122,Y=122)[n])

    def test_horse(self):
        for n,t in self.h.items():
            self.assertEqual(sum(v['post'] for v in t.values()),36)
            self.assertEqual(t['戊寅10夜']['pos'],'末')
            self.assertEqual(t['戊辰10夜']['pos'],'中')
            self.assertFalse(t['戊寅10夜']['post'])
            self.assertEqual(t['戊辰10夜']['empty'],'2')
            self.assertEqual(t['戊子6夜']['empty'],'2')
            self.assertEqual(t['甲寅11昼']['pos'],'无' if n=='K' else '末')
            marked={k[:-1] for k,v in t.items() if v['post'] and v['empty']!='1' and v['pos'] not in ('无','缺')}
            self.assertEqual(len(marked),10 if n in 'KSY' else 11)
            self.assertEqual(set(H['EX'])-marked,{'甲寅11'} if n=='K' else set())

    def test_profile_order(self):
        self.assertEqual(T['L']['PROFILES']['C'],'未丑 申子 酉亥 亥酉 丑未 子申 丑未 寅午 卯巳 巳卯')
        support=D['branch_feeding']()
        self.assertEqual(len(support),23)
        self.assertEqual({k for k,v in support.items() if k[1]=='辰' and v=='午'},
                         {g+'辰11昼' for g in '甲丙戊庚'})
        self.assertEqual({k for k,v in self.d['A'].items() if v['relation']=='生' and v['z']=='午'},
                         {'戊'+b+'12昼' for b in '子寅辰午申戌'})

    def test_dragon(self):
        for p,t in self.d.items():
            self.assertEqual(len(t),132)
            self.assertEqual(sum(v['match'] for v in t.values()),dict(A=24,B=12,C=18)[p])
            if p=='C':
                self.assertEqual({k[0] for k,v in t.items() if v['match']},set('丁戊己'))
            if p!='A':
                continue
            self.assertEqual({k for k,v in t.items() if v['match'] and v['empty']},
                             {'戊寅10昼','己亥3昼','丙午4夜','丁未6夜'})
            self.assertEqual(sum(v['relation']=='生' for v in t.values()),24)
            self.assertEqual(sum(v['stage']=='生' for v in t.values()),18)
            for v in t.values():
                self.assertEqual(v['match'],(v['relation']=='生' or v['stage']=='生') and v['z'] in '寅巳申亥')
