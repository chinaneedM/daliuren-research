# SESSION-2097-XUNYUAN-H76-UNIFIED-REPLAY-AND-ANOMALY-RECHECK-R1

2026-12-13｜《寻原》H76逐键合并、第二位置代理实现与异常原影再核。

## 1. 合并与复算
固定基线 e2b0bad8dfcdc2c9d0b0ba60c1377ad9cd58178d，tree 73b7efc6ed19018393e3373c439e72c07e754b37。输入为2092 TSV 24、2094原会话表7、2095 TSV14、2096 TSV31及158本细标签；实际解析76行，76唯一键，与标签目标严格等集。各日印页/扫描索引（甲子零基182，60日连续）逐键交叉验证；2094七键由此前已记录扫描页和日序对应补入。统一表 study/data/xunyuan-1925-h76-unified-replay-2097-r1.tsv 保留逐键旧证据批次、原读、四课、贼克、比用后候选、位置平局、代理结果及本轮重见标记。旧批证据沿用，不冒充本轮全部原影复读。

第二实现仍为JS，独立于生产与上一批深度计算，用显式十二支旋转数组、五行分组、实际四课下神（首课用日干本体而非寄宫五行）、位置组稳定排序及两次天盘查表，不依赖原印三传选初传。实际执行结果位移与旧记录76/76同，位置代理76/76同；原印全传72/76，可辨初传75/75，疑字1、后传异常3。这里复验的是位置代理而非I/E深度计数，不称第二语言或原书所有规则独立验收。

复现核心（JS；key=日干日支干上；参数不含原读）：
```js
const B="子丑寅卯辰巳午未申酉戌亥", S="甲乙丙丁戊己庚辛壬癸", L="寅辰巳未巳未申戌亥丑";
const elem=x=>["甲乙寅卯","丙丁巳午","戊己辰戌丑未","庚辛申酉","壬癸亥子"].findIndex(g=>g.includes(x));
const beats=(x,y)=>(elem(x)+2)%5===elem(y);
function calc(k){const [s,r,u]=k;const l=L[S.indexOf(s)];const rotate=B+B;const at=rotate.indexOf(u,B.indexOf(l))-B.indexOf(l);const sky=rotate.slice(at,at+12);const up=x=>sky[B.indexOf(x)];const lessons=[[u,s,l],[up(u),u,u],[up(r),r,r],[up(up(r)),up(r),up(r)]];const low=lessons.filter(([t,b])=>beats(b,t));const high=lessons.filter(([t,b])=>beats(t,b));const g=[...new Map((low.length?low:high).map(x=>[x[0],x])).values()];const same=g.filter(x=>B.indexOf(x[0])%2===S.indexOf(s)%2);const pool=same.length?same:g;const rank=x=>["寅巳申亥","子卯午酉","丑辰未戌"].findIndex(g=>g.includes(x));const sorted=pool.slice().sort((a,b)=>rank(a[2])-rank(b[2]));const f=sorted[0]?.[0];return {d:at,chain:f?f+up(f)+up(up(f)):"",pool:pool.map(x=>x[0]+x[2]),tie:sorted.length>1&&rank(sorted[0][2])===rank(sorted[1][2]),lessons:lessons.map(x=>x[0]+x[1]),direction:low.length?"贼":"克",parity:same.length}}
```
戊辰子是唯一最高位置组平局：子坐巳、午坐亥均孟，稳定课序取子未寅与印同；I含起4/4、E排起3/2（2094记录）。该键不能证明仅凭孟优先唯一选初传，课序是有限代理的附加约定。H52非C键不增加前批23个判别键的证据量。不得把当前定向样本解释成预测准确率、全720域正确率或版本继承证明。

## 2. 原影异常实际复核
WIT2834 / SRC0014，1925文明书局本，国图362面扫描：https://upload.wikimedia.org/wikipedia/commons/3/32/NLC416-12jh005347-45346_%E5%85%AD%E5%A3%AC%E5%B0%8B%E5%8E%9F.pdf 。本轮实际截图188、212、227、193、233，另见192但不计异常目标。以第一课干上定位。
- 庚午午，印87上排次左，字形近壬/王，不能确认为午；后辰寅清楚。保留?辰寅；候选午辰寅。
- 甲午子，印111下排次右，戌申戌原印清楚；候选戌申午，末传异常。
- 己酉卯，印126左侧中下，巳酉丑原印清楚；候选巳丑酉，中末异常。
- 乙亥子，印92右上，未亥卯原印清楚；候选未卯亥，中末异常。
- 域外乙卯巳，印132左上，辰午巳原印清楚；候选辰巳午，另计不纳H76。
五处与旧档一致；均为同一影印见证重见，非新异本证据，不称终裁。校勘的字形轴与递传结构轴分离。

## 3. 门禁与后续
起始精确HEAD CI49108241402成功（未取逐作业日志），开放PR0；递归tree不截断，2467工作路径无缺、189 OPEN身份一致、P0 DLR-OPEN-0001。R1/R2及治理依赖已取，但初始调用输出未遵守R2限幅（全协议及状态长字段）；随后采用显式3000字符限幅。未完成回执双SHA与全部治理语义逐项复核，不能宣称完整恢复验收。无新增版本见证、没有第二语言或全域测试，不计新原影覆盖、预测效验、生产变更或问题关闭。统一数据及独立位置复算为一项关联成果，五异常重见为专项复核。下一步优先异本及真正可判别的课类，避免反复重看同版凑数；保留63/64、158刊记、1725经纬古刻、1810寻原与捷录、康熙指南、八专正文表冲突、探原720覆盖、循环716/715及候选719/718、11历史载体、189 OPEN、第三书门禁与软件冻结。
