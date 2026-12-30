# SESSION-2959　壬子本能否从月页恢复京师的分数

2026-12-30 · D8　[前篇与每格数据](SESSION-2958-D8-EARLY-QING-PRINTED-TERM-CORRIGENDUM-R1.md) · [按刻约束计算](research/renzi-ke-2959-r1.py) · [反例测试](../tests/test_renzi_ke_2959.py)

**月页能检出整刻的错误。只给定省与省之间的差，京师分数仍不唯一。** 以下将月页看作京师所落的整刻，分数范围0至14。这个读法要与各省表分别检验。壬子本今见月页给到刻，本次未能直接取得全五条的京师分表，不预设原装缺叶。

## 一　按页和按日交叉

上图 GJ2310687，年次见前篇。按[9](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page9-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)各省表头分别查[10](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page10-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)处暑、白露、秋分及[11](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page11-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)冬至、大寒。日躔句用“后”，白露句明分前后。下表中的末一列仅为试用梅表的结果。

|本件月页|实见日期及刻|事件|可读地方数|京师推值|
|---|---|---|---:|---|
|[图17 七月大](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page17-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|三十癸酉亥正二刻|鶉尾，省表处暑|3|22:34|
|[图18 闰七月小](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page18-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg) · [图19 八月大](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page19-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|十六己丑巳正初刻|白露八月节，八月页回指前月|5|10:07|
|[图19](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page19-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|二日甲辰酉正一刻|寿星，省表秋分|2|18:22|
|[图22 十一月大](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page22-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|三日甲戌卯初二刻|星纪，省表冬至|4|05:33|
|[图23 十二月大](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page23-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|二日癸卯未正二刻|玄枵，省表大寒|5|14:39|

七月三十癸酉的次日为闰七月初一甲戌，再过十五日为己丑。小月二十九天，初一后第三十日为八月二日甲辰。图19“前月”合图18。闰月白露前作七月用、后作八月用，邻页日躔从七月末鶉尾到八月二日寿星，不能把白露换用的对象一概扩成太阳过宫。

## 二　把“可推”与“可见”分开

- 白露。地方栏朝鲜巳正三刻二分、盛京巳正二刻七分、浙闽巳正一刻四分、山东巳正初刻十二分、江西巳初三刻十二分。依次为10:47、10:37、10:19、10:12、09:57，各减本地有符号时差，均得10:07。江南分位空不参与。依据这五格及梅表推江南10:15，即使吻合刻，也不把空位转录为零。
- 处暑。图10首二横格入子初，按亥末之后连续坐标为23:14、23:04，浙闽为22:46。减去40、30、12分均为22:34。本例只展开同一事件附近的钟面数值，不判占日、干支日或子初换日。
- 秋分。戌初初刻二分和酉正三刻七分相差10分，倒推酉正一刻七分。冬至和大寒复用前篇同格，各地结果在各自一列内相同。19个读数含前篇已用的九个，不计新增独立样本。

## 三　可以否决什么

设月页刻首为 K，地方标签为 T，梅表带符号的地方差为 D。置 f＝T−D−K，保留有符号值，切勿先除十五取余。按上表五项的顺序，所得分别为4、7、7、3、9。若误取朝鲜加25、盛京加15，两行每次都会多出十五分，五次都跳到下一刻。只验两地相差十分发现不了。

若只掌握地方间相对差，各地实际用差可以写成 D＋c。每条只要求 0 ≤ f−c ≤ 14，因此 c 的整数范围为 max(f)−14 至 min(f)，即−5至＋3。只取朝鲜、盛京两行也得同一区间。取 c＝0 依靠梅表及跨本校对，壬子本这五处月页自身并不能选中它。例如 c＝3 时白露为10:04，另一组 c＝−5 时为10:12，皆合刻首。若月页采取四舍五入报刻，以上区间的前提改变。丙辰大寒未初三刻十一分与[图24](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page24-960px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg)仍记三刻相符，按最近一刻应进未正初刻。另查[图23](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page23-1280px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg)冬至也记寅正三刻。此为跨本旁证，尚须壬子同版京师分栏验证。

## 复查与续接

运行本篇脚本及同名单测。须以当前提交回执验收。接查缪之晋的月下标记、闰月节气及日躔十二次，再向六壬书内找用将的明确例证。仅作版本与历注研究，不动排盘、第三书、复读前沿、历史NEXT与189 OPEN/P0。
