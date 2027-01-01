# SESSION-3107　魁度天门十四日之外，还有壬申

2027-01-01 · D8 · [前篇](SESSION-3106-D8-BIFA-46-JOINT-INVERSE-AND-BOUNDARY-R1.md) · [程序](research/gate-first-3107-r1.py) · [二局六十日](data/gate-first-3107-r1.json) · [测试](../tests/test_gate_3107.py)

**五表各有十五日戌加亥发用。删去唯一初戌与其座亥同空的壬申，恰回原列十四日。但《直指》明称壬申仍是魁度天门。** 空亡能把两份名单分开，尚不足以说明原作者为何没有列出。

[卷十 1a–1b](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L11-L21)、[卷十二](https://zh.wikisource.org/zh-hans/六壬大全/12)、[集成页 58](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_480_(1700-1725).djvu/58)先列壬午、壬辰、壬子、壬戌、癸亥昼夜皆虎，后列乙亥、丙子、丁亥、戊子、乙未、己亥、庚子、己酉、辛亥。戌加亥固定退一，须查初传，不能只查盘上有戌或传中有戌。

## 同一初传有两条路径

K/D/F/S/Y 各十五日，T 有九日可证，二局缺十二格，其中原列己酉及四壬和另加壬申皆缺。可读结果分两类。

- 十三日直接选戌，皆戌酉申。壬申四课戌壬、酉戌、未申、午未，仅一课戌土克壬水。反例壬寅同见戌壬，三课丑寅、四课子丑皆下贼，比后取子，三传子亥戌，戌在末。
- 乙未卯寅午巳、己酉午巳申未，均四课全，无直接克也无遥克。[卷一昴星](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_001.txt#L26-L31)柔日俯取天盘酉下戌，中取干上，末取支上，故分别戌卯午、戌午申。若再硬性要求戌酉申，就会误删原列两日。

## 壬申的空亡如何处理

A 下，十五日的戌在昼夜将名恰相同，六日白虎，乙己太阴、丙丁天后、戊庚玄武、辛太常。“宜观昼夜”仍须逐查，不等于二者必异。壬申属甲子旬，戌亥空。初戌本空又坐空，中酉坐戌，末申实。承[1567](SESSION-1567-RENSHEN-D11-D10-RETREAT-BAIQI-R1.md)，旧记 320 分列双空，相关新脚本本空优先，两者编码不可直接比数字。

[直指壬申第二局 L1925–1930](https://libokang.com/zh-hans/classics/liuren/the-imperially-authorised-direct-pointers-to-liuren/)原文把日鬼旬空、两虎不足畏与魁度天门仍有关隔并说。只取原文栏。[集应钤 L899–911](https://www.shidianguji.com/book/NGJ89241199902327937425/chapter/1loxcvlh7v3ua)见日上戌、辰上未及关阻文。录文有错断，按坐标定例，不凭网译立异文。不能据省举、空亡或后书解释擅补正文“六日”。

运行 `python study/research/gate-first-3107-r1.py`。
