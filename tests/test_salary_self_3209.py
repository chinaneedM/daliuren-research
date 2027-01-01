import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["salary-self-3209","six-positions-3210","source-drains-3211","appointment-3212"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SalarySelf(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_closed(self):
        t=self.x['plates']
        self.assertEqual(len(t),60)
        a={k:v for k,v in t.items() if k.endswith('2')}
        self.assertEqual([sum(v['mask']==m for v in a.values()) for m in '0123'],[23,2,2,3])
        self.assertTrue(all((v['mask']=='2')==(v['stem']=='癸') for v in a.values()))
        self.assertEqual({tuple(v['generals']) for k,v in a.items() if k.startswith('辛')},{('玄','白')})
        self.assertEqual(self.x['cases']['辛未2']['words']['S']['seats'],'午巳辰')

    def test_parity(self):
        self.assertEqual([sum(v[i] for v in self.y['abstract'].values()) for i in range(3)],[240,0,24])
        self.assertEqual([(n,k) for n,t in self.y['books'].items() for k,v in t.items()
                          if len(v['missing'])==1 and v['add']],[('K','甲戌11')])
        for n,t in self.y['books'].items():
            self.assertEqual(bool(t['甲午3']['missing']),n in 'SY')
            self.assertEqual(t['己卯11']['missing'],'')

    def test_source(self):
        for n,t in self.z.items():
            a={k for k,v in t.items() if v['a']+v['b']+v['order']=='1'*9}
            extra={'F':{'辛巳11'},'T':set()}.get(n,{'辛卯11'})
            self.assertEqual(a-extra,{'癸卯11','癸巳11','癸未11'})
            self.assertTrue(extra<=a)
            self.assertEqual({t[k]['missing'] for k in a-extra},{'丑'})
        self.assertEqual(self.z['F']['辛卯11']['b'],'011')

    def test_appointment(self):
        self.assertEqual([len(self.w[k]) for k in ('stems','other')],[24,288])
        self.assertEqual(sum(v['mask']=='0' for v in self.w['stems'].values()),18)
        for n,t in self.w['seals'].items():
            self.assertEqual(set(t),set('辛未5 辛卯5 辛亥5 丁丑9 丁巳9 壬午5 壬寅5'.split()))
            self.assertFalse(any(v['direct'] or any(v['tiger']) for v in t.values()))
            self.assertEqual(len(self.w['assigned'][n]),9)
            self.assertEqual(self.w['assigned'][n]['壬午5昼']['required'],'寅')
