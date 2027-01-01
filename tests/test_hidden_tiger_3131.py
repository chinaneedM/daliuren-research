import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['hidden-tiger-3131','branch-lessons-3132','prior-year-3133']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Ghost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_inverse(self):
        j=json.loads((ROOT/'data/ghost-inverse-3133-r1.json').read_text(encoding='utf-8'))
        self.assertEqual(j['dual'],{k:r['xy']+r['hidden'] for k,r in self.x['dual'].items()})
        self.assertEqual(j['day'],{k:r['upper']+r['mask'] for k,r in self.y['rows'].items() if r['day']})
        self.assertEqual(j['old'],{k:r['year'] for k,r in self.z['rows'].items()})
        self.assertEqual(j['tigers'],{k:r['branch']+r['hidden']+r['seat']
                                       for k,r in self.x['tiger'].items() if r['attack']})

    def test_hidden(self):
        a=self.x['tiger']
        self.assertEqual([len(a),sum(r['direct'] for r in a.values()),sum(r['seat_empty'] for r in a.values())],
                         [240,48,40])
        self.assertEqual([a[k]['hidden'] for k in '甲子5昼 甲子7昼 甲子9昼 乙丑4昼 戊辰11夜'.split()],list('庚庚庚辛甲'))
        self.assertEqual((a['甲子5昼']['branch'],a['甲子5昼']['words']['S']),('午','戌午寅'))
        self.assertEqual(len(self.x['dual']),78)
        self.assertEqual(len(self.x['alt']),28)
        self.assertEqual(len(set(self.x['dual'])&set(self.x['alt'])),16)
        self.assertTrue(all(k[0]!='癸' for k in self.x['dual']))

    def test_third(self):
        a=self.y['rows']
        self.assertEqual([sum(r[n] for r in a.values()) for n in ('day','branch','local')],[32,10,40])
        self.assertEqual([k for k,r in a.items() if r['day'] and set(r['mask'])<=set('13')],['甲戌2'])
        self.assertEqual(a['甲戌2']['mask'],'13')
        self.assertEqual(a['乙未12']['mask'],'00')
        self.assertEqual(self.y['zhu'],['青','六'])

    def test_year(self):
        a=self.z['rows']
        self.assertEqual([len(a),sum(bool(r['ghost']) for r in a.values())],[140,50])
        self.assertTrue(all(r['live']!=r['ghost'] and r['ghost']!=r['dead']
                            for r in self.z['months'].values()))
        self.assertEqual({k for k,r in a.items() if r['ghost'] and '白' in r['gods']},
                         {'壬午7','乙未5','己未5','丙申3','丁酉4'})
        self.assertEqual(set(self.y['special']),{k for k,r in a.items() if r['to_stem']=='克'})
