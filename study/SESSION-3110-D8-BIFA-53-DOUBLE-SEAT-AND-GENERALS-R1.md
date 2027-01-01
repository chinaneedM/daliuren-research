# SESSION-3110　两蛇夹墓与壬日两后，本家能否通用

2027-01-01 · D8 · [前篇](SESSION-3109-D8-BIFA-52-SIX-HIDDEN-AND-FOUR-CORNERS-R1.md) · [程序](research/double-tomb-3110-r1.py) · [两种本家表](data/double-tomb-3110-r1.json) · [测试](../tests/test_noble_counts_3111.py)

**不能只把“两”解释成昼夜都乘同将。甲日未加丑，昼天空、夜天乙，原文明说夜有两贵。** 若上查所乘之将、下查地座本家，十二组能按卷二本家解释，唯壬日辰加亥作两后与卷二相冲突。

[卷十 3a–4a](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_010.txt#L49-L66)、[通行本](https://zh.wikisource.org/zh-hans/六壬大全/12)、[直指赋 L99](https://www.shidianguji.com/zh/book/SDZJ0728/chapter/1kjnhb18vfw9f)。日墓取木未火戌金丑水辰土辰，固定 A 取将，重复的己日辰加辰只记一次。辰加未、辰加辰按己读。下表由天盘墓支与所临地座反推位移，未标时段的只列实际相合时段。

| 墓加座 | 干与时段 | 上下相同的将 |
|---|---|---|
| 戌加巳 | 丙丁昼夜 | 蛇 |
| 辰加未、辰加辰 | 己夜、己昼夜 | 常、勾 |
| 丑加申 | 辛昼 | 虎 |
| 未加丑、未加戌 | 甲夜、甲昼 | 贵、空 |
| 未加巳 | 乙夜 | 蛇 |
| 辰加巳 | 壬癸昼夜 | 蛇 |
| 丑加丑、丑加戌 | 庚昼、庚夜 | 贵、空 |
| 辰加亥 | 壬昼夜 | 上后，地座本家待分说 |

## 一处可区分两套本位

[卷二玄武](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L1025-L1029)、[天后](https://github.com/kanripo/KR3g0031/blob/0b1e0f40ad3bfaa94e65ef5227a6346b098074cc/KR3g0031_002.txt#L1129-L1135)分别家癸亥、壬子。[粹言 L309、313](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk81lo2b03)和[1443](SESSION-1443-GUICUOJIAO-HEAVENLY-GENERAL-HOME-AND-ORDER-R1.md)所记同。壬日辰加亥为八局，昼贵巳坐子顺，夜贵卯坐戌逆，天后都在天支辰。若以下方亥为玄武家，则位下无后。若暂把亥作后、子作玄，十三组全可按上下解。两套表各扫十干十二座，都有 24 个干座组合至少一时段相合，总数不能裁定。数据 book2 另留一条未合的原列壬例，计数只取 hours 非空。

另有[现代文章](https://qimen.yi958.com/lrrk/5024)主张换位，属后出解释，不能证明卷十作者本意。也可能壬例单指昼夜俱后。若得原注直说亥为天后本家、同书以子为天后本家释另一夹墓例，或同例有不同座字，应重新比较。固定本家与布将次序分开，未改实际天将。

## 六丙与六丁的干上条件

丙寄巳，戌临巳即八局干上墓。六丙昼夜戌蛇、辰虎皆立，丙申辰旬空；丙戌本支戌与干墓同字，而三传申丑午，辰不在传。亥上辰可由命年另取。[1694](SESSION-1694-BINGXU-D5-DOUBLE-SNAKE-TOMB-CASE-R1.md)旧例相符。丁寄未，戌加巳不能同时是丁干上戌。[粹言 L647](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk81lo2b03)录六丁、干上戌、地盘巳，三者若强指同位不合。保留丁字，待核书影。卷十另举丁日戌加巳本身可以排出。

运行 `python study/research/double-tomb-3110-r1.py`。
