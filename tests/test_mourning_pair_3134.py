import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=['mourning-pair-3134','return-pressure-3135','four-void-3136']
X,Y,Z=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class FourVoid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z=[m['audit']() for m in (X,Y,Z)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_pair(self):
        a=self.x
        self.assertEqual(len(a['pair']),120)
        self.assertEqual({k[:2] for k,r in a['pair'].items() if r['first']=='吊'},
                         {'甲午','丁亥','己亥','庚子','癸巳'})
        self.assertEqual({k[:2] for k,r in a['pair'].items() if r['first']=='丧'},
                         {'甲戌','丁卯','己卯','庚辰','癸酉'})
        self.assertEqual({k[0]+k[2:] for k,r in a['signs'].items() if r['gods'][0]=='常' and r['to_g']=='克'},
                         {'辛5夜','壬5夜','壬11昼','癸7夜'})
        self.assertEqual(a['control']['己亥2']['gods'],['阴','阴'])
        self.assertEqual(a['control']['己亥8']['gods'],['常','常'])
        self.assertEqual(a['control']['辛亥2']['month'],5)
        self.assertEqual(len(a['gates']),6)
        self.assertEqual(a['gates']['乙酉3夜'],dict(year='子',month=4,tomb='未'))

    def test_return(self):
        b=self.y
        self.assertEqual(set(b['full']),{'甲午7','甲寅7','丙寅7','丙午7','癸卯7','癸巳7'})
        self.assertEqual(b['probe']['壬寅12']['words']['S']['back'],'卯寅丑')
        for k in ('癸巳8','癸卯8','癸丑8','癸亥8'):
            r=b['returning'][k]['books']['S']
            self.assertEqual((r['word'],r['gods'][1],r['seat_attack']),('午亥辰','玄勾',False))
        r=[v['books']['S'] for v in b['returning'].values() if 'S' in v['books']]
        self.assertEqual((sum(bool(x['pos']) for x in r),sum(x['seat_attack'] for x in r)),(62,51))

    def test_four_void(self):
        js=json.loads((ROOT/'data/void-inverse-3136-r1.json').read_text(encoding='utf-8'))
        r=self.z['lessons']
        self.assertEqual({k:v['word'] for k,v in js.items()},{k:v['word'] for k,v in r.items()})
        self.assertEqual(len(r),22)
        self.assertEqual({k for k,v in js.items() if v['mode']=='反吟'},{'戊戌7','己丑7'})
        self.assertEqual({k for k,v in r.items() if not set(v['mask'])&set('02')},{'甲寅2','癸丑12'})

    def test_transmissions(self):
        z=self.z['data']
        self.assertEqual([sum('0' not in r['mask'] for r in z[n].values()) for n in 'KTDFSY'],
                         [28,26,28,28,28,28])
        self.assertTrue(all(set(r['mask'])&set('02') for t in z.values() for r in t.values()))
        self.assertEqual([sum(len(r['exception']) for r in z[n].values()) for n in 'KTDFSY'],[6,4,6,5,6,6])
        self.assertEqual(len(self.z['compare']),30)
        for t in z.values():
            self.assertEqual({k for k,v in t.items() if '0' not in v['mask'] and k in self.z['lessons']},
                             {'戊辰7','戊戌7','癸丑12'})
