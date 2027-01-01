import runpy
import unittest
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'study'
FILES=["initial-middle-white-3319","double-season-3320","lodge-image-3321","lodge-bounds-3322"]
X,Y,Z,W=[runpy.run_path(str(ROOT/('research/'+f+'-r1.py'))) for f in FILES]


class Erfan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x,cls.y,cls.z,cls.w=[m['audit']() for m in (X,Y,Z,W)]

    def test_replay(self):
        for obj,name in zip((self.x,self.y,self.z,self.w),FILES):
            self.assertEqual(obj,json.loads((ROOT/'data'/(name+'-r1.json')).read_text(encoding='utf-8')))

    def test_middle(self):
        self.assertEqual(len(self.x['rows']),24)
        self.assertEqual(self.x['stats']['S']['noTerminal'],{'狡童':2,'泆女':3,'淫泆':1,'未列':8})
        for k in ('乙巳9','乙丑9','己巳9','己丑9'):
            r=self.x['rows'][k]
            self.assertEqual({s['w'] for s in r['tables'].values()},{'酉丑巳'})
            self.assertEqual({s['other'] for s in r['tables'].values()},{'蛇青玄'})

    def test_positions(self):
        self.assertEqual([sum(map(len,self.y[n]['pairs'].values())) for n in 'KTDFSY'],[29,29,31,31,31,31])
        self.assertEqual(self.y['S']['comparisons']['子卯']['computedOnly'],['己丑'])
        self.assertEqual(self.y['S']['long']['卯']['戊子'],['卯子'])
        self.assertEqual(self.y['S']['long']['午']['丁亥'],['午卯'])

    def test_dates(self):
        self.assertEqual((self.z['n'],self.z['dates']),(141,139))
        self.assertEqual(set(self.z['double']),{'9-26','9-27'})
        self.assertEqual(self.z['variants']['奎井张翼氐斗/心'],[[100,41,49],[100,42,49]])
        self.assertEqual(max(v[0][0] for v in self.z['variants'].values()),125)
        self.assertEqual(self.z['baseline']['1-14']['lodge'],'柳')
        self.assertEqual(self.z['baseline']['3-15']['lodge'],'轸')

    def test_certificates(self):
        lodges='角亢 氐房心 尾箕 斗牛 女虚危 室壁 奎娄 胃昴毕 觜参 井鬼 柳星张 翼轸'.split()
        cycle=''.join(lodges)
        lookup={z:p for p,group in zip('辰卯寅丑子亥戌酉申未午巳',lodges) for z in group}
        self.assertEqual(''.join(lookup[s] for s in cycle),Z['PALACE'])
        for name,speed in [('given',1),('free',1),('skip',2)]:
            total=0
            for m,month in self.w.items():
                path=month[name]['lodges']
                self.assertEqual(len(path),30)
                if name=='given':
                    self.assertEqual(path[0],Z['START'][int(m)-1])
                for a,b in zip(path,path[1:]):
                    self.assertLessEqual((cycle.index(b)-cycle.index(a))%28,speed)
                score=sum(lookup[path[d-1]]==p for row,d,p in Z['targets']() if row==int(m))
                self.assertEqual(score,month[name]['score'])
                total+=score
            seen=set()
            for m,days,delta,x,y in [(5,[15,16,17],4,'卯','子'),(6,[23,24],3,'子','酉'),
                                     (7,[23,24,25],3,'酉','子'),(9,[25,26,27],1,'午','酉')]:
                if speed==2 and m in (5,6):
                    days,delta=days[-1:],2
                for d in days:
                    for row in [(m,d,x),(m,d+delta,y)]:
                        self.assertIn(row,Z['targets']())
                        self.assertNotIn(row,seen)
                        seen.add(row)
                    for i,ch in enumerate(cycle):
                        if lookup[ch]==x:
                            self.assertFalse(any(lookup[cycle[(i+j)%28]]==y for j in range(speed*delta+1)))
            self.assertEqual(total,141-len(seen)//2)
            self.assertEqual(total,130 if speed==1 else 133)
