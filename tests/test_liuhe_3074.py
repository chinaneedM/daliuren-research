from pathlib import Path
from collections import Counter
import json
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
P=runpy.run_path(str(ROOT/'research/fire-reading-3075-r1.py'))
L=P['L']


class Liuhe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a=L['audit']()
        cls.b=P['audit']()
        cls.c=json.loads((ROOT/'data/water-mao-3076-r1.json').read_text(encoding='utf-8'))

    def test_replay(self):
        for r,n in [(self.a,'harmony-general-3074'),(self.b,'fire-reading-3075')]:
            self.assertEqual(r,json.loads((ROOT/'data'/(n+'-r1.json')).read_text(encoding='utf-8')))

    def test_positions(self):
        landed=self.c['positions']
        self.assertEqual(Counter(landed.values()),Counter({z:2 for z in '寅卯辰巳午未'}))
        for g in L['Z']:
            for d in range(12):
                seat,tab=L['F']['generals'](d,g)
                self.assertEqual(tab[L['MOVE'](landed[seat],d)],'六')
        r=self.a['rows']
        for p in 'ABC':
            self.assertEqual([(k,i) for k in L['KEYS'][4:] for i,v in enumerate(r[k]['profiles'][p])
                              if '六' in v['tops']],[('辛未9',0 if p=='C' else 1)])
        self.assertEqual([r[k]['any_noble'] for k in L['KEYS'][4:]],['寅申','丑未','','丑未','辰戌'])
        for v in r.values():
            self.assertEqual(len(set(v['readings'].values())),1)
            self.assertTrue(v['pairs'])
        self.assertEqual(sum(v['center_pair'] for v in r.values()),7)
        self.assertEqual(sum(v['middle_pair'] for v in r.values()),2)
        for v in self.a['totals'].values():
            self.assertEqual(v['center_keys'],self.a['totals']['S']['center_keys'])
            self.assertEqual((v['center'],v['both'],v['broad']),(10,3,29))

    def test_variants(self):
        self.assertEqual(self.b['F']['changed']['甲辰5'],dict(tops='戌子',word='戌午寅',午='冲',子='刑冲'))
        for t in self.b.values():
            for r in t['summary'].values():
                self.assertEqual(r['paired'],['丙子9'])
            for g in ('寅午戌','巳酉丑'):
                self.assertEqual(t['compare'][g]['rule75'],t['compare'][g]['rule84'])
            self.assertEqual(t['compare']['申子辰']['rule84'],[])
            self.assertEqual(t['compare']['亥卯未']['both'],['乙卯5'])

    def test_water(self):
        self.assertEqual(self.c['scope'],{'贼':11,'克':14,'遥克日':1})
        for k,v in self.c['candidates'].items():
            q=L['Q']['analyze'](k)
            self.assertEqual(q['lessons'],v['lessons'])
            self.assertEqual(v['water'],'')
            if k=='丁巳5':
                self.assertEqual((q['layer'],v['pool']),('无','亥'))
            else:
                self.assertEqual((q['layer'],set(q['raw'])),(v['origin'],set(v['pool'])))
        for t in L['X']['tables']().values():
            self.assertEqual({k for k in t if k[2:] in ('5','9') and '卯' in L['tops'](k)},
                             set(self.c['candidates']))
            self.assertEqual({k for k,s in t.items() if L['group'](s) and k[2:] not in ('5','9')},{'丁亥10'})
            self.assertEqual(t['丁亥10'],'午戌寅')
            self.assertFalse(any(L['group'](s)=='申子辰' and '卯' in L['tops'](k) for k,s in t.items()))
