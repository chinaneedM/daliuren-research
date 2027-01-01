import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['sun-house-3119','tiger-stem-3120','tiger-branch-3121']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SunTiger(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_month(self):
        c=self.x['count']
        self.assertEqual([c[k] for k in ('house','day','noble','feed','empty_feed')],[720,360,30,9,3])
        for v in self.x['seats'].values():
            self.assertEqual(v,dict.fromkeys('申酉戌亥子丑',120))
        self.assertEqual({k for k,r in self.x['houses'].items() if r['general']=='贵' and r['empty']
                          and r['relation']=='生' and r['period']=='昼'},{'乙卯4','丁卯5','庚申8'})
        self.assertEqual(self.x['controls']['辛亥12夜']['seat'],'戌')
        self.assertEqual(self.x['controls']['壬申7昼']['wu'],'寅')

    def test_tiger(self):
        t=self.y['tomb']
        self.assertEqual(len(t),6)
        self.assertTrue(all(k[0]=='辛' and k[2:]=='10昼' and r['x']=='丑' for k,r in t.items()))
        self.assertEqual([k for k,r in t.items() if r['empty']],['辛酉10昼'])
        self.assertEqual([k for k,r in t.items() if r['ding']=='丑'],['辛巳10昼'])
        self.assertEqual({r['seat'] for r in self.y['yi'].values()},set('午未申酉戌亥'))
        self.assertEqual(len(self.y['yi']),36)
        self.assertEqual(len(self.y['ghost']),24)
        self.assertEqual({k[0]+k[-1]+r['x'] for k,r in self.y['ghost'].items()},
                         {'己夜卯','壬昼戌','壬夜戌','癸昼戌'})

    def test_seats(self):
        r=self.z['申']['rows']
        for k in '壬子3昼 丁丑12夜 壬寅7夜 癸卯8夜 壬午7昼 乙未5夜 己未5夜 丙申3昼 癸亥2昼 癸亥2夜'.split():
            self.assertTrue(r[k]['attack'] and r[k]['general']=='白')
        self.assertEqual({k for k,v in r.items() if v['stem'] and v['attack'] and v['general']=='白'},
                         {'乙亥5昼','辛亥11昼'})
        self.assertEqual({k for k,v in r.items() if v['branch'] and v['attack'] and v['general']=='白'},
                         {'丙子9昼','丁亥8昼','丁亥8夜'})
        self.assertEqual({k for k,v in r.items() if v['stem'] and v['attack'] and v['general']=='蛇'},
                         {'壬子9夜','丙子3夜'})

    def test_inverse(self):
        js=json.loads((ROOT/'data/thirty-three-3122-r1.json').read_text(encoding='utf-8'))
        for t,u in zip('辰戌','申寅'):
            v=js[t]
            expected={k:{a:r[a] for a in ('general','top','stem','branch')}
                      for k,r in self.z[u]['rows'].items() if r['stem'] or r['branch']}
            self.assertEqual({k+h:q for k,r in v['byChart'].items() for h,q in r.items()},expected)
            self.assertEqual([v['days'],v['charts'],v['slots'],len(v['lessTwo']),len(v['lessNamedTombs'])],
                             [31,35,46,33,26])
        self.assertNotEqual(set(js['辰']['lessTwo']),set(js['戌']['lessTwo']))
        a,b=(set(js[u]['byChart']) for u in '辰戌')
        self.assertEqual(a-b,{'丁丑10','丙戌7','丁未4'})
        self.assertEqual(b-a,{'癸未10','癸丑4','壬戌1'})
