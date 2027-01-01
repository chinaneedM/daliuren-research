import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['support-chain-3148','support-reference-3149','decay-broken-3150']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Support(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_what_changes(self):
        a=self.x
        for k,r in a['contrast'].items():
            if k[1]=='寅':
                self.assertEqual(len(set(r['words'].values())),1)
                continue
            self.assertEqual(r['path']['depth_after_parity'],'寅')
            for n,w in r['words'].items():
                self.assertEqual(w[0],r['path']['rank_first'] if n in 'KTDF' else '寅')
                self.assertEqual(k in a['books'][n],n in 'KTDF')
        self.assertEqual(len(a['petition']),28)
        for n,t in a['books'].items():
            for v in t.values():
                self.assertFalse(v['through'])
                self.assertEqual(v['last'],dict(克='受克',生='克',受克='受生',同='生',受生='同')[v['kind']])
            self.assertEqual(len([k for k in a['petition'] if k in t and t[k]['kind']=='克']),
                             1 if n in 'SY' else 2)

    def test_reference(self):
        self.assertEqual(self.y['庚午3-寅']['pairs']['生克'],['亥酉'])
        self.assertEqual(self.y['甲辰9-辰']['pairs']['克生'],['寅午'])
        for r in self.y.values():
            self.assertEqual(sum(map(len,r['pairs'].values())),12)

    def test_seat(self):
        for e,a,b in zip('申寅亥',[13,15,9],[8,4,4]):
            t=self.z[e]
            self.assertEqual(sum(v['marks'][:2]=='11' for v in t.values()),a)
            self.assertEqual(sum(v['marks'][0]=='1' and v['xy'][0]==v['broken'] for v in t.values()),b)
        for k in ['己巳11','己亥11']:
            v=self.z['申'][k]
            self.assertEqual(v['gods'][0][0]+v['gods'][1][0],'六后')
