# SESSION-2935　另两份四库数字载体与旧授时第84率的实读控制

2026-12-30 · D8 · 固定基线 c93d8673dd2dd95b2eb83b3589bd35d67af4b0be，tree 46195c09b6be4edff94424b548945caf055db47b，run52545913069五作业成功、651 tests，R3及台账回放通过。接[2933](SESSION-2933-D8-ZHU-RATE-TABLE-FIRST-LEAVES-FACSIMILE-R1.md)、[2934](SESSION-2934-D8-RATE-PREFIX-COVERAGE-AND-LEGACY-INDEX-SEVEN-R1.md)。[数据](data/rate-table-closure-2935-r1.json) · [复算](research/rate-table-closure-2935-r1.py)。

## 一　不同扫描入口不等于新原本

重新尝试0786册475、476、576、577的指定页，均失败。定位[浙江大学CADAL06054858](https://commons.wikimedia.org/wiki/File:CADAL06054858_聖壽萬年厯·卷首~卷一.djvu)卷首至卷一134幅、[CADAL06054861](https://commons.wikimedia.org/wiki/File:CADAL06054861_律厯融通·卷一~卷二.djvu)卷一至二175幅，均四库系列，未确认和0786册的物理底本关系。两个整本DjVu链接、第60幅候选均失败；前一文件容器下载DNS失败，无本地文件或新页目验。 [CTEXT卷首至卷一](https://ctext.org/wiki.pl?chapter=340664&if=en&remap=gb)检索命中黄赤道率及相邻术文，但机器表格识字严重混乱，实际正文入口未取得，不据之填表。 [普林斯顿郑藩本](https://dpul.princeton.edu/global-book-forms/catalog/dcbc386x637)目录20册，数字内容链接跳至通用viewer，未取得卷叶；[哈佛第15册文件](https://commons.wikimedia.org/wiki/File:Harvard_drs_15498530_樂律全書_v.15.pdf)馆目79幅，但整本与IIIF入口失败，分册内容尚未确认。均保留为书目/定位，不称率图后段已得，也不计独立原本增量。

## 二　定位旧代理唯一相邻积度不闭合项

2923保存2196旧R/r 92行（初位计算0）。精确比较前91整段的R[i+1]−R[i]与r[i]，仅i=84不合，差−.0005。[点校元史54](https://zh.wikisource.org/zh-hans/元史/卷054) L777–787实读第84积84.5753、率.9228，第85积85.4981；与[四库录文](https://zh.wikisource.org/zh/元史_(四庫全書本)/卷054)L371–375连排暂拆相合。故新研究勘误分支单独用.9228，而不改写2196、2923、2929等历史记录。保留.9233作为旧输入；不能证明其来源或历史原刻字形。仍没有朱氏84位影印。

|索引|点校电子层|四库电子层|
|---|---:|---:|
|7|1.0823|1.0822|
|11|1.0772|1.0773|
|25|1.0482|1.0402|
|84|.9228|.9228（连排暂拆）|

第7项与2933影印共同前缀相容；第11和25项电子异读保留，不凭闭合自动订正古籍。点校末段L809–815按赤增.2877/黄增.3125得到.92064为派生率；不称原书另印五位率。转2936精确计算连续性、验证旧模型调用范围。

本次WIT7161–7165，馆目、检索定位、电子录文分级，新增原图0。历史NEXT、189 OPEN/P0、第三书及软件冻结保持。
