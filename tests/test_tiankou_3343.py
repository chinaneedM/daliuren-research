import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["tiankou-plates-3343","tiankou-march-3344","tiankou-lodges-3345","tiankou-calendar-3346"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tiankou(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_not_initial(self):
        for d,k in [('癸卯','癸卯11'),('丁酉','丁酉6')]:
            self.assertEqual([n for n,v in self.x.items() if n.startswith(d) and v['hit']['moonOverPrior']],[k])
            self.assertEqual([a for a,v in self.x[k]['hit'].items() if v],['moonOverPrior'])
            self.assertEqual(len(set(self.x[k]['tables'].values())),1)
        self.assertTrue(self.x['癸卯12']['hit']['initial'])

    def test_offset_day(self):
        s={x['k']:x for x in self.y}
        self.assertTrue(s['丁卯6']['moon']['六']['initial'])
        self.assertEqual(s['丁卯6']['tables']['S'],s['庚午6']['tables']['S'])
        self.assertNotEqual(s['丁卯6']['up'],s['庚午6']['up'])
        self.assertEqual([x['k'] for x in self.y if x['moon']['六']['overLi']],['己巳6','庚午6'])
        self.assertEqual([x['k'] for x in self.y if x['moon']['六']['overLi']
                          and x['moon']['六']['star']=='昴'],['庚午6'])
        self.assertTrue(s['己巳6']['moon']['六']['initial'])

    def test_new_constraints(self):
        models=self.z['models']
        self.assertEqual([sum(v[tag] for v in models) for tag in ['exact','palace']],[16,96])
        self.assertEqual(self.z['tests']['exact'],['28/奎氐'])
        self.assertEqual(self.z['dates']['奎氐'],[94,47,62])
        for x in models:
            n,mask=x['id'].split('/')
            order=Z['P']['LODGES'].replace('娄','') if n=='27' else Z['P']['LODGES']
            seq=''.join(z*(1+(z in mask)) for z in order)
            for star,label in [('角','eighth'),('奎','second')]:
                i=seq.index(star)
                self.assertEqual(seq[i:i+5],x[label])

    def test_hko(self):
        self.assertEqual(len(self.w),39)
        self.assertEqual(sum(x['onTerm'] for x in self.w.values()),9)
        self.assertFalse(any(x['byDate'] for x in self.w.values()))
        self.assertTrue(self.w['2071-09-24']['leap'])
        for x in self.w.values():
            if x['onTerm'] and x['name']=='癸卯':
                self.assertFalse(any('辰' in z for z in x['readings'].values()))
