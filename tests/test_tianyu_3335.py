import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["tianhuo-elements-3335","tianyu-lessons-3336","tianyu-jiashen-3337","tianyu-seasons-3338"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Tianyu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_wuxing(self):
        self.assertEqual([len(self.x['昨丙丁水stem']['stats']['S'][q]) for q in ['first','any']],[0,12])
        a,b=[set(self.x['昨戊己'+z+'reverseStem']['stats']['S']['first']) for z in '木水']
        self.assertEqual((len(a),len(b),len(a&b)),(3,3,0))

    def test_twin_charts(self):
        for d in ['乙酉','乙丑']:
            for k,v in self.y.items():
                if k.startswith(d):
                    self.assertEqual(set(v['checks'].values()),{k==d+'8'})
            row=self.y[d+'8']
            self.assertEqual(len(set(row['tables'].values())),1)
            self.assertTrue(row['lowerOvercomes'])
            self.assertEqual(row['wei'],'寅')
            self.assertEqual(row['tomb'],d=='乙酉')

    def test_miji(self):
        a=self.z['rows']['甲申8']
        self.assertEqual((a['raw'],a['eligible'],a['firstIfLessonOne']),('未子','子','未子巳'))
        for v in self.z['by'].values():
            self.assertEqual(v['withTie'],['乙酉8'])
        self.assertEqual(len(self.z['by']['S']['triple']),5)

    def test_season_and_seat(self):
        self.assertEqual(len(self.w['rows']),60)
        for key,v in self.w['stats'].items():
            for s,r in v.items():
                self.assertEqual(sum(r[a] for a in ['unknown','neither','dayOnly','seasonOnly','both']),60)
                self.assertEqual(r['strict'],3 if s in '春冬' else 0)
            keys=set()
            for k,x in self.w['rows'].items():
                birth=W['BIRTH'][W['PH'][k[0]]]
                self.assertEqual(W['seat'](k,W['TOMB'][W['PH'][k[0]]]),'寅' if birth in '亥巳' else '申')
                w=x['tables'][key]
                if W['known'](w) and x['variants'][w[0]]['tomb']:
                    keys.add(k)
            self.assertEqual(keys,{'乙酉8','辛卯2','辛酉2'})
        self.assertEqual(sum(self.w['stats']['S'][s]['seasonOnly'] for s in '春夏秋冬'),41)
