import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["earth-orders-3293","earth-titles-3294","earth-ding-3295","earth-thunder-3296"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class EarthOrders(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_seats(self):
        s=self.x['S']
        self.assertEqual(len(s['rows']),39)
        self.assertEqual([s['hist'][k] for k in ['3','-3','0','aligned']], [11,20,8,21])
        for key in ['乙巳4','丁丑1']:
            self.assertEqual(s['rows'][key]['w'],'丑戌未')
        self.assertEqual(s['rows']['乙巳4']['po'],[1])
        self.assertEqual(s['rows']['丁丑1']['po'],[])
        self.assertEqual(s['rows']['乙巳10']['shuai'],[2])
        for k,r in s['rows'].items():
            self.assertEqual(r['seats'],''.join(X['Z'][(X['Z'].index(z)+int(k[2:])-1)%12] for z in r['w']))

    def test_names(self):
        self.assertEqual(self.x['S']['rows'].keys(),self.y['rows'].keys())
        self.assertEqual([self.y['counts'][k] for k in ['稼游','稼','未列']],[14,23,2])
        self.assertEqual(sum(v['dingIn'] for v in self.y['rows'].values()),12)
        self.assertEqual([k for k,v in self.y['rows'].items() if v['explicitTravelInBody']],['乙亥4','癸未10'])
        self.assertEqual(self.y['rows']['辛未1']['months'],[3,9])
        self.assertFalse(self.y['rows']['辛未1']['dingIn'])

    def test_ding(self):
        z=self.z['rows']
        self.assertEqual(z['丁丑1']['both'],z['癸未1']['both'])
        self.assertEqual(z['丁丑7']['word'][-3:],'亥未丑')
        self.assertEqual(z['癸丑7']['decan'],'一三初末')
        for v in z.values():
            self.assertLessEqual(set(v['cited']),set(v['both']))
        self.assertEqual([v['max'] for v in self.z['uniform'].values()],[4,4,3])

    def test_generals(self):
        self.assertEqual({v['stem'] for v in self.w['earth'].values()},set('乙丁己辛壬癸'))
        for n,d in self.w['tally'].items():
            for p,t in d.items():
                self.assertFalse(set('贵六空玄')&set(t))
                self.assertEqual(sum(t.values()),6*len(self.x[n]['rows']))
        a=self.w['traces']['A']
        self.assertEqual(a['四上']['same'],['乙酉4昼'])
        self.assertEqual(a['四上地座']['same'],['癸卯4夜'])
        self.assertEqual(len(a['四上']['either']),12)
        self.assertEqual(self.w['traces']['C']['四上']['same'],['乙酉4夜'])
