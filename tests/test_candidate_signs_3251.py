import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["wife-signs-3251","outside-generals-3252","gui-mao-3253","ahead-behind-3254"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class SelectionScope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_type_count(self):
        for n,count in zip('KTDFSY',[100,89,109,104,109,109]):
            self.assertEqual(sum(self.x['books'][n]['singleSpirit'].values()),count)
        self.assertEqual(len(self.x['books']['S']['changed']),335)
        for key in ['戊辰11昼','甲申8夜']:
            self.assertEqual(self.y[key][0],'111')
        self.assertEqual(self.y['戊辰11昼'][-1],'子')
        self.assertEqual(len(self.y['甲申8夜'][-1]),5)

    def test_scope(self):
        t=list(self.y.values())
        self.assertEqual(len(t),1440)
        self.assertEqual([sum(v[3]==x for v in t) for x in ('全入','单入','双入','全外')],[191,540,523,186])
        self.assertEqual([sum(v[0]!=v[j] for v in t) for j in (1,2)],[424,495])
        for m,v in enumerate([124,27,24,11]):
            self.assertEqual(sum(a[3]=='全外' and a[6]==str(m) for a in t),v)
        self.assertEqual(self.y['丙寅12昼'][4:7],['子','亥','2'])
        self.assertEqual(self.y['丙寅12夜'][4:7],['戌','酉','1'])

    def test_guimao(self):
        a=self.z['exact']['昼']['locs']
        self.assertEqual((a['后']['x'],a['后']['mask']),('辰','1'))
        self.assertEqual(a['财']['seat'],'卯')
        self.assertEqual(a['神后']['positions'],'6')
        self.assertEqual(self.y['癸卯10昼'][:3],['111','110','001'])
        self.assertEqual(set(self.z['controls']),{'癸卯10昼','癸巳12夜'})

    def test_gengchen(self):
        self.assertEqual(self.w['failures'],[])
        for k,d in [('庚辰4',1),('庚辰2',-1)]:
            a=self.w['gengchen'][k]
            self.assertEqual(a['noonToUpper'],d)
            self.assertEqual(a['seatToHome'],d)
            self.assertEqual(a['noonToHome'],-2)
            self.assertTrue(all('午' not in w for w in a['words'].values()))
