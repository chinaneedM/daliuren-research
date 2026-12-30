# SESSION-2948　乾隆年本浙鲁十二分差的复核

2026-12-30 · D8。续[2947](SESSION-2947-D8-APPARENT-TIME-AND-LONGITUDE-CONTROLS-R1.md)。基线 a66bff37570265a5f1bbc42e624a4a859f237dce，tree 7053f89ed7d09c690de4dad3d3ed026d71fffe19。[run 52678333218](https://github.com/chinaneedM/daliuren-research/actions/runs/52678333218) 五项成功，679 tests。R2/R3 同树269绑定，来源回放787项、7241见证。历史 NEXT 的 SHA256 保持 c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4。

[分格记录](data/provincial-terms-2948-r1.json) · [复算](research/provincial-terms-2948-r1.py) · [反例及单测](../tests/test_provincial_terms_2948.py)

## 可独立读出京师时刻的一本

乾隆二十九年甲申本的立春、雨水可作省际差，京师栏有遮挡。改取三十一年丙戌本 NCL-06351（索书号305.3 06351）。[第2幅](https://upload.wikimedia.org/wikipedia/commons/8/87/NCL-06351_大清乾隆三十一年歲次丙戌時憲書.pdf#page=2)左半都城顺天府五月、六月栏，[第3幅](https://upload.wikimedia.org/wikipedia/commons/8/87/NCL-06351_大清乾隆三十一年歲次丙戌時憲書.pdf#page=3)右半十月栏下段。[第4幅](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/87/NCL-06351_大清乾隆三十一年歲次丙戌時憲書.pdf/page4-500px-NCL-06351_大清乾隆三十一年歲次丙戌時憲書.pdf.jpg)左半查行头，自盛京起数第6至9格，[第5幅](https://upload.wikimedia.org/wikipedia/commons/8/87/NCL-06351_大清乾隆三十一年歲次丙戌時憲書.pdf#page=5)右半右起第2、3列，左半右起第3列。以各格实读刻分换算，初刻算第0刻，一刻15分。下列数字只作同日表内坐标。

|节气|顺天府|浙江|福建|江南|山东|
|---|---|---|---|---|---|
|夏至|20:32|20:47|20:44|20:41|20:35|
|小暑|14:11|14:26|14:23|14:20|14:14|
|小雪|13:54|14:09|14:06|14:03|13:57|
|三列分别减京|0|＋15|＋12|＋9|＋3|

小雪最有鉴别力。京师“未初三刻九分”，浙江“未正初刻九分”，山东“未初三刻十二分”。只减末尾的九与十二会错成−3分。跨过“初／正”的一刻也要算，实际为15＋9−12＝12分。**甲申二气与丙戌三气五次同差**。可排除只在甲申一列出现的偶然情况。两年沿用同一套常数仍可产生五个相同结果，不能按五次独立测量计。

## 两个不完整的对照

- 乾隆三十三年戊子 NCL-06352。[图3](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf/page3-500px-NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf.jpg)十月上段、[图4](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf/page4-500px-NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf.jpg)行头、[图5](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf/page5-500px-NCL-06352_大清乾隆三十三年歲次戊子時憲書.pdf.jpg)左半小雪。缩图候选分位为4、4、1、13、7。以京为零点，按15取余得0、0、12、9、3。京浙同余也容许差0或15，不能由此补全刻位。本组不计入前述五次。
- 乾隆四十三年戊戌天一阁330000-1705-0007860。[图1](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/17/Tianyige-330000-1705-0007860_大清乾隆四十三年歲次戊戌時憲書_清不著撰者撰_清乾隆刻本.pdf/page1-960px-Tianyige-330000-1705-0007860_大清乾隆四十三年歲次戊戌時憲書_清不著撰者撰_清乾隆刻本.pdf.jpg)正月雨水、[图6](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/17/Tianyige-330000-1705-0007860_大清乾隆四十三年歲次戊戌時憲書_清不著撰者撰_清乾隆刻本.pdf/page6-1280px-Tianyige-330000-1705-0007860_大清乾隆四十三年歲次戊戌時憲書_清不著撰者撰_清乾隆刻本.pdf.jpg)右叶雨水。这里第8行标江苏，第9行山东、安徽同格。福建、江苏、山东安徽均为戌初一刻，分位依次为12、9、3。即使京师、浙江两格的分位都不判，闽对苏＋3分、闽对合格＋9分已成立。只有假设未见数字的分位为零，才可从京师戌初一刻和浙江戌初二刻推出＋15分。此假设单列，不覆盖原记录。

## 复查与续接

上述三册各保留原行名。对读新材料时，江南与江苏只作待核映射，山东安徽不拆为两次观察。三十一年本足以直接分析京、浙、鲁三值。接[2949 官书角度与时差分列](SESSION-2949-D8-TONGKAO-LONGITUDE-AND-PRINTED-DELAY-R1.md)。未动月将、时支、日界及排盘实现。
