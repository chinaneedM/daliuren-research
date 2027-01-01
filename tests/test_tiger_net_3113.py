import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['tiger-roles-3113','cross-net-3114','ding-net-3115']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Layers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_tigers(self):
        self.assertEqual(len(self.x['rows']),16)
        for v in self.x['models'].values():
            self.assertEqual(v['cases']['辛未12'],v['cases']['癸未12'])
            self.assertFalse(v['all_four'])
        self.assertEqual(self.x['rows']['辛卯4']['hours']['夜']['tiger'],'未')
        self.assertEqual(self.x['rows']['戊寅9']['hours']['昼']['tiger'],'午')

    def test_nets(self):
        a=self.y['rows']
        self.assertEqual(len(a),65)
        self.assertEqual({k for k,r in a.items() if r['swap'] and not r['direct']},
                         {'庚寅6','甲申6','丁丑6','己丑6','癸未6'})
        self.assertEqual(a['甲申12']['xy'],a['庚寅6']['xy'])
        self.assertEqual([k for k,r in a.items() if r['mask']=='11'],['癸丑12'])
        for t in self.y['rates'].values():
            self.assertEqual(t['readable']-t['advance'],10)

    def test_wei(self):
        x=self.z
        self.assertEqual({k for k,r in x['month'].items() if r['same']},{'4','10'})
        self.assertEqual({k for k,r in x['stem'].items() if r['ding']==r['natal'] and r['generals'][1]=='蛇'},
                         {'乙巳10'})
        self.assertEqual(len(x['branch']),10)
        self.assertFalse(any(r['on_stem'] and r['tomb'] for r in x['branch'].values()))
        self.assertEqual({k for k,r in x['branch'].items() if r['generals'][1]=='蛇'},{'乙巳11','己酉3'})
