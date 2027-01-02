# SESSION-3572｜修复证明祖先校验与浅克隆边界修正 R1

2027-01-02 · D8 · 承 SESSION-3571。目标：继续审查proof-verified workspace loader在GitHub Actions真实checkout环境中的可执行性，修复祖先链证明所需Git对象缺失的风险。

## 一、发现第二个基础入口阻断条件

SESSION-3571已将verify_project_state.py接入load_workspace_verified。该函数在严格工作树回放遇到唯一允许的delta chain错误后，会：
- 读取当前HEAD中的repair proof；
- 完整load_pinned当前HEAD；
- 对anchor_head、introduced_by、downstream_append_by、broken_head执行Git祖先关系验证；
- 读取历史broken_head中的损坏manifest及末端对象；
- 验证修复后的对象保留和链头复算。

但Actions workflow原有actions/checkout@v4未设置fetch-depth，默认浅克隆只取最近一次提交。浅克隆未必包含上述历史提交对象；此时即使proof内容正确，git merge-base --is-ancestor也可能因历史对象不存在而失败。

因此，基础验证的完整执行前提不仅是接入proof-aware loader，还必须保证其依赖的Git祖先对象可用。此问题从代码静态路径可直接推导，尚未在最新run日志中实际观察到，因为最新基础作业尚未启动。

## 二、已实施修正

修改.github/workflows/verify-foundation.yml，仅调整foundation-records作业的首个checkout：
- actions/checkout@v4
- fetch-depth: 0

其余Windows、Linux、runtime parity作业仍使用各自默认checkout深度，因为它们不执行来源修复历史祖先验证。未修改任何Git历史、来源对象、proof或排盘代码。

此设置让基础验证作业取得完整Git历史，确保anchor → introduced_by → downstream_append_by → broken_head → current HEAD的祖先链检查有实际对象可读。

## 三、远端保存与运行状态

- checkout修正提交：731ac8f0184707c94de4d47f65699f133aedda89。
- workflow文件已读回，确认foundation-records首个checkout显式fetch-depth: 0。
- 新Actions run：53291015991，检查时状态queued；尚无运行结果。
- SESSION-3571的proof-aware workspace loader和proof端到端测试仍保留。
- 来源manifest仍为268项delta，chain_tip=78175fd722e9250433d1032805e33eb9ccaed54f91356046984bb9f1f80e3d8f；没有更改来源数据。

## 四、验收边界

本轮完成的是静态执行前提修正，不能等同于基础验证通过。仍须由Actions实跑证明：
1. full-history checkout成功；
2. Validate foundation通过；
3. proof-gated workspace repair测试通过；
4. Python/Node双运行时一致；
5. R2/R3回执与历史转换回执正确；
6. 其余来源索引、独立研究复算、排盘与桌面测试通过。

## 五、项目不变量

正式历史last_completed_work_unit仍为SESSION-2523；正式NEXT SESSION-2524；189 OPEN/P0=1；第三书门禁、案例预注册、共同研习/独立复读及生产排盘算法冻结均不变。SESSION-3563/3564古籍研究记录保留，不因基础设施治理被删除。

## 六、下一工作包 SESSION-3573

检查run 53291015991，优先读取foundation-records各步骤：
- full-history checkout；
- Validate foundation；
- registry consumer audit；
- dual-runtime pinned replay；
- exact-head R2/R3 receipt verification；
- R3 history transition（需输出historical_repair及原对象保留证明）。

若失败，按精确日志修复；不放宽previous_chain、不更改旧/新delta对象或来源行。基础门禁通过后继续验收档案/位置索引、Tanyuan独立复算、确定性排盘测试/基准和桌面作业。完整Actions通过后恢复《口鉴撮要歌》前十页结构细化及《口鉴撮要歌》《口鉴奥旨》《六壬口鉴》篇章级对照。
