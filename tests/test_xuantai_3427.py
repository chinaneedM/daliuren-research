import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["jiase-chen-3427","xuantai-two-figures-3428","received-qi-3429","xuantai-wealth-3430"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Xuantai(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_chen(self):
        self.assertEqual(self.x['all_chen']['常'],144)
        for k,v in self.x['rows'].items():
            for gs in v['g'].values():
                for s in gs:
                    if v['earth']:
                        self.assertFalse(set(s)&set('空贵'))
                    if v['first'] and v['earth'] and k[-3]=='辰':
                        self.assertEqual(s[0],'勾')
                    if k[-3]=='辰':
                        self.assertNotEqual(s[0],'常')

    def test_figures(self):
        a=self.y['rows']
        self.assertEqual([k for k,v in a.items() if v['match']],['丙申10','甲寅10'])
        self.assertEqual([a[k]['thief'] for k in ['甲寅10','丙申10']],['申申','申'])
        for k in ['甲寅10','丙申10']:
            self.assertEqual(set(a[k]['t'].values()),{'申亥寅'})
            self.assertEqual(a[k]['ring'][5:9],'申酉戌亥')
        self.assertEqual([sum(n in v for v in self.y['other_keys'].values()) for n in 'KTDFSY'],
                         [19,19,20,19,19,18])

    def test_qi(self):
        for z,v in self.z['申'].items():
            self.assertTrue(v['match'])
            self.assertFalse(v['fetal'])
            self.assertEqual(v['received'],v['next_fetal'])
        self.assertEqual([z for z,v in self.z['寅'].items() if not v['match']],['巳','亥'])
        self.assertFalse(self.z['申']['寅']['child_match'])

    def test_wealth(self):
        for n,total in zip('KTDFSY',[43,37,44,43,47,47]):
            g=[(k,v) for k,v in self.w.items() if n in v['tables']]
            self.assertEqual(sum(v['initial'] for k,v in g),total)
            self.assertFalse(any(v['mother'] and v['initial'] for k,v in g))
            self.assertEqual({k for k,v in g if v['mother'] and v['wealth'] and v['after']},
                             {'庚'+b+'7寅申寅' for b in '子寅辰午申戌'}|{'庚辰10寅巳申','庚戌10寅巳申'})
            rows=[(k,v) for k,v in g if v['mother'] and v['wealth'] and v['after']]
            self.assertTrue(all([v['general'][p].index('后') for p in 'ABC']==[0,1,0] for k,v in rows))
            self.assertEqual([k for k,v in rows if len(set(k[-3:]))==3 and v['void']['mask'][0]=='0'],
                             ['庚辰10寅巳申'])
            self.assertEqual(sum(v['void']['mask']=='000' for k,v in rows),4)
