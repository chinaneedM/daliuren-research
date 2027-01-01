import json
import runpy
import unittest
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
G=runpy.run_path(str(ROOT/'research/slash-gate-3085-r1.py'))
R=G['R']
D=runpy.run_path(str(ROOT/'research/de-lu-3086-r1.py'))


class Fan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g=G['audit']()
        cls.r=R['audit']()
        cls.d=D['audit']()

    def test_replay(self):
        for obj,n in [(self.r,'fan-void-3084'),(self.g,'slash-gate-3085'),(self.d,'de-lu-3086')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_pairs(self):
        for name,t in self.r.items():
            self.assertEqual(set(R['NAMED'])-set(t['full']),{'乙丑'} if name=='D' else set())
            self.assertEqual(len(t['full']),{'K':17,'D':15}.get(name,16))
            self.assertEqual(len(t['other']),6)
            self.assertFalse(set(t['full'])&set(t['other']))
            self.assertEqual(set(v['mask'] for v in t['full'].values()),{'121','212'})
            self.assertEqual(t['full']['戊辰']['mask'],'121' if name in 'SY' else '212')

    def test_like_and_gate(self):
        for n,t in self.g.items():
            self.assertEqual(t['linked'],['癸未12'])
            self.assertEqual(t['linked'],t['shape'])
            self.assertEqual(set(t['strict']),{'甲'+b+'11'+p for b in '子寅辰午申戌' for p in '昼夜'})
            c=t['cards']
            self.assertEqual(c['庚寅5']['mask'],'000' if n in 'SY' else '012')
            self.assertEqual(c['庚寅11']['mask'],'012')
            self.assertEqual(c['癸未12']['mask'],'101')
            for pr,group in c['癸未12']['g'].items():
                self.assertEqual(group[int(pr=='B')][2:],'六玄六')
                self.assertTrue(all(w[2]==w[-1] for w in group))

    def test_stages(self):
        self.assertEqual(Counter(r['stages'] for r in self.d.values()),dict(墓墓墓=30,墓绝墓=30,绝绝绝=30,绝胎绝=30))
        found={k for k,r in self.d.items() if r['stages'][1]=='绝'}
        self.assertEqual(found,{day+('7' if i%2==0 else '6') for i,day in enumerate(R['F']['DAYS'])})
        self.assertEqual(len([k for k in found if self.d[k]['empty']]),10)
        self.assertEqual(self.d['丁亥6']['seats'],'辰亥戌')
        self.assertEqual(self.d['戊辰7']['stem_stage'],'官')
