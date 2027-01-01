import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
B=runpy.run_path(str(ROOT/'research/double-empty-3092-r1.py'))
A=B['A']
H=runpy.run_path(str(ROOT/'research/fourth-repeat-3090-r1.py'))


class Fourth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h=H['audit']()
        cls.a=A['audit']()
        cls.b=B['audit']()

    def test_replay(self):
        for obj,n in [(self.h,'fourth-repeat-3090'),(self.a,'source-receiver-3091'),(self.b,'double-empty-3092')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_four(self):
        self.assertEqual(len(self.h),60)
        changes={k for k,v in self.h.items() if set(v['pool'])!=set(v['remove_fourth']['pool'])}
        self.assertEqual(len(changes),8)
        self.assertEqual({k for k,v in self.h.items() if v['witness']},changes)
        self.assertEqual({k for k in changes if len(self.h[k]['pool'])==1},set(H['HEAD']))
        self.assertEqual({k for k,v in self.h.items() if v['forced']},set(H['HEAD']))
        for k in H['HEAD']:
            r=self.h[k]
            self.assertEqual({v[0] for v in r['books'].values()},{r['lessons'][0][0]})

    def test_source(self):
        self.assertEqual(len(self.a),38)
        group={k for k,v in self.a.items() if v['selected']}
        self.assertEqual(group,set(A['LIST']))
        for k,v in self.a.items():
            self.assertEqual('座克' in v['labels'],v['layer']=='贼')
            if k in group and v['layer']=='克':
                self.assertTrue(all(s[0]!=v['feed'] for s in v['readings'].values()))
        for n,total in zip('KTDFSY',[5,5,5,2,4,4]):
            self.assertEqual(sum(self.a[k]['readings'][n][0]==self.a[k]['feed'] for k in group),total)

    def test_double(self):
        for n,r in self.b.items():
            self.assertEqual(sum(r['counts'].values()),288)
            self.assertEqual(len(r['double']),8)
            self.assertTrue(all(v['read'] for v in r['double'].values()))
            self.assertEqual({k:v['positions'] for k,v in r['double'].items() if v['positions']},
                             {'甲戌1申':'末','乙亥2申':'末'})
            a=r['finance']
            self.assertEqual([a[k]['mask'] for k in B['FIN']],['000','000','132','001','000','000'])
            self.assertEqual({k for k in B['FIN'] if any(x==y=='1' for x,y in zip(a[k]['leaking'],a[k]['wealth']))},
                             {'壬午5','壬寅12'})
            self.assertEqual(a['乙酉9']['generals']['A'],['勾贵常','贵勾常'])
