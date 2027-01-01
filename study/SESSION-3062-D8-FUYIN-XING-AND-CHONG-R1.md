# SESSION-3062　为什么六十日伏吟全排对，仍分不清取刑和取冲

2027-01-01 · D8 · [上篇](SESSION-3061-D8-DINGYOU-CLOCK-DISCRIMINATION-R1.md) · [六种读法复算](research/fuyin-xing-3062-r1.py) · [逐日逐步结果](data/fuyin-xing-3062-r1.json) · [单测](../tests/test_xing_fuyin_3062.py)

**两步争议分布在三十日。** 伏吟时，申的对冲恰为寅，未的对冲恰为丑。若有人主张这两处无刑可取便改用冲，只看三支，连六十日全表也不能区别两种解释。可是书中有作者对动作的说明，可以进一步判断。

恢复基线 main 9cd40fd5d6e92295f2f5fde4e4c62bb76dfa4622 与上轮验收一致，[五项通过](https://github.com/chinaneedM/daliuren-research/actions/runs/53081993192)，842 tests，R2/R3 已核。按导航续 [3023](SESSION-3023-D8-SANHE-SEASONAL-XING-GENERATOR-R1.md)。[0012](SESSION-0012-JINZHEN-P8-THREE-PUNISHMENTS-DEEP-READ-R1.md)已有术语分层，[2588](SESSION-2588-D8-FUYIN-60-XING-REPLAY-AND-THREE-TABLE-ANOMALIES-R1.md)、[2642](SESSION-2642-D8-HUANG-HU-FUYIN-PRIORITY-AND-MUTUAL-PUNISHMENT-R1.md)已有六十日与互刑特例。本篇只新增两步缺失的影响、解释等价及同书解释文字对照。

## 先按篇名对卷，避免把两套卷号相加

下表对读 Wikisource 普通录文和 Kanripo 固定本 WYG 电子文本。后者为刻叶标记的转录，未逐叶验图。巳、己及卯、夘等字依栏位和上下文对照，保留差异。两组不得当作两次独立实占。

|主题|普通录文|WYG 与判别信息|
|---|---|---|
|环列与朋刑|[卷一，刑](https://zh.wikisource.org/zh-hans/六壬大全/1) L2715–2722|[一 37a–38a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L589-L608) 环列行至未→辰、申→亥，后面列能刑与不能刑，反对未→丑、申→寅。生成图的步进和朋刑断语不能合成一个无条件后继表。|
|发用及换位|同卷 L151–153|[一 3a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L42-L48) 注按阴阳写换取日辰。普通电子版“阳日用辰，阴日用日”连在返吟末尾，不能只靠网页断行归篇。|
|伏吟课、自任、自信、杜传|[卷七](https://zh.wikisource.org/zh-hans/六壬大全/7) L949–1025|[五 44a–47b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_005.txt#L780-L846) 明列六癸、甲丙戊庚、丁己辛及乙壬各支，说明中末用刑。WYG L816 小题作自任，L820 收作自信；普通录文癸丑例，WYG L794 癸巳例，分存。|
|刑伤课和刑德格|[卷九](https://zh.wikisource.org/zh-hans/六壬大全/9) L1110–1136|[七 25a–27b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_007.txt#L438-L484) 逐列两条有向关系，刑德格另给三合组与方位。庚子例子→卯，亥将戌时位移一，卯下寅、申下未，能核所临方向，不区分两争议边。|
|《毕法赋》第七十五法|[卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12) L309–316|[十 30a–31a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L530-L549) 三字刑列六序，更在水流趋东、木落归根的解释里明说申能刑寅、未能刑丑。|

**证据强弱有别。** 丙戊、庚及三未日给出传序。壬申、乙未所处段落更明确说初传自刑，改以支作中，再用刑取末。这排除了在解释该段时一概称其为“无刑改冲”的做法。第七十五法对两步的称名更直白。卷一的反对意见仍成立为文本事实；“世本”指书名、通行传本还是别义，现无版本证据定名。尚不能借编书次序断成书早晚、作者归属或唯一古法。

## 六种假设的独立分账

先把伏吟各段分组扩成一份互不重叠的 60 日读数，再由日干支重建。乙、癸有克从干上取，余刚干柔支，初见辰午酉亥换到另一课位；中自刑取冲。卯子互刑回首按杜传例改午。以[2524 经纬规则栏](SESSION-2524-JINGWEI-EXPLICIT-FUYIN-FANYIN-RULE-CROSSCHECK-R1.json)另核。只比较 rule 栏，图表歧异沿 [2774](SESSION-2774-D8-FUYIN-JIAZI-AND-JINGWEI-FOUR-DIFFERENCES-R1.md) 与 [2886](SESSION-2886-D8-FUYIN-AND-SHARED-TITLES-R1.md)，未据计算改字。

|只改下列条件|与分组读数同序|其余|
|---|---:|---|
|保留完整刑表及三卯特例|60|0|
|两步留空|30|9 日中传即停、21 日缺末|
|把环列的未→辰、申→亥直接用来取传|30|30 日异序|
|缺两步即补冲|60|30 日取法标记发生改变|
|初自刑一概阳日取支、阴日取干|54|六乙均回辰，六乙的初传原已取干上|
|子卯回到初传也不改冲|57|丁卯、己卯、辛卯|

申→寅用于取中 6 日（六庚），取末 16 日（丙戊十二、丁己辛三巳、壬申）。未→丑用于取中 3 日（丁己辛三未），取末 5 日（乙未、丁己两酉两亥）。无同日重叠。庚午从申起，完整表得申寅巳，直用环列得申亥巳，首末皆同而中异。乙未辰未丑，直用环列变辰未辰，若把阴日小注机械前置则变辰辰戌。三个错误来源能由一例分开。

补冲是人为设计的对照，未见本段如此立法。若给每步只存结果支，后人无从判断走了哪条解释。研究表应同时保存出处、取法、被作用的支与目标支。这里不动生产规则，亦不把八字刑法移入。三卯异传另见 [1115](SESSION-1115-FUYIN-ZIMAO-CYCLE-CROSSBOOK-R1.md)。

## 复查与续接

运行本篇 Python 和 `python -m unittest discover -s tests -p 'test_xing_fuyin_3062.py'`。接第七十五法一字、二字、三字的计数对象及表例。无新实占，未重读用户私页，不关闭历史义务。
