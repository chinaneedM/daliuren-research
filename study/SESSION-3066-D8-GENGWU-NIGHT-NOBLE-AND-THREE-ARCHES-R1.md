# SESSION-3066　庚午拱夜贵，三例中的哪一例不合“初中”

2027-01-01 · D8 · [上篇](SESSION-3065-D8-GENGWU-FIVE-FIRES-AND-TWO-CHARTS-R1.md) · [程序](research/gengwu-arch-3066-r1.py) · [逐局结果](data/gengwu-arch-3066-r1.json) · [测试](../tests/test_gengwu_3065.py)

**干上酉的庚午十二局在中、末传所临地盘拱未。若坚持限定初、中两传，这一例不合。** 其余两例在《大全》表中均合，三局若改用《探原》异传则再少一例。

## 原文和盘证

[四库系卷九 6a–6b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_009.txt#L94-L111)、[通行卷十一](https://zh.wikisource.org/zh-hans/六壬大全/11)及[识典《毕法赋上》L24](https://www.shidianguji.com/zh/book/SK1599/chapter/1k1lql7vm2mgi)列干上戌、酉、午三例，题与结语都指初中。邻条另讲干支拱夜昼贵限伏吟，勿把邻条限制移过来。识典录文可能同源，不计独立票。

[《图书集成》481 册页 65](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/65)上栏十一局、中栏十二局可见传序；[页 63](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/63)中栏三局与末助初的解语相合。沿用[1556](SESSION-1556-GENGWU-D2-D1-LUANSHOU-MAOXING-R1.md)的独立取传检查。六表的逐字转录、缺读处理见[3064](SESSION-3064-D8-SIX-TABLES-AND-THREE-PUNISHMENT-ORDER-R1.md)。

| 干上、支上 | 局号 | 传支 | 各传所临地盘 | 哪两传落午、申 |
|---|---|---|---|---|
| 戌、申 | 十一 | 申戌子 | 午申戌 | 初中 |
| 酉、未 | 十二 | 戌未酉 | 酉午申 | 中末 |
| 午、辰 | 三 | 午辰寅 | 申午辰 | 初中 |
| 午、辰 | 三，S/Y | 寅子戌 | 辰寅子 | 无 |

庚寄申，日支午，夹着地盘未。这一对在庚午十二局恒定，无法单独筛出三例。另把传支 t 还原到地盘 t−k（模十二），检验两侧是否恰为午和申。直接拿天盘两字查，表中十二局各可读异传连一对也没有。若改夜贵为丑，干支先已不拱丑；三局的异传虽有中末落寅子，也救不回整个条件。

## 为什么十二局特殊

移 +1 后，一至四课酉庚、戌酉、未午、申未，无上下克，也无遥克。刚日昴星取酉上戌发用，中取支上未，末取干上酉。因此中、末落在支、干本位是取法直接造成的。初戌临酉，不能拿它替申。若把中、末的夹拱和干支夹拱当两条独立证据，会重复计算同一对宫。

反过来，普通递传时，初、中所临是初下与初本位。要恰落午、申，位移只能是 ±2，干上只能是戌或午。十二局位移 +1，本来就应另验特殊取传。

在 K/T/D/F 各表已读范围，放宽为任意相邻两传所临夹未，恰好收回原列三局，增加初末也不再增加局。S/Y 只能收回两局。这个放宽是事后拟合，不能代改题词。要区分省文、异传、传抄差异，需另见明写中末或给出不同十二局次序的早期图解。现有材料先保留冲突。

执行 `python study/research/gengwu-arch-3066-r1.py` 与 `python -m unittest discover -s tests -p 'test_gengwu_3065.py'`。研究支线止于位置辨析，不改生产算法、正式见证或推断效验。续接 [1059](SESSION-1059-BIFA-76-SIX-HARM-REFERENCE-GRAPH-R1.md) 未算的第七十六法第四类。
