# SESSION-2984　九月廿六、廿七的双列能否靠日干支分开

2026-12-30 · D8 · [上篇日局](SESSION-2983-D8-ERFAN-DAY-ROTATIONS-R1.md) · [日期表](SESSION-2979-D8-MOON-DAY-TABLE-R1.md) · [复算](research/erfan-2983-r1.py)

**可以用课局排除两个初传同时成立，却仍不能从这张表单独恢复一个月宿。** 九月午列25–27，酉列26–28。按日期后接日干支的读法，午、酉两单只有己卯共有。己卯四局与十局都不发午。所以仅加“某日干支”这一关还剩一个冲突，加上发用及所临才消去。这里没有假定任何一年的廿六或廿七真的轮到己卯。

## 两份日单不可相补

[雍正本图39](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/05/NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf/page39-960px-NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf.jpg)、[图40](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/05/NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf/page40-1280px-NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf.jpg)、[图41](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/05/NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf/page41-1280px-NLC892-411999021002-92813_欽定古今圖書集成_第3233冊.pdf.jpg)及四库卷七[图69](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cc/CADAL06054173_六壬大全·卷七.djvu/page69-500px-CADAL06054173_六壬大全·卷七.djvu.jpg)至[图73](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cc/CADAL06054173_六壬大全·卷七.djvu/page73-960px-CADAL06054173_六壬大全·卷七.djvu.jpg)，日期后午、酉、子、卯四项合列33个日名位置。逐组匹配，只在组内去除同日两局的重复。甲列照明写的加临并限辰临丑未，乙只撤后一限，丙保留辰临丑未并试对宫两向。分子均为原单中至少存在一个对应日局的项数，不计缺列的候选。

|组|列数|甲|乙|丙|丙仍多列|丙未列|
|---|---:|---:|---:|---:|---|---|
|午加酉|12|8|8|11|己卯|无|
|酉加午|8|8|8|8|无|无|
|子加卯酉|7|6|6|6|丙子|丙午|
|卯加酉|6|0|5|3|癸酉、乙酉、丁酉|无|
|共计|33|22|27|28|5|1|

午栏放宽后增丁丑、丁亥、己丑。庚子壬子已经在八名里，不能再算两名。子栏试换丙子为丙午能合前表和国图抄本，仍不改原日单。卯栏的戊子在卯加子成立。己酉、辛酉兼有十局与七局。另三日在卯加酉可用，但彼时辰临戌，正是返吟。七局卯发用尚有五个卯日也未列。把六日一概改标卯加子，或只去掉斗系条件，两者都不能解释全单。紧随的己酉例明说卯加子，须另验日期、月将与时。

## 卷736给出一个能直接查错的位置

中华书局影印《集成》481册[图88下栏左](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ad/Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu/page88-1920px-Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu.jpg)载己卯四局，[图89上栏右](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ad/Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu/page89-1920px-Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu.jpg)接发用子加卯。[图90上栏左及中栏右](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ad/Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu/page90-1920px-Gujin_Tushu_Jicheng%2C_Volume_481_(1700-1725).djvu.jpg)十局重审，发用酉加午。缩印页可核这两局。雍正本3238册卷736同位置未直接验到，故不混称为同一幅。

|日局|四课上神／下位，按一至四|取用|三传|
|---|---|---|---|
|己卯四|辰／己、丑／辰、子／卯、酉／子|弹射，子加卯|子酉午|
|己卯十|戌／己、丑／戌、午／卯、酉／午|惟第四课下贼上，酉加午|酉子卯|

十局第三课可以见到午，四局末传也见午。若只据“盘面有午”或“入了三传”，会平白多算一日。这个实例只能指出混淆发生的可能位置，不能证明成书时就是如此致误。还应比较抄本的月烦课例与附图，检验日期部分是否采用同一套起算。

## 复查与续接

父提交5234078ee8060abed8ab0b7e66a9f2a8d1d69d07，树3c24cb96f27a11b45e11defa15d6b28fead444f5，[运行52696344827](https://github.com/chinaneedM/daliuren-research/actions/runs/52696344827)五作业、757测试通过，R2/R3核283项绑定，来源840、见证7665。本批另验。接核A01458图45–49全月表、雨水起室与四个例图，另查《直指》丁卯十。历史NEXT、复读位置、189 OPEN含P0一项、第三书及软件冻结保持。
