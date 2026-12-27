# SESSION-2795｜D8 “酉加日”有没有同书先例，逐句对照十二卷

2026-12-27。承[上包](SESSION-2794-D8-DINGMAO-GUIYOU-INITIAL-SEAT-PARALLELS-R1.md)。main 基线 f6b50b57463e1aeb818511c33b0304b0d4ca0b75，tree bbc2aaf513110ac41413edec17fa2235873d27f1，push 52073478408。

2794 同头五项成功，327 tests，151 绑定、3263 工作路径，680 源、5910 见证。承[2791卷窗](SESSION-2791-D8-LICHENG-TWELVE-VOLUMES-AND-TITLE-EXCEPTIONS-R1.md)与2794。**《立成》能够明确写加本干。但这批定式里只有癸酉九写加日，且寄宫代入不通。** 这句话的“日”暂保留。

## 两个检查各自会漏掉什么

[脚本](research/licheng-overlays-2795-r1.py)先逐行划分局界。同一行跨题停在下一题起首。删指定标点和空白后只取连续的發用、一个十二支字、加、紧跟一字。得到657句分属657局。[定位表](data/licheng-overlays-2795-r1.json)只存卷内序号、行号、两字。给脚本附加2791同格式本地原录，可先核整卷摘要再复取定式。两种模式本次均实跑。未命中63局中54局为第一局。余下包括甲子七“申寅相加”、乙巳七已加亥、庚子八己加子、庚戌二干加未和戊寅十二另有辰加卯用。未对形近字自动归并，也不把63局记成无发用。

- 检查落处。先姑取句首支 X，计算其正下方地盘支。第一次直接对原字，645同，12异。不同的12处里有加支8、加本干2、加日1、加乘1。两个加本干按寄宫都通。其余异字不直接定讹。
- 检查首字。X 对[2779](research/first-fourth-2779-r1.py)读取的《经纬》卷二网络录表初传，649同、8异。两种检查只交甲戌三和辛丑七，共18处，逐处复看17个《集成》原图面上的发用句。己未四、八同面。新见证5911–15，其余沿用旧址。
- 两项都过也不保证与《立成》本身图合。与[2777影录](data/licheng-61-2777-r1.json)交54处，首字52合，己丑二图初残，丁卯三图亥酉未，句却丑加卯。18处仅是这两项筛出的复查对象，不是全书图文异同总数。

## 加干两例，一例恰好暴露先后问题

|局|印面与录字|依 X 反推|进一步检查|
|---|---|---|---|
|丁卯十一|[481/56](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/56) 酉加丁|酉临未|丁寄未，前文还说酉居日，图酉亥丑。|
|甲戌三|[481/74](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/74) 子加甲|子临寅|甲寄寅，但图午辰寅，正文初脱、中才、末寅，昼青夜蛇也指向午。|
|癸酉九|[481/72](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/72) 酉加日|酉临巳|癸寄丑，丑上巳，巳上酉。若把日当寄位，首支反成巳。|

甲戌三，四上子戌申午。子加甲可说明第一课的上下位置。甲木所生午火为脱，辰土为财，句中“用庚午三局”所指卷734行360又是午加申。即使把甲寄寅代准，也不能断定子发用。这是不能把“发用X加Y”一律直接写进三传数据的理由。

## 其余九句都留双值

|局|所见|给定首字应临|同卷或回指线索|
|---|---|---|---|
|丙寅七|[481/53](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/53) 寅加寅|申|返吟。甲子七写申寅相加，方向须另核。|
|丁卯五|[481/55](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/55) 未加卯|亥|末字浅，蓝格本平行句见上包。|
|甲戌十二|[481/76](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/76) 辰加寅|卯|所指甲子十一正是辰加寅。疑沿用前局象辞，未证抄移。|
|乙亥四|[481/77](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/77) 丑加乘用|辰|乘字不属支，所指乙丑四行387丑加辰。|
|壬午七|[481/97](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/97) 午加亥|子|所指丙子七行577午加子。|
|壬辰十一|[481/126](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/126) 申加未|午|所指乙丑十一行496申加午。|
|辛丑七|[482/23](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/23) 未加巳|丑|图字近己，本面续文夜白。上一面22只取到电子栏，未核图内初支。|
|癸卯十|[482/29](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/29) 酉加申|午|所指丁亥十行765是午加卯。暂不据回指补字。|
|己未四|[482/73](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/73) 亥加辰|寅|所指丙寅四行575亥加寅。|

“应临”严格指给定 X 与盘差的条件结果。己未四等别责局，不能由此推出首支一定在四课之内。

## 五处将对分辨句首和初传

将名按同一表复算，乙按天乙贵人试读、白为白虎。斜线两边是句首和对照支各自的昼夜，非两本优劣。

|日局|句首／对照支|两组昼夜|读图和下文|
|---|---|---|---|
|甲戌三|子／午|后虎／青蛇|文青蛇合午。|
|[丁丑七](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/83)|丑／亥|阴勾／贵朱|图初浅、中未末丑，先说丑加未，续又亥加巳，乙朱与后者合，官鬼发用也合亥。|
|[己卯二](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/88)|寅／丑|朱空／蛇虎|图丑子亥。寅加卯后有乘朱，另列昼蛇夜白合丑。同段两套主语不可混。|
|辛丑七|未／亥|蛇虎／青合|昼蛇夜白反合句首未，正文却及罡马、亥空，《经纬》表亥未辰，留待原图。|
|[己未八](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/73)|子／巳|贵勾／虎玄|下左图首浅、中戌末卯，解见丁巳，句末昼乙夜勾却合子。|

另三处首字差来自跨书比较。[壬辰八](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_481_(1700-1725).djvu/125)、[甲午七](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/3)、[乙卯六](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_482_(1700-1725).djvu/62)的句首与本书图相合，对《经纬》网络表分别寅对酉、寅对申、午对戌。这三处与上五例合为八，不把书际差别都归到本书内部。

## 续接

继续D8。先按见字回到井栏射和返吟，取丁丑七、辛丑七及其余无克返吟全组，核首支、取马、图中末和昼夜句是否换所指。同步对照己卯二、己未八的多主语及回指，补验不命中定式的九个非第一局。只读研究，结论要以图、文和算式分列。辛丑七482/22另寻可读影。蓝格本现见戊寅五至壬午一之间的己卯九与《经纬》原表继续待证。