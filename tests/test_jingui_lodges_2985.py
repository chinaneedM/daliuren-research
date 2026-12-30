import runpy
from pathlib import Path
import unittest

X = runpy.run_path(str(Path(__file__).resolve().parents[1]/"study/research/jingui-lodges-2985-r1.py"))
lines, rows = X["models"](), X["ROWS"]
record, rotate = X["record"], X["rotate"]


class JinguiLodges(unittest.TestCase):
    def test_invert_per_month(self):
        self.assertEqual(len(set(X["BELT"])),28)
        self.assertEqual("".join(X["invert"](r)[0] for r in rows), "室奎胃"*4)
        for i in range(4):
            partial = [r[:i]+(None,)+r[i+1:] for r in rows]
            self.assertEqual([X["invert"](r)[0] for r in partial], list("室奎胃"*4))

    def test_unknown_slots_and_window(self):
        self.assertEqual([X["totals"](lines[k]) for k in ["literal","palace","six","quarter"]],
                         [(24,132,7,44),(30,132,10,44),(18,132,1,44),(131,132,43,44)])
        self.assertEqual(X["totals"](lines["quarter"][3:],rows[3:]),(101,102,33,34))
        changed = list(rows)
        changed[5] = (1,8,19,22)
        self.assertEqual(X["totals"](lines["quarter"],changed),(131,135,43,45))
        with self.assertRaises(ValueError):
            X["score"](rows[9],X["dates"]("室"))

    def test_hand_examples(self):
        for k, days in (("literal","心柳心娄"), ("quarter","心昴毕亢"), ("six","角柳房壁")):
            self.assertEqual("".join(lines[k][m-1][d-1] for m,d in ((1,21),(6,2),(9,3),(9,14))),days)
        self.assertEqual(lines["literal"][0][11:14],"柳星张")
        self.assertEqual(lines["quarter"][9][25:29],"女虚危室")

    def test_dingmao_ten(self):
        self.assertEqual(record("丁卯10")[1:],("酉子卯","丑","午"))
        def rooster(s):
            return [i for i,x in enumerate(X["dates"](s),1) if X["HOUSE"][x]=="酉"]
        self.assertEqual([rooster(s)[:3] for s in "室奎胃"],[[5,6,7],[3,4,5],[1,2,3]])
        self.assertEqual(rooster("毕"),[1,27,28])
        self.assertNotIn(1,rooster("觜"))

    def test_three_independent_inputs_to_rotation(self):
        for data, g in zip(X["CHARTS"],"戌申巳"):
            self.assertEqual(X["solve"](data),[[g],[g],[g]])
            day,hour,pairs,seq,_ = data
            k = rotate(day,g,hour)
            self.assertEqual(record(k)[:2],(pairs,seq))
            self.assertEqual([s[k] for s in X["E"]["tables"]()],[seq]*3)
            self.assertNotIn(record(k)[2],"丑未")
            self.assertEqual(record(k)[3],hour)

    def test_guiyou_and_gengxu_controls(self):
        self.assertEqual(record(rotate("癸酉","未","酉"))[1:],("未巳卯","午","酉"))
        self.assertEqual(record(rotate("癸酉","午","酉"))[1:],("午卯子","未","酉"))
        self.assertEqual(record(rotate("庚戌","辰","辰"))[1:],("申寅巳","辰","申"))
        self.assertEqual(record(rotate("庚戌","辰","酉"))[1:],("戌巳子","酉","卯"))
        self.assertEqual([j for j in range(1,13) if record("庚戌"+str(j))[1][0]=="卯"],[])
        self.assertEqual([j for j in range(1,13) if record("庚戌"+str(j))[1][0]=="戌"],[6])
        with self.assertRaises(ValueError):
            rotate("庚卯","辰","酉")

    def test_contact_vs_first(self):
        for k in ("己卯4","丙午4"):
            self.assertEqual(record(k)[1:],("子酉午","未","卯"))
        self.assertEqual(record(rotate("壬子","午","卯"))[1:],("午酉子","丑","卯"))
        self.assertEqual(record(rotate("己酉","亥","申"))[1:],("卯午酉","丑","子"))
