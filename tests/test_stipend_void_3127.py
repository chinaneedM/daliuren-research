import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['stipend-void-3127','tiger-ding-3128','season-seats-3129','rescue-phase-3130']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Stipend(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_tail(self):
        end=[k for k,v in self.x.items() if v['end']]
        self.assertEqual(len(end),60)
        for k in end:
            self.assertEqual(k[2:], '7' if k[0] in '甲丙戊庚壬' else '6')
        self.assertEqual({k[:2] for k,v in self.x.items() if v['tail'] and '白' in v['gods']},{'乙未','辛未'})
        self.assertEqual(sum(v['attack'] and v['empty'] for v in self.x.values()),24)
        self.assertEqual({k for k,r in self.x.items() if r['empty'] and r['attack'] and r['gods'][1]=='白'},
                         {'甲辰7','甲辰8','乙巳6','乙巳7','辛巳10'})
        self.assertEqual(self.x['丁亥6']['gods'],['白','玄'])

    def test_xin(self):
        r=self.y['rows']
        self.assertEqual(sum(v['ding'] for v in r.values()),72)
        self.assertEqual({k[:2] for k,v in r.items() if v['ding'] and v['ghost']},{'己巳'})
        self.assertEqual({k[:2] for k,v in r.items() if v['tomb'] and v['void']},{'辛酉','乙酉'})
        self.assertEqual(self.y['xin']['depths'],{'丑':2,'亥':6})
        self.assertEqual({n for n,w in r['辛卯3昼']['words'].items() if w[1]=='亥'},{'F'})
        self.assertEqual(self.y['gods'],['白玄后青','玄白青后'])

    def test_months(self):
        a={k:v for k,v in self.z['feast'].items() if v['gods'][1]=='常'}
        self.assertEqual(set(a),{'壬戌4','壬子6','壬寅8','癸酉3','癸亥5','癸丑7'})
        self.assertEqual({k for k,v in a.items() if v['ding']=='未'},{'壬子6','癸丑7'})
        self.assertEqual({k for k,v in a.items() if any(w.startswith('未') for w in v['words'].values())},
                         {'癸酉3','癸亥5','癸丑7'})
        self.assertEqual({k[0] for k,r in self.z['shen'].items() if r['gods'][0]=='六'},set('丙丁壬癸'))
        self.assertEqual([int(k[2:]) for k,v in self.z['wu'].items() if v==[['辰','逆'],['辰','顺']]],
                         list(range(5,11)))
        self.assertFalse(any('白' in v['gods'] for v in self.z['other'].values() if v['shen_seat']=='巳'))
        self.assertEqual(self.z['months']['11']['dead'],'辰')

    def test_ghost(self):
        r=self.w['cases']
        self.assertEqual(len(r),28)
        self.assertTrue(all(v['output'] for v in r.values()))
        self.assertEqual(sum(v['same'] for v in r.values()),14)
        self.assertEqual({k for k,v in r.items() if v['seat_stage']=='墓'},{'甲戌6','己丑5','己丑6','丙辰7'})
        self.assertEqual({k for k,v in self.w['ding'].items() if v['words']['S']['word']=='申酉戌'},
                         {'丁巳12','丁丑12','丁未12','丁亥12'})
        self.assertEqual(self.w['ding']['丁丑12']['words']['S']['mask'],'132')
