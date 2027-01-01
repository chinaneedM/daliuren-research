import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["guest-shifts-3351","guest-month-3352","tianwang-hour-3353","tianwang-joint-3354"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class TianwangHours(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_guests(self):
        self.assertEqual([x['j'] for x in self.x['hourFixed'] if x['fits']],['丑'])
        start=self.x['shifts']['午']
        self.assertEqual(start['firstChou'],12)
        self.assertEqual([k for k,v in start['methods'].items() if v['exact']],['dayFromGeneral'])
        self.assertEqual(self.x['shifts']['子']['sequence'][:3],'子酉寅')

    def test_tomb_seat(self):
        a=self.y['乙酉9']
        self.assertTrue(a['markers']['六月']['劫']['initial'])
        self.assertFalse(a['markers']['六月']['灾']['inTriple'])
        self.assertTrue(a['readings']['A'][1]['onMetalTomb'])
        self.assertFalse(a['readings']['A'][1]['aboveMetalTomb'])
        self.assertTrue(all(x['申']==x['酉'] for x in a['states'].values()))

    def test_hour_and_initial(self):
        for k in ['庚子8','乙酉9']:
            self.assertTrue(all(x['both'] and not x['same'] for x in self.z[k]['tests'].values()))
        self.assertFalse(self.z['庚子7']['tests']['S']['both'])
        self.assertFalse(self.z['庚辰3']['tests']['S']['both'])
        self.assertTrue(self.z['庚辰3']['tests']['D']['both'])

    def test_count(self):
        self.assertEqual([self.w['counts'][t]['both'] for t in 'KTDFSY'],[492,432,510,506,510,510])
        for n,c in self.w['counts'].items():
            other=sum(x['daysPlates']*(4 if k in '壬癸' else 2) for k,x in self.w['byStem'][n].items())
            self.assertEqual(c['both'],other)
            self.assertEqual(c['equal'],c['daysPlates'])
            self.assertFalse(c.get('noRescueCheck'))
        self.assertEqual(list(self.w['rescue']),['丁酉9'])
        self.assertEqual(len(self.w['differences']),12)

    def test_season(self):
        for n,profiles in self.w['tiers'].items():
            for pairs in profiles.values():
                self.assertEqual(sum(pairs.values()),self.w['counts'][n]['both'])
                self.assertEqual(set(pairs),{'旺死','相囚','囚旺','休相','死休'})
        self.assertEqual(self.w['overlap']['S'],{'earth':58,'season':55})
