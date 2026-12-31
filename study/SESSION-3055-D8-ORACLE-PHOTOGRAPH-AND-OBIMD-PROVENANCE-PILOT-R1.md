# SESSION-3055 D8｜甲骨照片与OBIMD著录号先导

2026-12-31。基线 ea2962a5d5c852ef18082031c6187b4c42af1620、tree 259d6cdaa532ce5bef57cfa9b91fca9a0fbcecb6，[CI 52956363512](https://github.com/chinaneedM/daliuren-research/actions/runs/52956363512) 五作业成功；实读foundation job163958245724日志839 tests、同头同树297绑定、3375工作路径、923来源/8120见证、249增量、189 OPEN/P0=1；原NEXT846行136695码点312425字节SHA256 c628feca00dded389c16ee4efa95c4e7222c3f0c496f83af6c553c19fae416f4。承3054字形门槛。实际取得图像视图与任务数据，不参考博主连线、不执行正式骨架或星图拟合。

## 一、实际图像访问

- [合37986照片元数据](https://commons.wikimedia.org/wiki/File:Heji_37986_Ganzhi_table.jpg) 列1410×2113、摄影Gary Lee Todd、Kanguole旋转裁切、CC0；[原拍摄图](https://commons.wikimedia.org/wiki/File:Shang_Ox_Scapula_Oracle_Bones_1.jpg) 列2018-11-10、6000×4000。实际在web打开[裁切照片](https://upload.wikimedia.org/wikipedia/commons/8/85/Heji_37986_Ganzhi_table.jpg)，可见六列刻辞（本轮视图为降采样，不能假定1410×2113原始字节已取得）。元数据将对象认作合37986，援高岛谦一2015 pp2–4；[人民画报2019条目](https://www.rmhb.com.cn/yxsj/zttp/201912/t20191212_800187500_3.html) 搜索文字亦将干支表对应合37986，直开失败。尚未核展品是否原件或复制件及馆藏号，未获高清原拓；容器下载照片失败，未伪造像素坐标、未把不同裁切作独立文物。
- [阅读顺序论文图1.1-3](https://d-nb.info/1322819513/34#page=25) 文字层明确H37986从上至下、从右至左；[2025论文第72页](https://jdn.ucas.ac.cn/public/uploads/files/685ba9d3286d6.pdf#page=5) 有拓片和摹本图题；两PDF直开/截图失败。根据3054六十对序及此阅读顺序生成120个逻辑位（列从右起1..6，每列20字），不是像素定位或逐字视觉辨识。
- [台湾大学CASE江柏毅2025](https://case.ntu.edu.tw/blog/?p=45394) 正文及注12–13，实际打开[图六](https://case.ntu.edu.tw/blog/wp-content/uploads/2025/05/%E5%9C%966-1-1024x538.jpg)，左合14294拓片、中同号大骨照片、右14295大龟板相关图（图注如此，正文醉73缀合包含合3814、13034、13485、14295、乙4872、乙5012）。不能将14295与醉73或各缀合号重复计为不同实物，也不从科普缩图得精细字形；南、西方神/风名的次序与释读有争议。合14294北方残缺与[李发2010复旦原文](https://www.fdgwz.org.cn/Web/Show/1334) 所列补字相容。实见图不等于每字可直接评分。
- [国博半张干支表](https://www.chnmuseum.cn/portals/0/web/zt/202012kxyjs/) 明确正面三列，不能与六列完整合37986简单合并；实物对应的合集号尚未核，网页链接未取目标图（仅logo），不宣布已获得第二件高清干支表。另[《古文字学纲要（修订）》检索文本](https://tdata.nongyekx.cn/) 提及《契》165完整六列及《后》下1.5另八行表、漏字；未目验原页，保留为检索线索，不计独立字样。

## 二、OBIMD的直接数据入口及边界

[Li et al., Scientific Data 13,681 (2026)](https://doi.org/10.1038/s41597-026-06967-0)及[PMC全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128845/) 数据记录和表2：公开描述10077图像、93652标注字符、21667缺失位，含原拓与重新绘制的对齐摹本、主/子标签、框、阅读顺序、缺失及疑字标记。现代参考字并非定论。实际查[HF目录](https://huggingface.co/datasets/KLOBIP/OBIMD/tree/main)（doi10.57967/hf/7828），列data.json 41.7MB、rubbing.zip 558MB、facsimile.zip 211MB、主字映射452kB；HF文件标CC BY 4.0，但[GitHub README](https://github.com/libang1991/OBIMD/blob/15580edb2d24ce4fa1dd2ca2864ed34602935840/README.md) 明列学术研究及商业许可限制，先保守仅研究、归属作者、引用固定链接，不复制原图或全库。未取得HF完整原注释、主字映射与图像；尝试主字JSON raw失败，网页预览不足以核目标UID。

实际解析固定[任务派生导出](https://github.com/libang1991/OBIMD/blob/15580edb2d24ce4fa1dd2ca2864ed34602935840/tasks/cluster_sentence/datasets/all_dataset.json) Git Blob c627b628ff304575fdd76aa6c6854e5707420f72，10075条图像、115295个位置；仅该任务视图，不等同论文10077与115319位置。差24位/2图像的具体原因未知；任务导出只含name,line,box,width,height，不完整保留SeatFont/Mark和全部历史、实物标识，不因有标签就当可靠字形。实际代码核对line与box长度：
{"images":10075,"uniqueNames":10075,"groups":21937,"positions":115295,"labeled":91438,"unlabeled":23857,"shapeMismatch":0}
目标合14294图像名h14294.jpg，宽1886高3272、四组26位，25个非空标签；以实际标注组从右到左的首框、上述李发释文的前三个方位辞及重复“方曰…风曰…”结构对齐，暂定：
- 東 | 0kg5dhdk4s | 1183,734,110,233 | PROVISIONAL_CONTEXT_ALIGNMENT
- 南 | qmsdu51da8 | 1009,720,145,200 | PROVISIONAL_CONTEXT_ALIGNMENT
- 西 | 9ypw4dceci | 820,700,139,198 | PROVISIONAL_CONTEXT_ALIGNMENT
- 北 | null | 565,910,147,281 | MISSING_OR_UNLABELED_DO_NOT_IMPUTE
北方首字null，不通过释文补出字形。主UID映射独立核查未完成，这三个标签只是该语境定位的候选；从同一任务导出计数（不同文件名不等于已去重实物）：
- 東 | 0kg5dhdk4s | 51标注位 | 50个图像名（除锚点49）
- 南 | qmsdu51da8 | 101标注位 | 91个图像名（除锚点90）
- 西 | 9ypw4dceci | 62标注位 | 58个图像名（除锚点57）
样本名、少量定位框存派生结果。未在这些候选图像上读字或验刻痕，不能按统计数声称得到同数量的独立、同义或可定向甲骨样本。按合编号检索指定37986–90、12870、36975、14294/95及3054部分候选，本任务导出仅命中h14294.jpg；不能据此断定完整数据没有它们。选择该来源是因原拓/摹本和上下文联结，后续先核主字映射及原图和同物异号；至少三件独立可审查样本每字、按实物分组留出，才准入确认性形态试验。

## 三、交付及停止条件

[实际运行JS](research/oracle-source-pilot-3055-r1.js)输入固定任务JSON，核全文件字段结构并计数，生成合37986逻辑字位和合14294候选索引；[派生结果](data/oracle-source-pilot-3055-r1.json)保存统计及少量索引，不复制整套第三方数据。照片视图非已落盘原图、像素标注与骨架均未完成；没有新星历、字形分数或史前定年。四方风为早期实际方位/风神语境证据，非星象造字证据。新图像视图3种对象呈现（合37986单照片、合14294同骨照片与拓片、合14295相关龟板），不报告独立样本数达标。下一步优先固定可读原图、权威字形/标签并独立去重；如仍不足，不无限检索、封存构形支线回历史历法。原NEXT、189 OPEN/P0、第三书、复读、软件冻结及预注册不动；共同基础索引更新，来源全库去重未做，不增正式SRC/WIT；新CI待单独验收。
