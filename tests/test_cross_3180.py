import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['cross-tensions-3180','wealth-leak-3181','four-centres-3182','cross-triad-3183']
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Cross(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_non_harmony(self):
        for tag,days in [('害','辛酉 乙卯'),('刑','丙寅 戊寅 辛未 辛丑'),('冲','丁丑 癸未 甲申 庚寅')]:
            for d in days.split():
                self.assertTrue(all(tag in s and '合' not in s for s in self.x[d+'1']['lateral']))
        for d in ('丁丑','己丑'):
            self.assertEqual(self.x[d+'2']['own'],['合','合'])
            self.assertEqual(self.x[d+'2']['lateral'],['害','害'])
            self.assertEqual(self.x[d+'8']['own'],['害','害'])
            self.assertEqual(self.x[d+'8']['lateral'],['合','合'])

    def test_roles(self):
        t=self.y
        self.assertEqual(len(t),55)
        a=lambda q,r:{k for k,v in t.items() if v[q]==[r,r]}
        self.assertEqual(a('cross','克'),{'辛巳3','辛卯1','辛丑11'})
        self.assertEqual(a('direct','克'),{'壬申7','癸未8'})
        self.assertEqual(a('cross','受克'),{'庚戌6','庚子8'})
        self.assertEqual(a('lodge','生')-a('cross','生'),{'乙亥3'})
        self.assertEqual(a('direct','受克'),{'辛未5','丙寅7'})
        self.assertEqual(sum(v['birth']['申'] for v in t.values()),4)

    def test_three(self):
        self.assertEqual(len(self.z['geometry']),20)
        for k,v in self.z['geometry'].items():
            self.assertEqual(v['branch'],k[1] in '卯酉')
            self.assertIn(v['xy'][0],'辰戌丑未')
        for t in self.z['books'].values():
            self.assertEqual((len(t),sum(v['distinct']==3 for v in t.values())),(7,5))
            names={k for k,v in t.items() if v['walk'] and v['distinct']==3}
            self.assertEqual(names,{'丁卯10','己卯10','丁酉4','己酉4'})
            self.assertEqual([sum(i in s for k in names for s in t[k]['types']) for i in '123'],[4,6,6])
            self.assertFalse(any(v['allUpper'] for v in t.values()))
        self.assertEqual([v['mask'] for v in self.z['variants'].values()],['003','000'])

    def test_triad(self):
        for t in self.w.values():
            keys={k for k,v in t.items() if v.get('triad')}
            chosen={k for k in t if k[2:] in ('5','9')}
            self.assertEqual((len(keys),chosen-keys,keys-chosen),(9,{'戊子5'},set()))
            self.assertEqual({k for k,v in t.items() if v.get('first')},{'辛未5','辛亥9','辛巳3'})
            self.assertEqual(t['丙寅7']['ding'],'卯')
        self.assertEqual(sum(v['triad'] and v['mask']+v['upper']=='00000'
                             for v in self.w['S'].values()),5)
