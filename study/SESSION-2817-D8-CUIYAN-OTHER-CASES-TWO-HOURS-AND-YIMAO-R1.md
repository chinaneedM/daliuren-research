# SESSION-2817｜D8 《粹言》卷五的两次报时、孙大宜题月与乙卯图末字

2026-12-27。承[上包](SESSION-2816-D8-MUNONG-21-CASES-AND-SIX-READINGS-R1.md)。main 基线 b33890b89eba49ce8f8fd73b36d158a4a193f006，tree ea5a0b76cc79b4c2dbd110ac39f127f0233ea99e，push 52091433340。

2816 同头五项成功，327 tests，174绑定、3329路径。新增6230–6256，补记0931、2249、5700、5704。C 为台北国图 NCL-06574，F 为故宫419合册中的《六壬粹言》，数字是 PDF 面次。S5 为[识典卷五](https://www.shidianguji.com/book/NCL06574A/chapter/1lytk8bztg0lm)电子行。以下只校题图和课法。

## 一、先选范围，后读初传

沿[2746总表](SESSION-2746-D8-CUIYAN-EDITION-STRUCTURE-AND-CORPUS-AUDIT-R1.md)卷五94条叙事、95个报时方案，按原表日差候选筛[179局](SESSION-2812-D8-JINGWEI-PARITY-179-AND-TWO-YI-CONTROLS-R1.md)，得22条。下表21张图及一处正文。计入的两条乙酉八同局不同案，故共21局。其余73个方案只另取辰时报时和唯一乙卯题两条作对照。旧表的残字候选与作者边界未整体重判。四课一至四、卷内定位及异文逐条见数据。

|旧号|台北面|日·时·将|三传|
|---|---|---|---|
|2740-07|[C245](https://commons.wikimedia.org/w/index.php?page=245&title=File:NCL-06574_六壬粹言.pdf)右|己未·辰·酉|巳戌卯|
|2740-08|[C245](https://commons.wikimedia.org/w/index.php?page=245&title=File:NCL-06574_六壬粹言.pdf)左|甲子·巳·亥|寅申寅|
|2740-18|[C251](https://commons.wikimedia.org/w/index.php?page=251&title=File:NCL-06574_六壬粹言.pdf)左|己亥·未·亥|未亥卯|
|2740-20|[C252](https://commons.wikimedia.org/w/index.php?page=252&title=File:NCL-06574_六壬粹言.pdf)左|丙子·辰·戌|午子午|
|2740-21|[C253](https://commons.wikimedia.org/w/index.php?page=253&title=File:NCL-06574_六壬粹言.pdf)右|癸卯·卯·未|酉丑巳|
|2741-03|[C258](https://commons.wikimedia.org/w/index.php?page=258&title=File:NCL-06574_六壬粹言.pdf)左|辛卯·寅·午|未亥卯|
|2741-04|[C259](https://commons.wikimedia.org/w/index.php?page=259&title=File:NCL-06574_六壬粹言.pdf)右|己巳·巳·子|酉辰亥|
|2741-07|[C260](https://commons.wikimedia.org/w/index.php?page=260&title=File:NCL-06574_六壬粹言.pdf)左|癸未·午·戌|酉丑巳|
|2741-09b|[C261](https://commons.wikimedia.org/w/index.php?page=261&title=File:NCL-06574_六壬粹言.pdf)左[C262](https://commons.wikimedia.org/w/index.php?page=262&title=File:NCL-06574_六壬粹言.pdf)右|丙辰·酉·辰|午丑申（断语）|
|2742-09|[C267](https://commons.wikimedia.org/w/index.php?page=267&title=File:NCL-06574_六壬粹言.pdf)左|庚申·丑·申|戌巳子|
|2742-11|[C268](https://commons.wikimedia.org/w/index.php?page=268&title=File:NCL-06574_六壬粹言.pdf)左[C269](https://commons.wikimedia.org/w/index.php?page=269&title=File:NCL-06574_六壬粹言.pdf)右|癸卯·子·戌|丑亥酉|
|2743-D04|[C271](https://commons.wikimedia.org/w/index.php?page=271&title=File:NCL-06574_六壬粹言.pdf)左|丁未·卯·戌|酉辰亥|
|2743-J03|[C273](https://commons.wikimedia.org/w/index.php?page=273&title=File:NCL-06574_六壬粹言.pdf)左右|乙酉·巳·戌|未子巳|
|2743-J09|[C277](https://commons.wikimedia.org/w/index.php?page=277&title=File:NCL-06574_六壬粹言.pdf)右|甲午·午·巳|子亥戌|
|2744-04|[C280](https://commons.wikimedia.org/w/index.php?page=280&title=File:NCL-06574_六壬粹言.pdf)右|丙寅·寅·酉|子未寅|
|2744-06|[C281](https://commons.wikimedia.org/w/index.php?page=281&title=File:NCL-06574_六壬粹言.pdf)左|癸卯·申·卯|卯戌巳|
|2744-09|[C283](https://commons.wikimedia.org/w/index.php?page=283&title=File:NCL-06574_六壬粹言.pdf)左|丙戌·丑·申|子未寅|
|2744-10|[C284](https://commons.wikimedia.org/w/index.php?page=284&title=File:NCL-06574_六壬粹言.pdf)右|己亥·未·卯|未卯亥|
|2744-13|[C286](https://commons.wikimedia.org/w/index.php?page=286&title=File:NCL-06574_六壬粹言.pdf)右|甲寅·卯·申|子巳戌|
|2744-14|[C286](https://commons.wikimedia.org/w/index.php?page=286&title=File:NCL-06574_六壬粹言.pdf)左|甲戌·未·申|辰巳午|
|2744-16|[C287](https://commons.wikimedia.org/w/index.php?page=287&title=File:NCL-06574_六壬粹言.pdf)左|丙午·午·酉|申亥寅|
|2745-08|[C296](https://commons.wikimedia.org/w/index.php?page=296&title=File:NCL-06574_六壬粹言.pdf)右|乙酉·未·子|未子巳|

S5按旧表字段有七处三传不足三字及两处巳录作己。C把这些缺位落实在图上，九条均支持旧表的规范候选。卷五三条对[24个候选](SESSION-2814-D8-CUIYAN-THREE-OR-THIRTEEN-AND-82-R1.md)有直接用处。甲子七寅起（另见[F221](https://commons.wikimedia.org/w/index.php?page=221&title=File:GGZBCK419_御定卜筮精蘊_六壬經緯_六壬粹言_六壬類聚.pdf)上左），癸卯九酉起，己巳六酉起（[F227](https://commons.wikimedia.org/w/index.php?page=227&title=File:GGZBCK419_御定卜筮精蘊_六壬經緯_六壬粹言_六壬類聚.pdf)上左）。F227上右还可读辛卯九初未，支持S5第421行后缺的第一字。

22条初传与《经纬》主列都合。若先地盘后比，丙子七、庚申六、甲午二、甲寅八不合。若比后计深，己亥九、辛卯九、癸卯三不合。仍按含临宫、止本家前、支与寄干分别计。慕农与本表各自去重后另重叠五局，合起来36局。相同日局不重复计证，重复故事亦不增独立样本。

## 二、一题两时不能排成两幅原图

S5第501–513行，C261左至C262右，[F228](https://commons.wikimedia.org/w/index.php?page=228&title=File:GGZBCK419_御定卜筮精蘊_六壬經緯_六壬粹言_六壬類聚.pdf)下右。丙辰日辰将，另报辰、酉两时。唯一画出的辰时是伏吟，图巳申寅。酉时报时的午丑申在断语里。二者属于同条叙事。辰时不在179局内，酉时在。

酉时盘差七，子丙、未子、亥辰、午亥。三四下贼，亥午中只有午与丙比，一二上克不入本层。午丑申和[《指南》旧读](data/cuiyan-s5-commission-exam-crosswalk-2741-r1.json)正文的子未寅都能按七位传下去，唯有午丑申符合这套贼先、比用次序。保留旧档所记《指南》后注及正文分层。这里没有平手，不能拿来定同孟先见。

## 三、月、日、将分别校

孙大宜案，C260左和F228上右均题丁丑三月癸未日午时戌将，图酉丑巳。S5第476行脱月。国图[《指南》卷四印十七](https://upload.wikimedia.org/wikipedia/commons/9/9b/NLC416-12jh005348-45347_%E5%85%AD%E5%A3%AC%E6%8C%87%E5%8D%97.pdf)题丁丑二月癸未日戊午时，戌将由图反推。[0688原档](SESSION-0688-GUIDE-VOL4-METROPOLITAN-SUN-COLOCATED-MARKERS-R1.md)仍存。

在丁丑对应崇祯十年的条件下，[朔日表](https://zh.wikipedia.org/wiki/崇祯)191行二月辛未朔小，顺推12日得十三癸未。三月庚子朔大，下一癸未须推43日，已出当月。故二月与日柱能并存，三月的题面有冲突。不能据此抹去三月，两书也未必互相独立。旧档按二月十三折算的现代太阳黄经落亥将，仍与图用戌将不同。此处只复算朔日距离，没有另行确定历史换将或重算天文。

## 四、乙卯隔一局，末字也要分开

[C294](https://commons.wikimedia.org/w/index.php?page=294&title=File:NCL-06574_六壬粹言.pdf)两半相接，[F243](https://commons.wikimedia.org/w/index.php?page=243&title=File:GGZBCK419_御定卜筮精蘊_六壬經緯_六壬粹言_六壬類聚.pdf)上右，S5第1210–1221行。C图末字呈未形，可与初未、右下未和第三课上亥对看，暂录未卯未。C左正文点出末传亥水。F图、正文以及S5均支持未卯亥。

两步若照C图字形依次为八、四，没有一种固定盘差能同时成立。题为巳时丑将，差八，子乙、申子、亥卯、未亥，第四课上克发用。未上卯、卯上亥，和正文相互支持。读作未卯亥限于校读层。F243下左还见未时子将乙酉图未子巳。

这个乙卯题是第五局。保持巳时要改成子将才是第六局，四上会换成亥午戌巳。它无法裁决午、戌两支。

## 复查与续接

[复算](research/cuiyan-other-cases-2817-r1.py)和[对读表](data/cuiyan-other-cases-2817-r1.json)区分图、正文和旧推值。续查卷一至四的逐日用例与按日干举例，检验卷首总数究竟约束哪些局。
