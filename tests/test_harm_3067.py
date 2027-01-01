from collections import Counter
from pathlib import Path
import json
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'
D=runpy.run_path(str(ROOT/'research/harm-four-3067-r1.py'))


class Harm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=D['audit']()
        cls.j=json.loads((ROOT/'data/harm-axes-3068-r1.json').read_text(encoding='utf-8'))
        cls.books=D['X']['tables']()

    def test_snapshot(self):
        self.assertEqual(self.p,json.loads((ROOT/'data/harm-four-3067-r1.json').read_text(encoding='utf-8')))
        self.assertEqual(len(self.p['mao']),16)
        self.assertEqual(self.p['mao'],self.j['mao'])
        self.assertEqual(self.p['summary']['K']['mao_diff'],{'乙未3':'亥酉巳'})
        self.assertFalse(D['geometry']('辛未7')['mao'])

    def test_chain(self):
        for t in self.books.values():
            hits={k:s for k,s in t.items() if D['X']['D']['kind'](s)=='三支'
                  and D['flags'](D['geometry'](k)['tops'],s)['chain']}
            self.assertEqual(hits,{'辛未12':'申亥申','辛卯4':'子未子'})
        self.assertEqual(set(self.j['four']),{'辛卯4','辛未12'})
        self.assertEqual(self.j['double'],[])
        self.assertEqual(self.j['twice']['辛卯4'],'卯未子')
        self.assertEqual(self.j['twice']['辛未12'],'未亥申')
        self.assertFalse(D['flags']('寅巳','亥寅巳')['chain'])
        self.assertTrue(D['flags']('巳亥','申亥寅')['covered'])
        self.assertEqual(D['geometry']('辛未4')['tops'],'未辰')
        self.assertEqual(D['geometry']('辛未12')['tops'],'亥申')

    def test_roles(self):
        sets=Counter()
        for k in self.books['K']:
            row=D['geometry'](k)
            a,b=row['bases']
            x,y=row['tops']
            z=D['Z']
            def join(l,r):
                return (z.index(l)+z.index(r))%12==1
            self.assertEqual(k in self.j['other'],D['harm'](a,x) and join(b,y))
            self.assertEqual(k in self.j['reverse'],join(a,x) and D['harm'](b,y))
            labels=[c for c in ('one','two','three','four','five')
                    if (k in ('辛卯4','辛未12') if c=='four' else row[c])]
            for c in ('one','two','three','four','five'):
                self.assertEqual(c in labels,k in self.j[c])
            if labels:
                sets['+'.join(labels)]+=1
        self.assertEqual(sets,self.j['names'])
        self.assertEqual(sum(sets.values()),120)
        self.assertEqual(self.j['zigzag'],['乙未5'])
        self.assertEqual(len(self.j['other']),10)
        self.assertEqual({k[:2] for k in self.j['other'] if k.endswith('2')},{'乙未','乙丑','辛未','辛丑'})
