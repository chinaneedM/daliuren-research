# SESSION-3272　从怀子救母到闭口，怎样用课图检验一句断语

2027-01-01 · D8 独立复读 · 先前入口 [3221](SESSION-3221-D8-BIFA-01-100-RESEARCH-GUIDE-R1.md)、[3238](SESSION-3238-D8-KEJING-CUIYAN-POSITION-GUIDE-R1.md)、[3255](SESSION-3255-D8-WULEI-AND-REFERENTS-GUIDE-R1.md)

## 先看丙子日，未到底帮谁

卯将加申时，顺移七，干上子、支上未，传子未寅。把“未”放回句子，能同时读出三层。

| 句子所问 | 必须保留的两个位置 | 本例 |
|---|---|---|
| 何处相害 | 天支与所加地支 | 未在子上，子未相害 |
| 谁发用 | 取初所出课与日支 | 初子出在干上，与日支同字 |
| 谁救谁 | 受克者、来克者，并查制克者 | 子水克丙，支上未土制子水 |

第三行若把丙删掉，只剩未土克子水，就很难看出何以名救。改用旧传寅酉辰，第一行保持，后二行中关于发用与制初的说法都得重查。

- [3256](SESSION-3256-D8-VOL8-COLOURS-AND-RELATION-DIRECTION-R1.md)、[3257](SESSION-3257-D8-VOL8-HELD-ELEMENTS-AND-FIVE-PUNISHMENTS-R1.md)、[3258](SESSION-3258-D8-VOL8-SEASON-END-DAY-ALLOCATION-R1.md)、[3259](SESSION-3259-D8-VOL8-CHILD-RESCUES-MOTHER-R1.md) 从颜色、所怀、季末余气回到生克。给定生克次序，子制克母者能直接推出。它不能保证盘上必有此子，更不决定落处。
- [3260](SESSION-3260-D8-VOL8-WUXING-DAYI-PARALLEL-R1.md)、[3261](SESSION-3261-D8-SIX-HARMS-PAIRING-AND-DIRECTION-R1.md)、[3262](SESSION-3262-D8-QINHAI-TEST-OF-INITIATION-R1.md)、[3263](SESSION-3263-D8-BINGZI-SIXTH-HARM-AND-RESCUE-R1.md) 两书平行文、六害生成和侵害课。配对可以双向重建，断语仍须标注谁加在谁上。
- [3264](SESSION-3264-D8-SHEN-OVER-HAI-DIRECTION-R1.md) 申加亥在卷一与卷七有终、无终相反。暂留分歧，不能为求统一删去一句。

## 再看图文，什么信息最有判别力

| 容易误判的证据 | 换用的检查 | 可核范围 |
|---|---|---|
| 同是午辰寅，传将也相同 | 查第三课下支和第四课 | 《集成》76、115 面内图均合庚子三，后者题头另作庚午 |
| 同是申金克卯木 | 分别核卯下、申下，再核全图 | 庚子正文顺一，通行附图退一 |
| 甲戌一例在上下两层都显示前克后 | 再看己巳、庚子 | 比较天盘两神，三例全合。改比两落宫，仅一例相合 |
| 同是辰乘玄武、逆数得丑 | 查支阳和支阴 | 阳神图支两课指甲子五，正文另有甲辰例 |

前两题与三例对读 [3265](SESSION-3265-D8-GENGWU-GENGZI-REPEATED-CHART-R1.md)、[3266](SESSION-3266-D8-GENGZI-REVERSE-SHIFT-R1.md)、[3267](SESSION-3267-D8-XINGDE-THREE-POSITION-TESTS-R1.md)。后题 [3269](SESSION-3269-D8-JIAZI-JIACHEN-CHART-IDENTITY-R1.md)。这四项是查图的具体办法，不是所有异本的定本结论。

## 最后检查两个容易偷换的条件

1. [3268](SESSION-3268-D8-XINGDE-AND-BIKOU-CONDITIONS-R1.md) 刑德不相克指示转查闭口。六表均能找到转查条件与闭口三法不等价的证据。各表的缺读及同局昼夜分别记，不能当作几千次独立占验。
2. [3270](SESSION-3270-D8-JIA-DAYS-TWO-REFERENCES-R1.md)、[3271](SESSION-3271-D8-YIMAO-YIN-AND-BASE-SEAT-R1.md) 度四、旬尾、阳神本位上神在甲戌四可得同支，在甲子五却全异。乙卯八的申是阴神，卯是申所临的地支。所问字段不可省略。

### 重算入口

[test_secondary_colours_3256.py](../tests/test_secondary_colours_3256.py)、[test_harm_readings_3260.py](../tests/test_harm_readings_3260.py)、[test_diagram_seats_3264.py](../tests/test_diagram_seats_3264.py)、[test_closed_transfer_3268.py](../tests/test_closed_transfer_3268.py)。另有[独立转盘](research/independent-seats-3267-r1.mjs)，只用环列和已给题图条件，不取 Python 数据。

本组保留历史 NEXT、开放事项和软件冻结。所见图页均属定向复核，尚未完成新见证去重。下一步沿申亥两向回查玄胎，分开“进退”与天盘位移、三传次序和迟速。