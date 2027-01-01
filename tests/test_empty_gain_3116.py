import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['empty-gain-3116','broken-wealth-3117','canopy-first-3118']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Canopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_jia_and_gui(self):
        self.assertEqual(self.x['candidates'],['戊子12'])
        c=self.x['cases']
        for v in ('甲寅12','甲戌12'):
            self.assertEqual({r['word'] for r in c[v]['words'].values()},{'辰巳午'})
        self.assertEqual(c['丙午4']['tops']['mask'],'1212')
        for name,r in c['癸未5']['words'].items():
            self.assertEqual((r['word'],r['mask'],r['generals'].index('贵勾常')),
                             ('巳丑酉','201',0) if name in 'KTDF' else ('卯亥未','000',1))

    def test_wealth(self):
        for name,r in self.y.items():
            if name in ['戊申11','丙寅10','丁卯11','己酉9']:
                self.assertEqual({x['mask'] for x in r['words'].values()},{'012'})
        self.assertEqual(self.y['己酉7']['words']['D']['word'],'卯酉卯')
        self.assertEqual(self.y['己酉9']['words']['D']['word'],'亥卯未')
        self.assertEqual(self.y['癸未8']['words']['D']['first_grave'],[True,False])

    def test_cap(self):
        for cases in self.z.values():
            self.assertEqual(len(cases),60)
            self.assertEqual(sum(v['tomb'] for v in cases.values()),15)
            self.assertEqual({k for k,v in cases.items() if v['tomb'] and any(v['first'].values())},
                             {'壬申8','乙亥10','乙未10'})
            self.assertEqual({k for k,r in cases['壬辰8']['first'].items() if r is False},set('TDFSY'))

    def test_js_fixture(self):
        js=json.loads((ROOT/'data/canopy-check-3118-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(set(js['caps']),{k for k,r in self.z['水土'].items() if r['tomb']})
        for k,r in js['caps'].items():
            z=X['L']['Q']['analyze'](k)
            self.assertEqual(r['rows'],z['lessons'])
            self.assertEqual(set(r['pool']),set(z['eligible']))
        for k,r in js['clues'].items():
            row=self.y.get(k) or self.x['cases'][k]
            self.assertEqual(r['chains'],{s['word']:s['mask'] for s in row['words'].values()})

    def test_both_void(self):
        self.assertEqual(self.x['cases']['戊子12']['tops']['mask'],'1300')
        self.assertEqual(self.x['cases']['乙巳2']['words']['D']['mask'],'132')
        self.assertEqual(self.y['壬寅1']['words']['S']['mask'],'003')
        # All branches and seats over the complete domain, independent of the legacy priority code.
        for k,xy,v in X['S']['plates']():
            z='子丑寅卯辰巳午未申酉戌亥'
            d=int(k[2:])-1
            mask=X['flags'](k,z)['mask']
            for a,b,m in zip(z,z[d:]+z[:d],mask):
                self.assertEqual((int(m)&1!=0,int(m)&2!=0),(a in v,b in v))
