import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["middle-lessons-3302","middle-generals-3303","middle-pointers-3304","middle-shifts-3305"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Middle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_loci(self):
        rows=self.x['middle']
        self.assertEqual(len(self.x['dayPair']),80)
        self.assertEqual([self.x['stats'][a]['day'] for a in 'KTDFSY'],[43,42,44,44,44,44])
        s={k:r['tables']['S'] for k,r in rows.items() if 'S' in r['tables']}
        self.assertEqual(sum(len(set(w))==3 for w in s.values()),28)
        self.assertEqual(sum(len(set(w))==3 and all(X['move'](a,1-int(k[2:]))==b
                             for a,b in zip(w,w[1:])) for k,w in s.items()),25)
        for k,r in self.x['charts'].items():
            self.assertEqual((r['top'],r['right']),('申酉戌亥','亥子丑寅'))
        self.assertEqual(self.x['charts']['丁卯10']['generals'][0],'朱后常')
        self.assertEqual(self.x['charts']['戊子10']['generals'][0],'阴白勾')

    def test_residues(self):
        self.assertEqual(len(self.y['layouts']),24)
        for a,b,c in self.y['layouts'].values():
            self.assertLessEqual(len(a),1)
            self.assertLessEqual(max(len(b),len(c)),2)
        for n,table in self.y['stats'].items():
            self.assertEqual(table['A'],table['B'])
            self.assertEqual(table['A'],table['C'])
            self.assertEqual([v['all'] for v in table['A'].values()],[0,0,10])
        self.assertEqual([v['any'] for v in self.y['stats']['S']['A'].values()],[41,64,59])
        self.assertEqual({r['generals'] for r in self.y['rows'].values()
                          if set(r['generals'])<=set('朱玄阴六')},{'玄六玄'})

    def test_zhizhi(self):
        self.assertEqual(self.z['stats']['total'],dict(n=44,three=32,canopy=11,four=11,both=9))
        self.assertEqual(self.z['stats']['午卯子']['canopy'],8)
        self.assertNotIn('丁酉7',self.z['titles']['三交'])
        self.assertEqual(len(set(r['line'] for r in self.z['rows'].values())),44)

    def test_shift(self):
        for row in self.w['rows'].values():
            a=row['upper']
            self.assertEqual(a in row['up'],a==row['w'][0])
            self.assertTrue(all(y=={'午':'酉','酉':'午'}[a] for x,y in zip(row['w'],row['seats']) if x==a))
        self.assertEqual(self.w['stats']['S']['酉']['any'],13)
        pairs=self.w['monthToGeneralHour']
        self.assertEqual(pairs['3/1']['未'],'午卯')
        self.assertEqual(sum(len(v) for v in pairs.values()),32)
        self.assertFalse(set().union(*pairs.values())&set('子午卯酉'))
