# SESSION-2958　清初节气表的校读与勘误

2026-12-30 · D8　[逐格转写](data/early-qing-terms-2958-r1.json) · [复算](research/early-qing-terms-2958-r1.py) · [测试](../tests/test_early_qing_terms_2958.py)

**撤回康熙十五年盛京加一刻的读法。** 同年冬至、大寒都是加二刻。顺治十五、康熙十一、十五、十八年这八列都支持同一组省差，所核范围没有“康熙十一至十五年间朝鲜、盛京各减一刻”的证据。可直接比较的43个差值含同列共用的基准，也有共用算法的可能，不能当成43次独立观测。

## 原图怎样查

|年本|京师与题年|各省横格与冬至、大寒|保留条件|
|---|---|---|---|
|顺治十五戊戌 NCL-06339|[4](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf/page4-960px-NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf.jpg) · [5](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf/page5-960px-NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf.jpg)|[13](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf/page13-960px-NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf.jpg) · [15](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/ef/NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf/page15-960px-NCL-06339_大清順治十五年歲次戊戌時憲曆.pdf.jpg)|京师、各省分列，依新法|
|康熙十一壬子 上图 GJ2310687|[太岁](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page1-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg) · [纪年](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page24-960px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|[9](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page9-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg) · [11](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf/page11-1280px-Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf.jpg)|[平台题作十四乙卯](https://commons.wikimedia.org/wiki/File:Shanghai_大清康熙十四年歲次乙卯時憲曆一卷.pdf)，卷内太岁、各省表题和纪年同指壬子。按本件内证登记，不推广至其他副本|
|康熙十五丙辰 国图229575|[3](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page3-1280px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg) · [4](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page4-1280px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg)|[11](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page11-1280px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg) · [13](https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b3/NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf/page13-1280px-NLC892-412000003503-229575_大清康熙十五年歲次丙辰時憲曆.pdf.jpg)|图13右半自右第二、四列，上下对初、一、二|
|康熙十八己未 国图44096|[2](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page2-960px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg) · [4](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page4-1280px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg)|[14](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page14-1280px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg) · [16](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page16-1280px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg)|书名路径作已未。图4与[48](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page48-1280px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg)、[51](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf/page51-1280px-NLC892-411999024510-44096_大清康熙十八年歲次已未時憲曆.pdf.jpg)月下日躔复查到刻|

跨叶接表先定本年的行序。首六横格为朝鲜、盛京、浙江福建、江南、山东、江西。初刻为0，每刻十五分。下表为从子正起的等分坐标，便于复核时支，未赋现代时区。壬子不以逆推分补京师，江西未取，冬至浙闽卯初三刻分位未取。

|年本与气|京师|朝鲜|盛京|浙闽|江南|山东|江西|
|---|---|---|---|---|---|---|---|
|顺治十五 冬至|20:02|20:42|20:32|20:14|20:10|20:07|19:52|
|顺治十五 大寒|05:08|05:48|05:38|05:20|05:16|05:13|04:58|
|康熙十一 冬至|—|06:13|06:03|—|05:41|05:38|—|
|康熙十一 大寒|—|15:19|15:09|14:51|14:47|14:44|—|
|康熙十五 冬至|04:51|05:31|05:21|05:03|04:59|04:56|04:41|
|康熙十五 大寒|13:56|14:36|14:26|14:08|14:04|14:01|13:46|
|康熙十八 冬至|22:19|22:59|22:49|22:31|22:27|22:24|22:09|
|康熙十八 大寒|07:24|08:04|07:54|07:36|07:32|07:29|07:14|

## 两种容易相互掩护的误读

1. 丙辰本图13。把「卯初一刻」与下格「卯初初刻」并看，前者的“一”在“初”与“刻”之间。冬至朝鲜卯初二刻一分、盛京卯初一刻六分，大寒朝鲜未正二刻六分、盛京未正一刻十一分。原[2946](SESSION-2946-D8-KANGXI-QIANLONG-PROVINCIAL-SOLAR-TERM-TABLES-R1.md)盛京读为05:06、14:11，两处各漏一刻。盛京减浙江由3订为18分。[2947](SESSION-2947-D8-APPARENT-TIME-AND-LONGITUDE-CONTROLS-R1.md)举例随之改为京04:55和04:51各加30分得05:25和05:21，仍晚4分。只移冬至会误得早26分，原报早11分。旧本保留于 [a66bff3](https://github.com/chinaneedM/daliuren-research/commit/a66bff37570265a5f1bbc42e624a4a859f237dce)，同步修订两篇、数据、示例与断言。WIT7231只记取格与表尾，未载误值。
2. 己未本。把「正」末横误计为一画会把一刻读为二刻。卷首亥正一刻四分与十一月十九庚戌月页亥正一刻相互校验。原试读22:34加40、30分会得23:14、23:04。实读22:19，加后分别亥正三刻十四分、亥正三刻四分，均未进子。江西亥正初刻九分减京为−10分。此误读只在工作底稿及过程汇报出现。跨支实例可取戊戌大寒京卯初、江西寅正，或丙辰冬至京寅正、盛京卯初。

## 梅表能逐项还原到哪一步

梅文鼎《历算全书》卷十二〈里差攷〉[794–359](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0794冊.djvu/364)先论南北与东西，[360](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0794冊.djvu/365)下框新题各省节气时刻，京师为准，东加西减，经度一度折四分。[361](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0794冊.djvu/366)接西减及同时异地的午线例，[362](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0794冊.djvu/367)参图与月食说明。另参[录文](https://www.shidianguji.com/zh/book/NA06358/chapter/1m87c0oms4a3u) L641–671、684。360上框与下框开头的壬申、山东极高改测说属昼夜长表，不能把这个纪年直接移给后起的节气表。另查[《皇朝文献通考》卷256，638–6](https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_0638冊.djvu/11)，康熙二十一年八月增制盛京表的语境是北极高差二度、交食与九十度表，不能据此定经差变更年。

- 先读年本，再用梅表。六行相对京师分别＋40、＋30、＋12、＋8、＋5、−10分。三本六列各验六处。壬子另取山东为共同参照，朝鲜、盛京、浙闽、江南应为＋35、＋25、＋7、＋3。冬至可验三处、大寒四处。统一以山东为参照时仍为36＋7处，残差全零。若同时将朝鲜、盛京各少读一刻，两者相差仍为10分，故单核二者差不能发现错误。
- 同表河南湖广以下西减项只登记，未计实证。与后来的[乾隆样本](SESSION-2949-D8-TONGKAO-LONGITUDE-AND-PRINTED-DELAY-R1.md)应按同地名及分合重新验。吻合只证明所列值相容，年本和梅表的传授方向、实际观测精度及六壬占时取法均不由此推定。

## 复查与续接

承 main 3f8e120468b9776441eedf9bc290227eb5e63e48，tree 5f88d11699153342eef1e9d1d24a780f03e8d1b7。[上批五项通过](https://github.com/chinaneedM/daliuren-research/actions/runs/52683739333)，701 tests，274项绑定及R2/R3回放相符。运行本页脚本及2946、2947、2958测试。下接壬子月页与省表的独立约束。保持189 OPEN/P0、历史NEXT、复读位置、第三书与软件冻结。
