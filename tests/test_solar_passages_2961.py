from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'study/research/solar-passages-2961-r1.py'))


class SolarPassages(unittest.TestCase):
    def test_closure_and_headers(self):
        rows=M['JIAN']
        self.assertEqual([r[0] for r in rows if not r[1]],[63,65])
        self.assertEqual(len(set(r[2] for r in rows)),12)
        self.assertEqual([r[3] for r in rows],[r[2] for r in rows[1:]+rows[:1]])
        self.assertEqual(''.join(r[-1] for r in rows),'亥戌酉申未午巳辰卯寅丑子')

    def test_distinct_questions(self):
        rows=M['compare']()
        self.assertEqual(len(rows),12)
        self.assertEqual([r[0] for r in rows if len(set(r[1:4]))!=1],[])
        self.assertEqual([r[0] for r in rows if len(set(r[4:]))!=1],['大寒'])
        self.assertEqual(rows[-1][4:],('玄枵','元枵','玄枵'))
        self.assertEqual(M['GUIDE'][6][-1],'太乙')
        self.assertNotIn('白露',[r[0] for r in rows])

    def test_all_unreported_minutes(self):
        rows=list(M['leap_witness']())
        self.assertEqual(len(set(rows)),3375)
        self.assertTrue(all(a<0<b<29*1440<c for a,b,c in rows))
        self.assertEqual(min(b-a for a,b,c in rows),22276)
        self.assertEqual(min(c-b for a,b,c in rows),22081)
        for a,b,c in rows:
            self.assertTrue(a<b-1<b+1<c)
