# SESSION-3277　重对三传皆孟的724条，并改正3192的一格汇总

2027-01-01 · D8 · [前篇](SESSION-3276-D8-YIWEI-DECLINE-AND-MAOXING-R1.md) · [程序](research/meng-reconciliation-3277-r1.py) · [逐局记录](data/meng-reconciliation-3277-r1.json) · [单测](../tests/test_meng_earth_3277.py)


**3192 初版把 D 与 F、S 的绝座合并写成 34。D 实为 33。** 已在[3192](SESSION-3192-D8-BIFA-19-TAI-AND-SEAT-STAGES-R1.md)拆行更正。其程序和原数据均不改。

程序按表名、日局比对[3192 原数据](data/lodge-stages-3192-r1.json)与[3275 数据](data/meng-four-3275-r1.json)，逐项比对三传、地座和三处阶段。119+111+123+124+124+123=724 条全部相符。这是两份输出的一致性检查，两者共用原表，不能当作两次独立取证。

| 乙巳七 | K | T | D | F | S | Y |
|---|---|---|---|---|---|---|
| 原表 | 卯酉卯 | 巳亥巳 | 缺 | 巳亥巳 | 巳亥巳 | 巳亥巳 |
| 三孟绝座是否计入 | 否 | 是 | 不计 | 是 | 是 | 是 |

K 与 D 都只有三十三，但原因不同。缺读不是反例，另录卯酉卯也不能当空格。已加回归测试，同时查两份数据、D 汇总行及缺字。

### 哪些是重算，哪些有增量

3192 已有从临官随位移推阶段、乙未昴星三衰和两处冠带。[3274](SESSION-3274-D8-XUANTAI-DIRECTION-AND-STAGE-R1.md)、[3275](SESSION-3275-D8-XUANTAI-SIX-TABLE-BOUNDARY-R1.md)、[3276](SESSION-3276-D8-YIWEI-DECLINE-AND-MAOXING-R1.md) 以此为底，新增八组加临与本行相生的反例、同传序跨不同阶段的逐键差集，以及从四十个候选向下排除的独立取课核验。阶段频数与乙未独衰只计一次。上一组其他入口见[3272](SESSION-3272-D8-RESCUE-HARM-AND-CHART-GUIDE-R1.md)、[3273](SESSION-3273-D8-JICHENG-DIAGRAM-EDGE-ORDER-R1.md)。
