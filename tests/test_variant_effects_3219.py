"""Cross-check the whole Bifa series and its variant and bracketing results."""
import json
from pathlib import Path
import re
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]/'study'


def data(n):
    return json.loads(next((ROOT/'data').glob(f'*-{n}-r1.json')).read_text(encoding='utf8'))


class VariantEffects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a,cls.b=[runpy.run_path(str(next((ROOT/'research').glob(f'*-{n}-r1.py'))))['audit']()
                     for n in (3219,3220)]

    def test_variant_archive(self):
        self.assertEqual(self.a,data(3219))
        self.assertEqual(self.a['timing'],{'初中末':32,'初':2,'中':2,'末':10,'中末':12})
        self.assertEqual(self.a['changed']['mask'],39)
        self.assertEqual([k for k,v in self.a['rows'].items() if 'anyVoid' in v['diff'] and 'first' not in v['diff']],['甲子11'])

    def test_return(self):
        t=data(3215)['books']
        for k,v in self.a['rows'].items():
            for w,record in v['fields'].items():
                for n in v['forms'][w]:
                    self.assertEqual(record['returned'],t[n].get(k,{}).get('fits',False),k)

    def test_centres(self):
        self.assertEqual(self.b,data(3220))
        old=data(3112)
        p=self.b['nobles']
        self.assertEqual({k for k,v in p.items() if v['kind']=='重位'},set(old['same']))
        self.assertEqual({k for k,v in p.items() if v['kind']!='重位'},set(old['both']))
        self.assertEqual({k for k,v in p.items() if v['kind']=='夹一'},
                         {k for k,v in data(3216)['frames'].items() if v['both']})
        self.assertEqual(len(self.b['days']),10)
        for v in self.b['days'].values():
            self.assertEqual(len(set(v['centres'])),12)

    def test_map(self):
        laws=set()
        paths={p.name for p in ROOT.glob('SESSION-3*.md')}
        for idx,start in [(3100,3062),(3137,3101),(3163,3138),(3184,3164),(3217,3185)]:
            body=next(ROOT.glob(f'SESSION-{idx}-*.md')).read_text(encoding='utf8')
            links=set(re.findall(r'\]\((SESSION-\d+-[^)]+\.md)\)',body))
            self.assertTrue(set(range(start,idx))<={int(x[8:12]) for x in links if x in paths})
            for lo,hi in re.findall(r'^\| (\d+)(?:–(\d+))?',body,re.M):
                laws.update(range(int(lo),int(hi or lo)+1))
        self.assertEqual(laws,set(range(1,101)))
