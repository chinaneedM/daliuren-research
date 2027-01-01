import json
import runpy
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
H=runpy.run_path(str(ROOT/'research/home-entry-3081-r1.py'))
V=runpy.run_path(str(ROOT/'research/middle-void-3083-r1.py'))
P=V['P']


class HomeDing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h=H['audit']()
        cls.p=P['audit']()
        cls.v=V['audit']()

    def test_replay(self):
        for obj,n in [(self.h,'home-entry-3081'),(self.p,'ding-horse-3082'),(self.v,'middle-void-3083')]:
            self.assertEqual(obj,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_directions(self):
        self.assertEqual(len(self.h),110)
        for tag in ['干加支','支加干']:
            rows={k:v for k,v in self.h.items() if tag in v['tags']}
            self.assertEqual(len(rows),60)
            self.assertEqual(sum(v['branch_to_stem']!=v['branch_to_home'] for v in rows.values()),30)
            good={k[:2]:v for k,v in rows.items() if v['branch_to_stem']=='生'}
            self.assertEqual(set(good)-set(H['S']['FREE']),{'庚戌','辛丑'})
            self.assertEqual({k for k,v in good.items() if v['tomb']},{'辛丑'})
            self.assertFalse(any(v['stem_tomb'] for v in good.values()))

    def test_ding(self):
        rows=self.p['rows']
        days=set(P['FIRST'])|{k for k in rows if k[0]=='丁'}
        self.assertEqual({k for k,v in rows.items() if v['ding_positions']},days)
        for t in self.v.values():
            self.assertEqual(set(t['ding']),days)
        self.assertEqual(set(self.p['doubles']),set(P['YEAR']))
        for k in P['YEAR']:
            self.assertFalse(rows[k]['ding_positions'] or rows[k]['post_positions'])
        self.assertEqual(sum(not (r['ding_positions'] or r['post_positions'] or m)
                             for r in rows.values() for m in r['month_positions']),212)
        self.assertEqual(self.p['extra']['甲子12']['earth'],P['horse'](11))
        self.assertEqual(self.p['pairs'],{str(i)+'/'+str(14-i):120 for i in range(2,13,2)})

    def test_middle(self):
        for n,r in self.v.items():
            self.assertEqual(set(r['middle']),set(V['NAMED']))
            self.assertEqual(r['masks']['010'],8)
            self.assertTrue(all(v['mask']=='010' for v in r['middle'].values()))
            self.assertEqual([d for d,v in r['middle'].items() if not v['edge']],['己未'] if n=='D' else [])
            self.assertEqual(set(r['middle'])&set(r['ding']),{'丁亥'})
