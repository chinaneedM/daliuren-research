import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["fill-pure-3371","fill-clamp-3372","paired-age-3373","paired-harmony-3374"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class FillAndAnnual(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_nine_slots(self):
        a=self.x['rows']
        self.assertEqual(a['甲辰3']['gaps']['S'],'辰午申')
        self.assertEqual(a['甲辰3']['gaps']['F'],'辰')
        self.assertEqual(a['癸卯9']['require'],'亥')
        self.assertEqual([k for k,v in a.items() if v.get('tryDay',{}).get('fits')],['癸亥9'])
        self.assertEqual(list(map(len,self.x['options'].values())),[27,27])
        self.assertEqual(self.x['both'],[])

    def test_short_arc(self):
        for k,a,b in [('乙亥12','辰','卯'),('壬辰12','辰','卯'),('丁卯12','未','午'),('己卯12','未','午')]:
            p=self.y[k]['parts']['upper']
            self.assertEqual((p['gap'],p['seat']),(a,b))
            self.assertNotEqual(a,self.y[k]['parts']['lower']['gap'])

    def test_two_ages(self):
        self.assertEqual(self.z['models']['A'],['六后','青蛇'])
        self.assertEqual(len(self.z['good']['xun']),8)
        self.assertEqual(len(self.z['good']['fixed']),60)
        self.assertEqual(self.z['good']['xun']['丙申'],['甲子','丙寅'])

    def test_cross(self):
        a,b=self.w['combos']['fixed'],self.w['combos']['xun']
        self.assertTrue(all(self.w['cross'].values()))
        self.assertFalse(a['otherCounts'] or a['good'])
        self.assertEqual((len(b['otherCounts']),set(b['otherCounts'].values())),(12,{25}))
        self.assertEqual(len(b['good']),25)
        self.assertEqual(b['good']['甲辰'],[[['甲子',41,'午'],['癸亥',42,'巳']]])
