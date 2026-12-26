# SESSION-2746｜《六壬粹言》版本结构与双库索引审计 R1

日期：2026-12-26。基线 main fa675e1ba62b071ff208b364581dd3cd786b723c，tree f3f60834659969f89edfeee06ef9da914cb3908e；旧头五任务通过，Foundation 327 测试。旧历史前沿 SESSION-2523、原 NEXT、189 OPEN/P0 不变。此包是首轮导航与索引验收，不称全部校勘完毕。

## 1. 十四卷与六卷导航

Q 为法海经藏十四卷电子录文；S 为识典 NCL06574A，S1–S6 是按 Next 顺序赋予的位置号，不是校改卷题。

| Q | 主题 | S位置 | 边界等级 |
|---|---|---|---|
| 1 | [辨非十则](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/1/) | 未独立定位 | NOT_LOCATED_IN_OBSERVED_S_NAVIGATION |
| 2 | [立课](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/2/) | S1 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 3 | [经课](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/3/) | S1 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 4 | [要将](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/4/) | S1 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 5 | [吉神](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/5/) | S2 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 6 | [凶煞](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/6/) | S2 | OPENING_SEARCH_INDEX_AND_S_ANCHOR |
| 7 | [格例](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/7/) | S2 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 8 | [占法](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/8/) | S2 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 9 | [指南汇笺一](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/9/) | S3 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 10 | [指南汇笺二](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/10/) | S3 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 11 | [指南汇笺三](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/11/) | S4 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 12 | [指南汇笺四](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/12/) | S4 | CHAPTER_ANCHOR_NOT_FULL_COLLATION |
| 13 | [慕农占验一](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/13/) | S6 | CASE_CROSSWALK_NOT_EXHAUSTIVE_S6 |
| 14 | [慕农占验二](https://www.qiwentop.com/yizang/shu-shu/liu-ren-cui-yan/14/) | S6 | CASE_CROSSWALK_NOT_EXHAUSTIVE_S6 |

- [S1 卷一](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk81lo2b03)：总歌诀、立课、经课、要将；L8–138 总歌诀；L140起立课；L620–649要将末；Next→S2。
- [S2 卷三（网页重号）](https://www.shidianguji.com/book/NCL06574A/chapter/1mjycluwkr3t5)：吉神、凶煞、格例、占法；L7吉神、L200凶煞、L501格例、L626占法、L831末、L833 Next→S3；两处网页卷三不得据此改古本卷题。
- [S3 卷三](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk87exyjhq)：指南汇笺前半；婚姻起、L126仕宦、L183经商、L255出行、L366–370音讯末；对应Q9/10。
- [S4 只壬粹言卷四（网页）](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk89jbj3mu)：指南汇笺后半、田蚕畜牧等；L8趋谒；L286–303晴雪末；L305–357田蚕畜牧等补段；Next→S5；Q12 L158–160已卷终。
- [S5 卷五](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk8bztg0lm)：他家占验；L36–1280；独立卷题在Q目录未见同名卷。
- [S6 卷六](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk8dw7rfux)：慕农占验附存；Q13/14旧逐案对照；不得称识典卷六完整独立61条。

关键异同：Q1辨非十则在已见S导航未独立定位；S4晴雪后另见田蚕畜牧等，Q12晴雪后卷终；S5他家占验在Q目录未见独立同名卷；Q13/14慕农逐案与S6对照是既有交叉索引，不能倒推S6全部独立条目恰为61。Q6入口采用搜索索引及S正文锚点；其他为题目/章界定向查阅，未做逐字全校。

## 2. 双库计算与定位缺陷

S5 94主叙事、95展开课式、87几何键；88主叙事链接指南，6未匹配（2745-01、2745-02、2745-03、2745-04、2745-05、2745-06）。归一固定表91/95，指南链接投影83/89；各自分母不得混用。慕农61条，Q及S候选各59几何键；Q固定三传56/61，异文候选58/61；原题条件日期44、缺月/缺日或冲突17。合计155主叙事索引、156投影；两个集合交键Q原题 6 个、S候选 6 个，仅提示定向复查，不认定同案。

本轮首次严格区间非重叠断言失败。定位后确认无倒置、无多行交叠；以下6对共享恰一电子边界行，原数据保留：

- 2740-05 / 2740-06：L98
- 2740-09 / 2740-10：L151
- 2742-03 / 2742-04：L566
- 2743-D01 / 2743-D02：L700
- 2743-D02 / 2743-D03：L706
- 2743-D03 / 2743-D04：L718

不得据共享行合并叙事；也不得把相邻定位间空行当缺正文。S归一异传4、Guide异传6，慕农Q异传5及候选异传3、17日期未定条目、各批历法与太阳黄经字段指针均在JSON异常栏；原字、候选与分母分开。此轮未补造逐案日期或缺字。

## 3. 版本与郭氏来源证据

- [CATALOGUE_OPENED](https://catalog.digitalarchives.tw/item/00/07/ed/4e.html)：06574刘赤江钞本三册，年代不详。
- [FILE_DESCRIPTION_OPENED_PDF_FAILED](https://commons.wikimedia.org/wiki/File:NCL-06574_%E5%85%AD%E5%A3%AC%E7%B2%B9%E8%A8%80.pdf)：六卷330页；未见目标原叶。
- [SEARCH_INDEX_ONLY](https://ctext.org/wiki.pl?chapter=279965&if=en&remap=gb)：道光六年序；分毕法补谈、指南汇笺、陈郭占验；直开失败。
- [OFFICIAL_CATALOGUE_SEARCH_INDEX_ONLY](https://www.digital.archives.go.jp/file/1076357)：305-0281，郭载騋编，明末刊本，六册，课经四卷毕法二卷；直开失败。
- [SEARCH_INDEX_ONLY](https://www.shidianguji.com/book/NA09040/chapter/1m7ovzuwemxbe)：序署甲申；不擅定公元年或与大全同版。
- [CATALOGUE_SEARCH_INDEX_ONLY](https://ci.nii.ac.jp/ncid/BB13299088?l=en)：B60:717，大全13卷，1704自序非刊年；另书。

刘赤江钞本馆目与道光六年序是不同层级；不把序年当钞本年代。郭氏课经集/毕法与13卷大全不合并书目，甲申不擅定公元年；暂无郭氏占案直接引自课经集的原文链。馆目原链接、Commons原PDF未取回目标叶；待真实原影校正文题、作者界及缺字。

## 4. 保存与下一工作包

- [结构与索引数据](data/cuiyan-edition-structure-2746-r1.json)；[复核程序](research/cuiyan-edition-structure-2746-r1.py)。固定两汇总与11前批档案的Git blob，JS实读核验、重建双库计数与六边界异常通过；Python独立入口未实跑，CI待本提交远端验收。
- 来源678不变，新增WIT5705；保留原登记链。原NEXT SHA256 c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4 不变。软件冻结、第三书门禁和历史问题不改。
- 续核Q1与S总歌诀逐节异同、S4补段和S6新增题目，细化逐条残字/历日/月将异常表；沿郭氏馆目取课经集直接原文。原影未得不得宣布版本谱系完成。
