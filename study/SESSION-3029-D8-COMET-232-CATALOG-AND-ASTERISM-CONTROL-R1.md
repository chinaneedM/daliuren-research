# SESSION-3029 D8｜太和六年星孛于翼：目录、历日与上将星歧义

2026-12-31。接3028与3019 A08。目标为有证据的历史观测定位，不生成缺资料的彗星轨道。

## 原文与近代目录

《三国志明帝纪》[录文](https://ctext.org/text.pl?if=gb&node=602047&remap=gb)（turn414159search0）、《宋书》卷23[录文](https://ctext.org/wiki.pl?chapter=183708&if=gb)（turn475025search0）、《晋书》卷13[录文](https://ctext.org/wiki.pl?chapter=495057&if=en&remap=gb)（turn351670search7）均载太和六年十一月丙寅星孛于翼、近太微上将；明帝纪还列同日金星昼见。史志后来附兵丧、楚分及吴蜀事应；不视为三个独立观测站。现有文本无精确时刻、彗星位置度数、尾长、运动方向、复见日期，不足以确定轨道。

[Williams 1871, Observations of Comets](https://upload.wikimedia.org/wikipedia/commons/b/b7/Observations_of_comets%2C_from_B.C._611_to_A.D._1640.pdf#page=64) 第20页No.90文字层（turn347030view1、turn627451search5）：作232 Dec 4，Shang Tseang=gamma Vir。目标零基63截图两次失败，零基64实际返回下一页第21页，未冒称看见目标图。Hasegawa 1980 [书目DOI](https://doi.org/10.1016/0083-6656(80)90005-7)，[第三方文字镜像](https://www.scribd.com/document/723209471/Catalogue-of-Ancient-and-Naked-eye-Comets) L447及L2214（turn347030view0）No.207改232 Dec 3，Crt，W90/H125，并明确纠正12/4。未取得该论文原页。Ho Peng Yoke 1962 [正式书目](https://doi.org/10.1016/0083-6656(62)90007-7) 页127–225；H125、p155来自目录引用及[二手转述](https://insasistemasolare.blogspot.com/2021/06/)，未核Ho目标正文，X/232 X1亦仅二手索引候选，不宣称MPC正式编号。目录之间的引用关系不等于独立目击。

独立JDN锚2451551甲子：232-12-03 JDN1806133丙寅，12-04丁卯；[现代比较历表](https://www.chengxua.com/lishi/ThreeKingdoms_calendars_chinese.html)魏十一月11/30癸亥朔，12/3为初四。该日期选择支持Hasegawa，不解释Williams历表误差来源，不擅改原书。

## 星官与宿区不等于一个点

[晋书卷11](https://www.ziyexing.com/files-5/jinshu/jinshu_011.htm)（turn414159search2）太微东、西蕃各有上将；[现代星官对应](https://ilyusha71.github.io/2014/chinese-asterism/taiweiyuan.htm)西上将sigma Leo、东上将alpha Com；[国家天文科学数据中心东上将](https://nadc.china-vo.org/astrodict/termdetails?id=1055)、[东上相gamma Vir](https://nadc.china-vo.org/astrodict/termdetails?id=3397)、[西上相delta Leo](https://nadc.china-vo.org/astrodict/termdetails?id=1054)。另2024年[历史彗星研究附录A](https://www.sciencedirect.com/science/article/pii/S0019103524002252)将SHANGJIANG写delta Leo，保留词表歧义，不把其他时代/案件星名直接代入232。翼宿距星alpha Crt与轸宿距星gamma Crv为[现代星名](https://nadc.china-vo.org/astrodict/termdetails?id=181)及[轸一](https://nadc.china-vo.org/astrodict/termdetails?id=1600)候选；尚未核曹魏具体星表。

以[IAU1976岁差公式](https://github.com/liberfa/erfa/blob/master/src/prec76.c)为近似模型，从现代ICRS/J2000星位线性自行至232年后作岁差旋转。输入来自[alpha Crt SIMBAD](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=Alpha+Crateris)、[gamma Crv](https://en.wikipedia.org/wiki/Gamma_Corvi)、[sigma Leo](https://en.wikipedia.org/wiki/Sigma_Leonis)、[alpha Com](https://en.wikipedia.org/wiki/Alpha_Comae_Berenices)、[gamma Vir](https://en.wikipedia.org/wiki/Gamma_Virginis)、[delta Leo](https://en.wikipedia.org/wiki/Delta_Leonis)。后五为公开汇录，未直接核各原始星表数据。使用恒星自行pmRA*cos(dec)，忽略径向运动、多星轨道及章动，不能用于角秒级考证。

实际运行3029脚本，假定翼宿为从翼距星至轸距星的赤经带（涵盖全部赤纬），而非翼宿二十二星实际连线。该历元计算边界143.663°–161.734°，宽18.071°。

|候选|当年赤经°|赤纬°|距该赤经带最小球面角距°|
|---|---:|---:|---:|
|sigma Leo 西上将|147.085|15.178|0|
|alpha Com 东上将|175.612|27.206|12.317|
|gamma Vir Williams对应、今东上相|168.137|8.331|6.334|
|delta Leo 附录另一对应、今西上相|144.020|29.569|0|

不计自行，两个出界候选最小距12.168、6.110°，另两候选仍为0。0仅指赤经投影在该带内，不是彗星距该星为0。若近的阈值预设5°，西上将几何相容，东上将与Williams gamma Vir不相容；delta Leo虽相容但现代星名不对应上将。若阈值超过12.317°则更多候选相容，故不以未知“近”字选定唯一星。尚未证明曹魏确用此距星、赤经边界及星名对应，未求彗星具体位置、光度或轨道。

本地4项标准库测试通过，初次极点精确零断言因浮点余弦残差3e-16失败，改为12位近似比较并全数重跑通过；算法不变。脚本SHA256 49fe9b40b064cd359a3e9e80977496b17a0ff6091faa68706287fc8999ddb3ca；测试SHA256 70168b71a7646badd45c71091de832ba0bc775161b8dd49fd168a57448208e85。此计算不预设天象应事成立。接3030同日金星。
