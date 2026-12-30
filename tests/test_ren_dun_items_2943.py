from pathlib import Path
import runpy
import unittest

audit = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                          'study/research/ren-dun-items-2943-r1.py'))


class RenDunItems(unittest.TestCase):
    def test_boundaries(self):
        rows, _, _ = audit['collate']()
        self.assertEqual(len(rows), 67)
        self.assertEqual([r[0] for r in rows[2:5]], ['解','冠','宴'])
        self.assertEqual([r[0] for r in rows[44:47]], ['扫','容','发'])
        self.assertEqual(rows[-1], ('猎', (117,1), (4406,8,1)))
        self.assertEqual(rows[37], ('井', (105,2), (4405,12,2)))

    def test_ming_image_columns(self):
        slots, annotations = audit['ming']()
        self.assertEqual(annotations, audit['collate']()[2])
        self.assertEqual(slots[12:14], [(7,7,1), (7,7,2)])
        self.assertEqual(slots[37:39], [(8,10,2), (8,11,1)])
        self.assertEqual(slots[58:60], [(9,1,1), (9,1,2)])

    def test_annotations(self):
        rows, w, p = audit['collate']()
        self.assertEqual(p, [4,10,12,14,22,35,37,60])
        self.assertEqual(w, [4,10,12,13,14,22,35,37,60])
        self.assertEqual([rows[i-1][0] for i in sorted(set(w)^set(p))], ['动土'])
        self.assertEqual([rows[i-1][0] for i in (7,8,51,60,65)],
                         ['训兵','边境','军征','出师','命将'])

    def test_a_missing_cell_cannot_shift_the_list_silently(self):
        import unittest.mock
        with unittest.mock.patch.dict(audit['PRINT'], {4405: [3]*11+[2]+[3]*2}):
            with self.assertRaises(ValueError):
                audit['collate']()
