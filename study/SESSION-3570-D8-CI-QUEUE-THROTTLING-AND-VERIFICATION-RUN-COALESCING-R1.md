# SESSION-3570｜CI队列拥塞审计与同分支验证运行合并 R1

2027-01-02 · D8 · 承 SESSION-3569。目标：识别GitHub Actions持续queued的运行是否源于重复push触发完整工作流，并在不改动研究/来源数据的情况下减少后续冗余运行。

## 一、队列观察（GitHub Actions API实际读取）

对仓库最近50条push workflow runs进行统计：
- queued：17
- in_progress：4
- completed/failure：29

4个in_progress运行的head分别为：
- 7ec0c5d3b722704f37b9520dae3f8d9bc23069ac（run 3219）
- ac61b07481086862c0b6bcf3508b0d533b2cdec7（run 3218）
- 8c6d4a6163caf447198830928a2e7133e086972d（run 3217）
- 540aaf0cbcbaaefbf5fdc4b322031d08cffbb6c8（run 3216）

其中已读取的两个运行中，foundation-records均已失败，Windows Runtime Parity仍在执行；桌面Windows、Windows打包、Linux窗口等作业已成功。其他多个push run仍排队。此为API观察快照，不代表整个仓库所有历史运行的精确总量。

## 二、根因范围判断

每次push都会触发verify-foundation.yml的完整多平台工作流。前几轮为修正proof/test而连续提交，产生多次相邻HEAD的重复验证；旧运行即使已被后续HEAD取代，也仍可能占用Runner队列。

这足以解释当前存在的重复验证负载，但不能据此断言GitHub服务整体故障或所有排队均由本仓库造成。平台Runner容量、其他仓库负载及调度优先级不可从当前可见API完整判定。

## 三、已实施的队列治理

修改.github/workflows/verify-foundation.yml，增加按workflow与ref分组的concurrency：
- group按workflow名称与Git ref组合；
- cancel-in-progress=true。

预期行为：同一分支只保留最新的活动验证运行；更新HEAD时，旧的同组运行被取消，最新HEAD重新执行完整工作流。不同分支/PR ref使用独立组，避免互相取消。

重要边界：该配置不会追溯取消在配置生效前已经创建、且未加入并发组的旧queued运行。本轮检查时旧队列仍存在。后续不再连续提交空变更；应等待旧队列自然收敛，并观察新配置下的运行是否只保留最新HEAD。

## 四、项目数据与验收边界

- 本轮只修改CI工作流配置；来源manifest、原始快照、268项delta、旧错误对象、新修正对象、proof文件、排盘代码及历史OPEN均未修改。
- proof-gated终端修复仍为待CI验收状态。尚未取得新的通过结果。
- 不把队列治理提交视为排盘/研究测试通过。
- 生产排盘算法继续冻结。

## 五、下一步 SESSION-3571

1. 检查新并发配置触发的最新run及旧run取消/排队状态。
2. 避免再推送仅为触发Actions的无意义提交。
3. 最新run实际启动后，优先读取foundation-records日志和proof-gated端到端测试结果。
4. 验证历史转换回执含historical_repair，且原始末端对象保留证明通过。
5. 继续检查Python/Node回放、R2/R3回执、确定性排盘及桌面作业。
6. 完整Actions通过后恢复《口鉴撮要歌》前十页结构细化与篇章级文献对照。

正式历史last_completed_work_unit仍为SESSION-2523；正式NEXT SESSION-2524；189 OPEN/P0=1；第三书、案例预注册、共同研习/独立复读及生产排盘软件冻结门禁不变。
