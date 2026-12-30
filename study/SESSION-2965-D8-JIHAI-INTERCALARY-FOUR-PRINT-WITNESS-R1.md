# SESSION-2965　己亥闰四月，同页两件事相隔五天

2026-12-30 · D8　[四段复算](research/datong-calendar-2965-r1.py) · [单测](../tests/test_datong_calendar_2965.py) · [前篇丁酉](SESSION-2964-D8-DATONG-DINGYOU-TWO-PASSAGES-R1.md)

承 main 8f2bc5a0bb7229f9bd6501b6fe9b2006e3c2e203，tree 9e68c6285d2f524fb21727689685a73b0b85f2cd。[上批五项通过](https://github.com/chinaneedM/daliuren-research/actions/runs/52687845059)，718 tests，277项绑定与两套恢复回执相合。

**万历二十七年闰四月，十日戊子入实沈，十五日癸巳交芒种。** 在十一日到十四日，若依日躔取月将，已过入申的界，历面仍在“四月用”的一边。要分的是一个取用规定和一个入次时刻，不能从闰月月名另造第十三将。

## 先按藏件读

- 韩国国立古宫博物馆藏品编号 고궁3967。[馆藏页436600](https://www.gogung.go.kr/gogung/pgm/psgudMng/view.do?psgudSn=436600) L255–276 和[另一页437286](https://www.gogung.go.kr/gogung/pgm/psgudMng/view.do?cl=&gubunCd=&menuNo=800067&pageIndex=&pn=&psgudSn=437286&searchClCd=&searchCondition=&searchKeyword=) L265–285同编号、同尺寸、同年。前者说月页至十二，后者说十二月似缺，暂不作全册完整性判断。[Handmaker图注](https://www.handmk.com/news/articleView.html?idxno=46349) L70–72标来源为该馆，[照片原尺寸](https://cdn.handmk.com/news/photo/202612/46349_110672_326.jpg)右下实见馆号。此处读取馆方供图的报刊转载，不声称直接取到馆站高清下载。
- 照片左叶大题“閏四月小”。靠日栏一列为“十日戊子寅初二刻後日躔實沈之次”，接宜用时。右列为十五日癸巳未初交芒种，刻数暂读三，不以该字计分。后面说五月节，前作四月用、后作五月用。十五日首数为上下合排，另用初一己卯、初十戊子加五日得癸巳复查。旁列初二庚辰、初三辛巳可向前验初一。
- 中国国图149483[图3](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=3)卷首明见闰四月小、五月初一戊申夏至。[图9](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=9)闰四月下同一列稳读十日戊子寅初，其下横画与后文残，暂不定刻。[同号识典](https://www.shidianguji.com/zh/book/NGJ892411999031452149483/chapter/1lq8cijmqrwnj) L147在“寅初”后有二，开头却作肖。同号识别不可另计传本。韩国照片只能为对照，不能把国图缺文补为亲见。[另一号16917](https://www.shidianguji.com/book/NGJ89241199900551816917/chapter/1lmtk215zgtgq) L198芒种和四五月前后取用可辨，日干刻数不以识别定。
- 国图同册[图8](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=8)四月、[11](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=11)六月、[13](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=13)八月、[14](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=14)九月、[15](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=15)十月、[16](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999031452-149483_大明萬曆二十七年歲次己亥大統曆.pdf#page=16)十一月均核月首。图11可读十日丁亥未初一刻后，图13十五日卯前一字偏淡、酉正三刻，图16十四日己未。没有以模型补齐次名。图6、10未取到可读原影，丁酉两例的己亥对应格仍缺直接验证。

## 同日不同时，区别落在一行

1. 图3和月页结合。五月一日戊申对应等长日序1599-06-22。闰四月小，从五月一日退二十日是闰四月十日戊子，再进五日为十五癸巳。用年首各月大小亦可复查。格里历日号只作运算标签。戊子与癸巳先后相差五个日序，不能说整整120小时。
2. [明史卷35另一录文](https://daizhige.org/史藏/正史/明史/卷035.html) L174–196给申界毕六度八八零五。[邢氏卷43](https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷43) L270记春正后七十三日戊子寅初二入申。排印本[印734](https://www.shidianguji.com/zh/book/7720367395541352474/chapter/1mnpc1bm95cme)同见。前一批[2868](SESSION-2868-D8-DATONG-TABLES-AND-1599-PRINT-R1.md)指出申日率疑文，保留。一个正确刻名不能替其前后各中间数字担保。
3. 使用[2964](SESSION-2964-D8-DATONG-DINGYOU-TWO-PASSAGES-R1.md)同一组精确分数参数。夏至后用缩初的正序日行度，春正后同段日行度反排，秋正后对应冬段反排。各段在相邻夜半端点间均摊差值。春段长93日，入申在春正后第73日，日率取从0起第19项。正序和逆序都保持季首季尾总量不变。

|计算条件|入实沈|与同年照片相合程度|
|---|---|---|
|春段逆排|06-02 戊子 寅初二|日序、时支、初正、刻均合|
|春段改为正排|06-02 戊子 亥初三|只看日子也会合，时支已错|
|取恒中气小满|05-23 戊寅 辰正二|提早十个日序|
|取闰页芒种|06-07 癸巳 未初三|迟五个日序，另有节用意义|

逆排复算到恒气芒种相距约5.430日。交节是右列，入次是左列。该图在旧参数与邢氏刻名已知后取得，属于新增实物图证，不能称盲测或两地独立推历。既不能把此例换成现代太阳视黄经，也不能用一件历书替六壬所有流派择法。

## 复查与续接

脚本另以1524旧表与邢氏列数作回归。只查黄赤道率第4、5行，前十次在本冬年，十一、十二月丑子用下一冬年。对读《明史》两录，胃三度七四五六与尾三度〇一一五另见[《元史》卷54](https://zh.wikisource.org/zh-hans/元史/卷054) L909、923，未按另一电子本的胃三七、尾三一一五直算。下接[2966 从刻名反查宫界](SESSION-2966-D8-PRINTED-KE-INVERSE-PALACE-INTERVALS-R1.md)。
