# SESSION-3036 D8｜嵌套干支计数与遁干：同形、逆解、反例

2026-12-31。固定基线 9891ffb2c08cff83685021e3319c2042bc547e12，tree c926675d6e456a57991046be93868ffe3d0480c0，CI [52927460100](https://github.com/chinaneedM/daliuren-research/actions/runs/52927460100) 五作业success，839 tests；R3回执同头同树，297绑定、3375路径、923来源/8120见证、249增量、189 OPEN/P0=1；原NEXT 846行、136695码点、SHA256 c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4。承3035跨术数共同研究；旧天文及共同研习任务不覆盖。复核四仓共同入口仍存在；本轮更新共享总索引即可由其他仓的动态链接到达，不重复创建研究副本。未对其他仓全部历史CI、P0及原图重新验收。

## 一、源证和旧工作去重

[国博刻干支表牛骨](https://www.chnmuseum.cn/zp/zpml/kgfjp/202108/t20210802_250928.shtml)机构说明该商末牛肩胛骨残存甲子至癸巳的半表，支持干支纪日；非本轮目验全表，不回推1.8万或2.1万年前造字。[三命通会卷二论遁月时录文一](https://www.chenshupaipan.com/books/2/323.html)、[录文二](https://m.gushiwen.cn/guwen/bookv_16354.aspx)均检到由年干起月、日干起时的五组起干及其传统合数/生克解释。第二载体另有“是起月之法，不外起时之中矣”；保留转录异字，不视为两独立古本，未见目标原叶。

天问[14T旧原页记录](https://github.com/chinaneedM/ziwei-bazi-model/blob/4483208935d4ea5644b2addb58ebaa622e26bdf2/docs/research/TIANWEN-14T-CHUOGENG-ANMING-YUANHAI-HOUR-STEM-R1.md)1600喬山堂本06593 p3年上起月及日上起时，五组子时起干已读；此次复用档案，不称重新目验。[当前sexagenary.py](https://github.com/chinaneedM/ziwei-bazi-model/blob/4483208935d4ea5644b2addb58ebaa622e26bdf2/src/fortune_training/calendar_foundation/sexagenary.py)实读，five_rats_hour_pillar显式分开local_datetime和day_stem_source_date，日干乘2并加时支序号。六壬[两遁干契约](../docs/DUNGAN-DUAL-ALGORITHM-DATA-CONTRACT-R1.md)及[当前dungan.py](../daliuren/dungan.py)实读，旬遁与五子元遁独立输出，不把空亡支删去；五子元遁不是对实际占时柱的无条件主张。

梅花[相邻偶数双计数器旧研究](https://github.com/chinaneedM/meihua-yishu-research/blob/517f4e9b8d92b93d03992966a42117c25f4a50bc/docs/research/Q0029-Q0085-Q0088-ADJACENT-COUNTERS-SEXAGENARY-LIFTS-20261226.md)已证10/12双模逆式6g-5z、互素12×5投影25/36及六十循环与天干运算的区别，非本轮首创。[B844](https://github.com/chinaneedM/meihua-yishu-research/blob/517f4e9b8d92b93d03992966a42117c25f4a50bc/docs/batches/B844-CASTING-FULL-MONTH-DAY-ALIAS.md)、[B862](https://github.com/chinaneedM/meihua-yishu-research/blob/517f4e9b8d92b93d03992966a42117c25f4a50bc/docs/batches/B862-CROSS-CAST-TIME-RESIDUE-RECOVERY.md)已证梅花取数24同余及跨法时数可辨识条件；[梅花卷一](https://zh.wikisource.org/zh-hans/梅花易数/卷一)本轮实检卦八除、爻六除及年月日时起例。新工作是父/子柱嵌套逆解、旬遁反控制及共享计数的兼容条件；非另行发明旧CRT定理。

## 二、五鼠、五虎与五子元遁

所有序号零基；干g=n mod10、支z=n mod12，甲子n=0。设n为采用同一日干来源的日柱，h为子起0至亥11，Q=(12n+h) mod60；则Q mod10=(2g+h) mod10、Q mod12=h。这与五鼠遁及六壬五子元遁的支上配干相合。设y为年柱序号、m为寅起0至丑11的十二节月序号，P=(12y+m+2) mod60；则P mod10=(2(y mod10)+m+2) mod10、P mod12=(m+2) mod12。起点相差两位；720形式组均有P(y,m)=Q(y,m)+2 mod60。若比较同一字面的支（非同一子/寅起序号），寅至亥600/720对同柱，子丑120/720对不同（后者差12 mod60），不能不加区分而混用月时标签。

父支z与完整子柱q已知：先去相位a（时a=0、月a=2），t=(q-a) mod60，h=t mod12，r=floor(t/12)。父序号n=(25z+36r) mod60；因为t=12n+h mod60，r=n mod5，且12、5互素。独立穷举日/时和年/节月各720个父子输入，60个子柱各12原像；(父支,完整子柱)各720不同状态，正逆完全一致。仅时柱和日干时仍有6候选日柱（支的奇偶需相容）；公式只恢复干支标签，不恢复真实日期、出生地点或时刻。假设给定日柱与起时干所用日期相差前/后一日，各720个错误来源输入均不能恢复原日柱；但逆式仍产生一个合法的其他日柱，不可用形式合法性诊断真实错源。例日柱甲子、取次日干起丙子时，逆解为庚子。真实晚子时、日期日界、时制/时区/真太阳时及不同流派是否合用同日须分别取证。形式连续序号在每12子步跨到下一个父序号时+1，不表示实际日时长恒定、阳历年与月柱同步绝对历元、或农历闰月计数相同。

## 三、两种六壬遁干的反例

旬首支s=(z-g) mod12；给支x，k=(x-s) mod12，k<10时旬干为k，否则无旬干。五子元遁W=(2g+x) mod10。全60×12有限域，两者同干120、异干480、旬空120；600个定义旬干样本中同干1/5。每一固定支跨60日：同10、异40、空10。定义部分的干差(W-k) mod10只取0/2/4/6/8，各120；共享奇偶不代表天干相同。按日柱同干数0/2/4/6/8/10分布40/4/4/4/4/4；仅甲子、己巳、戊午、癸亥四日全部十个非空位置相同。不能将五子元遁补为旬干空位，也不据形式重叠选择实占吉凶。保留六壬契约里的术语、角色、原印反例及未决异法。

## 四、60与24：共同整数轴的反例

若且仅若两套余数由同一个整数t产生，联合坐标(t mod60,t mod24)的重复周期为lcm(60,24)=120；1440个直积标签恰120个相容（两余数模12相同），一个甲子标签对应两个mod24候选、一个mod24候选对应五个六十序号。t=0和60均甲子、mod6均0，但mod8分别0/4、mod24分别0/12。这已否定仅凭干支标签唯一推出同一整数的八余数。梅花真实年月日时取数是另一个由年支、月日和时支标签构成的和，不能默认为干支序号t；并且取法、日界、朔月/节月本身未统一。120仅是上述同整数的代数周期，不是120年、120日或120个时辰的跨术数自然机制，也不是两次起课/命盘可以互换的规则。与3035共用模运算语言而保留输入单位及语义边界。

## 五、验收与共享回流

独立JS [脚本](research/nested-sexagenary-counters-3036-r1.js)在本轮实际运行全部断言通过；Python另以60干支对查表、独立循环和集合验证关键正逆720+720、600同支、1440错源、旬遁分布及120兼容状态，全数通过。研究脚本不调用或改动两仓生产函数；不声称预测效验、古代直接师承或原叶重核。共同索引已增一项，其他三仓保留既有动态索引入口，无需重复保存；新增来源/原影登记0，未全库去重不创SRC/WIT，原A07工作包、NEXT、复读、189 OPEN/P0、第三书、预注册和软件冻结保持。当前提交的远端CI须另核。
