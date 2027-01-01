import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
M,N,P=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py')))
       for f in ('mediator-five-3093','noon-chain-3094','noble-hour-3095')]


class Mediator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=M['audit']()
        cls.n=N['audit']()
        cls.p=P['audit']()

    def test_replay(self):
        for obj,n in [(self.m,'mediator-five-3093'),(self.n,'noon-chain-3094'),(self.p,'noble-hour-3095')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_aggregate(self):
        common=set.intersection(*(set(t['hit']) for t in self.m.values()))
        self.assertEqual(len(common),18)
        self.assertEqual(set(M['KEYS'][:9])-common,{'甲寅5'})
        for n,t in self.m.items():
            self.assertEqual(set(t['objects']),{'辛亥5'} if n in 'KTD' else {'甲子5','辛亥5'})
            self.assertEqual(t['examples']['丁亥10']['mid'],'干中')
            self.assertEqual(t['examples']['乙亥4']['mask'][:2],'01')

    def test_noon(self):
        noon=self.n['candidates']
        self.assertEqual(len(noon),20)
        self.assertEqual({k for k,v in noon.items() if '午' not in v['eligible']},{'乙酉6','乙丑6','癸亥6'})
        for t in self.n['actual'].values():
            self.assertEqual(set(t)^{day+'6' for day in N['TEXT']},{'甲辰6','乙酉6'})
        p=self.n['parents']
        self.assertEqual(len(p),24)
        self.assertEqual({k[0]+k[2:] for k in p},{'壬6夜','癸6夜','戊5昼','己6昼'})

    def test_constraints(self):
        self.assertEqual(len(self.p['survivors']),4)
        self.assertEqual(self.p['both'],[P['L']['PROFILES']['A']])
        self.assertEqual(self.p['sensitivity'],{'()':1,'(0, 1)':1,'(0, 1, 2)':4,'(4,)':4})
        self.assertEqual({k for k,r in self.p['rows'].items() if r['lu']},
                         set('甲辰 乙巳 壬申 丙申 丁亥 庚辰 戊戌 癸亥 辛巳 己丑'.split()))
