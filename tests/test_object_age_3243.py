import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["winter-mother-3243","virtue-stages-3244","direction-time-3245","fire-order-3246"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class ObjectAge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_winter(self):
        self.assertEqual({k for k,v in self.x.items() if v['first']},{'甲寅2','甲寅8'})
        self.assertEqual([k for k,v in self.x.items() if v['stem']],['甲寅3'])
        self.assertEqual(self.x['甲寅2']['void'],'3')
        self.assertEqual(self.x['甲寅8']['void'],'1')
        self.assertEqual(set(self.x['甲寅2']['words'].values()),{'子亥戌'})

    def test_partner(self):
        a=self.y['stages']
        self.assertEqual(a['乙']['positions']['未']['de'],'带')
        self.assertEqual(a['乙']['positions']['辰']['de'],'养')
        self.assertEqual(sum(v['ownRead']!=v['deRead'] for b in a.values()
                             for v in b['positions'].values()),16)
        self.assertEqual([k for k,v in self.y['examples'].items() if v['above']=='未' and not v['agrees']],['乙卯10'])

    def test_jia_scope(self):
        a=self.z['jia']
        self.assertEqual(len(a),72)
        self.assertEqual(sum(bool(set(v['up'])&set('亥卯未')) for v in a.values()),27)
        for x in '亥卯未':
            self.assertEqual(sum(x in v['top'] for v in a.values()),11)
            self.assertFalse(any(x in v['possible'] for v in a.values()))
        self.assertEqual({k:v['exceptions'] for k,v in a.items() if v['exceptions']},{'甲寅4':{'F':'亥丑丑'}})
        self.assertEqual(len(self.z['books']['S']['different']),218)

    def test_bingwu(self):
        for n,t in self.w['books'].items():
            self.assertEqual([(w,k) for w,a in t.items() for k in a if k.startswith('丙午')],[('戌午寅','丙午5')])
        self.assertEqual(set(self.w['bingwu']['丙午9']['tables'].values()),{'酉丑巳'})
        self.assertEqual(self.w['readings']['戌午寅']['mask'],'201')
        self.assertEqual(sum(map(len,self.w['books']['S'].values())),18)
