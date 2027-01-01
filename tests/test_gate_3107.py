import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['gate-first-3107','gate-spirit-3108','gate-six-3109']
P,Q,R=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Gates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p,cls.q,cls.r=[x['audit']() for x in (P,Q,R)]

    def test_data(self):
        for obj,name in zip([self.p,self.q,self.r],FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_xu(self):
        for n in 'KDFSY':
            hits={k for k,v in self.p.items() if v['first'][n].startswith('戌')}
            self.assertEqual(hits,set(P['LIST'])|{'壬申'})
            self.assertEqual({k for k in hits if self.p[k]['xu_empty']},{'壬申'})
            self.assertEqual({k for k in hits if not self.p[k]['pool']},{'乙未','己酉'})
        self.assertEqual(self.p['壬申']['generals'],['白','白'])
        self.assertEqual(self.p['壬寅']['pool'],'子')

    def test_yin(self):
        self.assertEqual(len(self.q['gate']),60)
        self.assertEqual(sum(bool(v['heaven']) for v in self.q['gate'].values()),18)
        self.assertEqual(set(self.q['gate']['己丑11']['read'].values()),{'卯巳未'})
        for n,t in self.q['triples'].items():
            self.assertEqual(len(t),2 if n=='T' else 6)
            self.assertEqual([k for k,v in t.items() if v['word']!='辰未戌'],['壬辰10昼'])
            self.assertEqual(t['壬辰10昼']['word'],'戌丑辰')

    def test_hidden(self):
        self.assertEqual(self.r['counts'],{'兼':6,'藏':14,'没':74,'无':146})
        r=self.r['cases']['甲5夜']
        self.assertEqual(r['calendar'],['巳酉','申子'])
        self.assertEqual(r['laid'],'子丑卯巳午申')
        self.assertTrue(r['sunk'])
        for n,t in P['L']['X']['tables']().items():
            self.assertEqual(t['甲寅5'],'□□□' if n in 'KTD' else '戌午寅')
        self.assertEqual(P['T']['D']['A']['gods']('甲寅5','戌午寅')[1],'六后白')
