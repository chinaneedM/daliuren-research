from pathlib import Path
import json
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'


def load(name):
    return runpy.run_path(str(ROOT/'research'/(name+'-r1.py')))


A=load('fuyin-xing-3062')
B=load('bifa-xing-3063')


class Xing(unittest.TestCase):
    def test_records(self):
        for model,name in [(A,'fuyin-xing-3062'),(B,'bifa-xing-3063')]:
            self.assertEqual(json.loads(json.dumps(model["audit"]())),json.loads(
                (ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_missing_and_opposite(self):
        rows=A['audit']()['rows']
        q={d:r for d,r in rows.items() if r['omit'][0]!=r['base'][0]}
        self.assertEqual(len(q),30)
        self.assertEqual(sum(v['omit'][1].startswith('缺') for v in q.values()),9)
        for d,row in rows.items():
            s=row['base'][0]
            self.assertEqual(row['fallback'][0],s)
            self.assertEqual(row['fallback'][1:]!=row['base'][1:],d in q)
            self.assertEqual(d in q,'申寅' in s or '未丑' in s)
            self.assertEqual(d in q,row['geometry'][0]!=s)
            self.assertEqual(row['literal_yin'][0]!=s,d[0]=='乙')
            self.assertEqual(row['allow_return'][0]!=s,d in ('丁卯','己卯','辛卯'))

    def test_double_rotation(self):
        r=B['audit']()
        for p,q in [('子卯','午酉'),('卯子','酉午')]:
            self.assertEqual({d:(k+6)%12 for d,k in r['pair_keys'][p].items()},r['pair_keys'][q])
        self.assertEqual(r['printed_only_then_missing']['子卯'],[['壬申'],['壬寅']])
        self.assertEqual(sum(len(z) for x in r['printed_only_then_missing'].values() for z in x),2)

    def test_scopes(self):
        r=B['audit']()
        self.assertEqual([r['counts'][k] for k in ('both','every','different_4','both_directions_zi_mao')],
                         [80,15,2,0])
        self.assertEqual(B['lessons']('乙酉',7),'亥午辰亥')
        for d,(xy,k) in r['five'].items():
            self.assertEqual(B['lessons'](d,k)[::2],xy)
            self.assertIn([d,k,B['lessons'](d,k)],r['hits']['parallel_distinct'])
