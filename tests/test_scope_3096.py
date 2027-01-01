import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
X,Y=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py')))
     for f in ('scope-question-3096','gui-reversal-3097')]


class Scope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x=X['audit']()
        cls.y=Y['audit']()

    def test_replay(self):
        for obj,n in [(self.x,'scope-question-3096'),(self.y,'gui-reversal-3097')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_positions(self):
        for n,base,count in zip('KTDFSY',[700,632,710,711,720,720],[100,90,102,100,103,103]):
            t=self.x[n]
            self.assertEqual(sum(t['absence'].values()),2*base)
            self.assertEqual(t['absence']['玄泄鬼'],count)
            self.assertEqual(t['example'],dict(key='乙丑1昼',black='酉',word='辰丑辰丑戌',
                                              possible_extra_tops='子丑寅卯辰未戌亥'))
            self.assertEqual(len(t['branch']),15)
            self.assertEqual(len(t['triples']),4 if n=='K' else 5)
            self.assertEqual(t['readings']['戊戌9夜'],'辰午戌' if n=='K' else '寅午戌')
            self.assertNotIn('丙寅1夜',t['triples'])

    def test_generals(self):
        for t in self.y.values():
            b=[r['at_stem'] for k,r in t['cases'].items() if k[0]=='丙']
            self.assertEqual(b,[dict(A=['贵','朱'],B=['贵','朱'],C=['朱','贵'])]*6)
            for z in '酉未巳卯丑亥':
                for j,a,b in [('10','蛇','后'),('4','白','青')]:
                    self.assertEqual(t['cases']['癸'+z+j]['at_stem'],dict(A=a,B=b,C=a))
            self.assertEqual(t['cases']['癸巳10']['s'],'申亥寅')
            self.assertEqual(t['cases']['癸巳10']['generals']['A'],'青常后')
            self.assertEqual(t['cases']['癸卯10']['layer'],'酉')

    def test_endpoints(self):
        left={'癸'+z+'10' for z in '酉未丑亥'}
        right={'癸'+z+'4' for z in '未巳卯丑'}
        for n,t in self.y.items():
            self.assertEqual(set(t['pairs']),right if n=='T' else left|right)
            self.assertTrue(all(v['at_start'] for v in t['pairs'].values()))
            if n!='T':
                self.assertEqual({k for k in t['pairs'] if t['cases'][k]['mask']=='000'},
                                 {'癸未4','癸丑4','癸未10','癸丑10'})
                self.assertEqual(t['cases']['癸卯10']['s'],'酉子卯')
