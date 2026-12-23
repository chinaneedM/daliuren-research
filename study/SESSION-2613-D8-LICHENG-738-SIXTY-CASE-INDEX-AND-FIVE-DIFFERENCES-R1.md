# SESSION-2613 D8｜立成大全钤卷738六十局索引与五个异传交叉 R1

2026-12-23，同对话。基线 29e4c844b8166dfef62cc45af8e47bf4aa14e895，tree d1b063b88878888ca89d87353c7fcde2009e2c1f；run51346701600五项success，foundation-records job158631503596；R2/R3同头同树、69绑定、2965工作路径、189 OPEN/P0=1、独立审计PASS；NEXT全文摘要c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4，历史摘要4c3e2b73a50811cc69f8874e4696ef4eee2848d9cba933c87d8f4e6cf0a640e7。未本地全量门禁复算。

## 一、实际页级定位
本轮实际打开维基文库第481册数字116–129页及多处正文窗口，14页均返回电子转录，标未校对，未点图像。统一入口 https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/ 加页号。页与证据：116 turn576097view0/turn350180view0；117 turn576097view1/turn350180view1；118 turn849678view0/turn350180view2/turn576097view2；119 turn576097view3/turn350180view3；120 turn849678view1/turn576097view4/turn350180view4；121 turn576097view5/turn350180view5；122 turn849678view2/turn350180view6/turn576097view7；123 turn849678view3/turn797463view0；124 turn849678view5/turn797463view1；125 turn849678view6/turn797463view2；126 turn849678view7/turn797463view3；127 turn849678view8/turn797463view4；128 turn849678view10/turn797463view5/turn849678view11；129 turn620676view0。
以下每行按局号1–12列数字页:题签行号，系电子题签及图占位定位而非图中字形校定：
己丑：116:136、116:150、116:159、116:170、117:124、117:137、117:151、117:166、118:118、118:131、118:147、118:162
庚寅：118:177、119:122、119:135、119:147、119:158、120:117、120:128、120:140、120:153、120:167、121:123、121:138
辛卯：121:152、121:165、122:117、122:132、122:148、122:163、122:178、123:124、123:139、123:155、123:170、124:118
壬辰：124:131、124:147、124:160、124:176、125:124、125:139、125:148、125:159、126:118、126:131、126:147、126:162
癸巳：126:178、127:122、127:133、127:147、127:158、128:117、128:132、128:144、128:159、128:172、129:117、129:132
跨页7处：己丑4 116→117、庚寅1 118→119、庚寅10 120→121、辛卯7 122→123、壬辰4 124→125、癸巳1 126→127、癸巳10 128→129。117 L173己丑8有pic2848独立插图缺失提示，不等原始扫描页缺失。129 L132–141癸巳12结束正文，末未见发用句，保留疑缺而不擅补。累计沿前300为360/720，三旬各120局闭合。前轮乙酉8具体题签行仍待补，本轮未回查。实际JS校验 {"rows":60,"unique":60,"pages":14,"cross":7,"diff":5,"earthMatches":5,"observedMatches":4,"modelMatches":1}。

## 二、五个旧差异键与发用内证
实际读取2524-JINGWEI-JIASHEN-XUN-120-TEXT-AUDIT-R1.json，筛本卷五日旧录文/模型差异，恰5键。本轮实际发用文字定位：117 L135己丑5巳加酉；119 L169庚寅5戌加寅；122 L128辛卯3丑加卯；123 L151辛卯9未加卯；125 L170壬辰8寅加酉。按d=(1-n)mod12，先验证落地，再独立按U(x)=(x+d)mod12重建普通三传，结果 [{"day":"己丑","d":8,"initial":"巳","earth":"酉","earthMatches":true,"reconstructed":"巳丑酉","observed":"巳丑酉","model":"卯亥未","observedMatch":true,"modelMatch":false,"lessonMatch":true},{"day":"庚寅","d":8,"initial":"戌","earth":"寅","earthMatches":true,"reconstructed":"戌午寅","observed":"戌午寅","model":"子申辰","observedMatch":true,"modelMatch":false,"lessonMatch":false},{"day":"辛卯","d":10,"initial":"丑","earth":"卯","earthMatches":true,"reconstructed":"丑亥酉","observed":"丑亥酉","model":"亥酉未","observedMatch":true,"modelMatch":false,"lessonMatch":true},{"day":"辛卯","d":4,"initial":"未","earth":"卯","earthMatches":true,"reconstructed":"未亥卯","observed":"未亥卯","model":"亥卯未","observedMatch":true,"modelMatch":false,"lessonMatch":true},{"day":"壬辰","d":5,"initial":"寅","earth":"酉","earthMatches":true,"reconstructed":"寅未子","observed":"酉寅未","model":"寅未子","observedMatch":false,"modelMatch":true,"lessonMatch":false}]。5/5落地相符，前4与经纬录文一致，壬辰8与旧模型一致。前4属于既有24涉害异取域；庚寅8位移键旧四课另有异常，不因三传旁证消除四课疑字。壬辰d5是2587旧残余9中普通初传越出最终候选键，现得另一汇编明确发用支持寅；经纬录文酉寅未虽自成递推，但与该正文不同，仍须原叶核录和决策法。此为文本初传及计算交叉，不是直接读取全三传图，不认两书为独立谱系，不裁原刊错误。

## 三、其他内证与疑字
庚寅1在119 L116–118正文依序述申初、寅中、巳末，旧经纬两列均申寅巳，支持伏吟自刑/刑传研究的既有数据，但不重新计入普通递推。己丑7在117 L151–162明确题井栏射且亥加巳发用，旧两列亥未丑，按专法而非普通递推。癸巳1在127 L116文字二丑、中二戊、末二未，旧两列丑戌未；戊/戌校读候选，须图证，不声称已核原字。116 L159己丑3下接题签巳己，117 L124己丑5题签卯巳而图文卯己，按己寄未d8干上卯，保留原录与规范候选。121 L159辛卯1正文支克干上戊，图文戌辛，戊/戌待核。以上均电子转录层。
## 四、边界
新实际原图0、新正式来源/见证0（未全库去重）；60局页级题签、7跨页、5异传交叉（4录文1模型）。未验生产算法、未裁权威规则或古籍原刻字形。下一步卷739甲午至戊戌60局，进入第482册数字2–15页；保留全部原图疑字及D8原始义务、权威状态/NEXT、189 OPEN/P0、第三书、案例预注册和软件冻结。