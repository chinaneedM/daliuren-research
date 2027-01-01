import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["dingzhang-hours-3327","duchuan-offset-3328","dingzhang-calendar-3329","lodge-joint-3330"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Dingzhang(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_omitted_day(self):
        v=self.x['rows']['申巳']['variants']
        self.assertEqual(self.x['april'],[])
        self.assertEqual(v['六']['initial']['S'],{'丁酉10':'子卯午'})
        self.assertIn('丁酉10',v['六']['unread']['K'])
        self.assertEqual(v['直']['initial'],self.x['rows']['酉午']['variants']['日']['initial'])
        self.assertEqual([v[t]['springSummer'] for t in '直五六'],[True,False,False])
        self.assertEqual(len(self.x['rows']['寅巳']['variants']['六']['initial']['S']),6)

    def test_offset(self):
        for name,count,req in [('己酉',4,'己酉10'),('庚戌',1,'庚戌6')]:
            r=self.y[name]
            self.assertEqual(r['required'],req)
            self.assertEqual(sum(x['initial']['S'] for x in r['rows']),count)
            row=next(x for x in r['rows'] if x['k']==req)
            self.assertTrue(all(v is not False for v in row['initial'].values()))
        self.assertEqual(self.y['己酉']['obs']['22']['listed'],['卯'])
        self.assertEqual(self.y['己酉']['obs']['21']['variants']['直']['star'],'心')

    def test_dates(self):
        self.assertEqual({k for k,x in self.z.items() if x['dateMatch']},
                         {'1944-02-15','1975-03-04','1988-06-11','1978-10-15'})
        self.assertFalse(self.z['1988-06-11']['variants']['节建合']['fitsPlate'])
        self.assertFalse(self.z['1944-02-15']['variants']['中气']['fitsPlate'])
        self.assertEqual(self.z['1978-10-15']['variants']['中气']['h'],'酉')
        for k in ['1957-05-25','2081-06-03']:
            self.assertTrue(self.z[k]['listed'] and self.z[k]['variants']['中气']['fitsPlate'])

    def test_joint_models(self):
        g=self.w['groups']['all']
        self.assertEqual([len(a) for a in g['core'].values()],[9,2,2,0])
        self.assertEqual(g['joint']['秋春元夏杜朔丙仲'],['春丙仲','杜丙仲'])
        self.assertEqual(g['conflicts']['氐春柳夏杜朔乙'],['氐','春柳'])
        for x in self.w['models']:
            if not x['skip']:
                q=X['P']['predict'](x['hold'])
                for a,(m,d,_) in self.w['tests'].items():
                    self.assertEqual(x['obs'][a],''.join(q[m,d]))
