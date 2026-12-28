# SESSION-2854｜两部《秘藏大六壬大全善本》为何共用一张题页

[六个文件的图流摘要与H总钤](data/daquan-copies-2854-r1.json) · [核对程序](research/daquan-copies-2854-r1.py) · [测试](../tests/test_daquan_copies_2854.py) · [天津等三件图](SESSION-2852-D8-DAQUAN-CHARTS-R1.md)

**首幅重合可以核到同一串字节。其余内页及题年不能随这张首幅一起归并。** 同时，韩国H与天津T虽未发现同图流，版面和缺损却高度一致。图像、实物、版式和传法要分开计。

## 三个韩国编号

| 代号 | 韩国国立中央图书馆编号 | 目前可见的层次 |
|---|---|---|
| K | 00047981958 | 既录韩抄，见2852。康熙甲申序不能直接定抄成时间 |
| H | [00047977966](https://commons.wikimedia.org/wiki/File:CNTS-00047977966_1_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC.pdf) | 文件资料页记木活字本、1887、11册。首幅校镌年相合 |
| HB | [00047977967](https://commons.wikimedia.org/wiki/File:CNTS-00047977967_6_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC._1-6-_%E9%83%AD%E5%BE%A1%E9%9D%91%28%E6%B7%B8%29_%E6%A0%A1%E8%A8%82.pdf) | 同号第六册资料页记影印本、11卷6册。首册第4幅另题同文堂 |

表内省CNTS-。资料页均为转录，版种以资料页为限。[H1](https://upload.wikimedia.org/wikipedia/commons/7/7e/CNTS-00047977966_1_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC.pdf#page=1)、[HB1](https://upload.wikimedia.org/wikipedia/commons/4/41/CNTS-00047977967_1_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC._1-6-_%E9%83%AD%E5%BE%A1%E9%9D%91%28%E6%B7%B8%29_%E6%A0%A1%E8%A8%82.pdf#page=1)同一右下补纸。对K1、H1、HB1、T1、H11、T13合计455幅，每幅取唯一内嵌图像的原始压缩字节，逐对比较不同文件。仅H1与HB1第一幅相同，长298705字节，SHA-256为 `b9023fa6ffd31625eeafdb7fcb38330b03351e7339ec7ffc857a129202d7fe5e`，另逐字节复核。重编码过的同一画面有可能漏检。未认定共用发生在哪一环节。

HB从第2幅另见封面，第3幅见1984年登记，[第4幅](https://upload.wikimedia.org/wikipedia/commons/4/41/CNTS-00047977967_1_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC._1-6-_%E9%83%AD%E5%BE%A1%E9%9D%91%28%E6%B7%B8%29_%E6%A0%A1%E8%A8%82.pdf#page=4)题咸豐丁巳重鋟，即1857年，左同文堂藏板。H第2幅见1976年登记。两次登记日期均不能充印年。HB的内容须依自身卷内逐幅查，不据重复首图著录为光绪本。

## 天津T与H的版面关系

- [T1第2幅](https://upload.wikimedia.org/wikipedia/commons/c/c0/NLC892-GBZX0301010256-249407_%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8_%E5%8D%81%E4%B8%89%E5%8D%B7_%E7%AC%AC1%E5%86%8A.pdf#page=2)与H1首幅上栏同题光绪十三年校镌，题第一善本。T见埽葉山房藏板及右下矩印，H右下遮住。T资料页十二年异记照存。两见十三年，足以排除仅把T单处误看为十三的简单解释，未定实际印年。
- T1自序3–6，H1为3–10。序末康熙甲申季秋，目录首分别7右、11。入手法11–12对19–22，十干图13–17对23–32。太岁[T18右](https://upload.wikimedia.org/wikipedia/commons/c/c0/NLC892-GBZX0301010256-249407_%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8_%E5%8D%81%E4%B8%89%E5%8D%B7_%E7%AC%AC1%E5%86%8A.pdf#page=18)与[H33](https://upload.wikimedia.org/wikipedia/commons/7/7e/CNTS-00047977966_1_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC.pdf#page=33)可数半叶11行，例行算空位24字位。T45右对H87眉条及小注，T48右对H93。
- H的[册11封面](https://upload.wikimedia.org/wikipedia/commons/1/13/CNTS-00047977966_11_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC.pdf#page=1)题卷十三。[H11第78幅](https://upload.wikimedia.org/wikipedia/commons/1/13/CNTS-00047977966_11_%E7%A7%98%E8%97%8F%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8%E5%96%84%E6%9C%AC.pdf#page=78)与[T13第40幅左](https://upload.wikimedia.org/wikipedia/commons/c/c9/NLC892-GBZX0301010256-249602_%E5%A4%A7%E5%85%AD%E5%A3%AC%E5%A4%A7%E5%85%A8_%E5%8D%81%E4%B8%89%E5%8D%B7_%E7%AC%AC13%E5%86%8A.pdf#page=40)同到亥房，冠县属东昌府下书全卷终，空框左竖约上三分之一断开，右上近角亦有缺。两件看得到的末叶没有另题刷印年。不能由十一册推断仅止卷十一，也不能由卷末尚存反推中间俱全。

## 十干图记录的独立展开

依2852的日题、数题、全格条件，保留问号与缺位。H、T共120格，116格记录完全同，另四格如下。符号差异先按读数处理。

| 干上格 | 影幅H / T | 分读 |
|---|---|---|
| 丙上戌 | 25 / 14右 | H右题重墨，T可见寅。H丙寅八缺 |
| 壬上戌 | 31 / 17右 | H首似且壬，T丑壬，都不强判五壬 |
| 癸上午 | 32 / 17左 | 四癸午与辰之间H有癸形，或邻格题。T记缺。两件都不计完整地支 |
| 癸上寅 | 32 / 17左 | 墨块后见申酉，前部不可定字数，记录符号异 |

H另同T见丁上亥卯寅题、戊上丑子题仅巳丑两字、辛上卯四辛卯辛丑、癸上巳空白。巳丑后方框只记不足三字，不指定缺末。丁上子、戊上辰疑数题加问号。两件能同时按题读成三支的631局全合。H余80缺或不可系，9含非支。共用疑难、行款与断框支持版面同源，仍不能据以排除翻刻、覆印或确定同次刷印。两件不得在推算规则时重复加权。

## 复查与续接

SRC-0696、0697，WIT-6647–6665。运行 `python study/research/daquan-copies-2854-r1.py` 与 `python -m unittest discover -s tests -p 'test_daquan_copies_2854.py'`。若已备影像，可向前者追加目录参数，按数据 scans 各键名加 .pdf 存放，装有 PyMuPDF 时复算原图流与文件摘要。仓库只存数字摘要和核读字段。

下接HB内图与K、T、D、H独立比对，尤其癸上巳、戊上丑和四辛。补H册次，续核比用格四例及第九十三法眉图。
