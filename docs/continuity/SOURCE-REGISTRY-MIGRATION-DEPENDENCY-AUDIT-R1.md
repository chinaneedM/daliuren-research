# 来源台账迁移依赖审计及准入契约 R1

2026-12-20。固定基线 `d065b52e6b1ab9b6900f3e1e63a9cf62fe3c0081`，tree `73669b5e89c6265b9c8487a25beca14cf1bb9df0`。Actions run 50618455822 五个作业全部成功；foundation-records job 156190450734 的 DALIUREN-REGISTRY-LEGACY-REPLAY-R1、R2/R3、独立审计均 PASS。原台账 blob a997b9314bfe0b9aae2a69da7b402bf99e2cdad6；3415792 字节，SHA-256 960567ab7765a4ed9647cbcdb52adcfc3e3691d40fbcf7d58ac0c0ca2d863c2d，27 个分片，最大 131051 字节，662 来源/5595 见证，2965 工作路径、20 绑定、189 OPEN/P0=1。真实双语言回放只读通过，未发生正式迁移。

## 静态代码依赖

同一固定 tree，scripts/tests/.github/workflows 下 70 个、daliuren 下 34 个、study 下 99 个 py/mjs/js/yaml/yml/ps1/sh 文件，共 203 个；逐文件读取无失败。关键词 SOURCE-REGISTRY、external_witnesses、source_registry、registry_legacy、registry_path 大小写不敏感匹配，发现 5 个直接关联入口：

- scripts/verify_project_state.py：工作树校验读取及固定提交回执绑定；
- scripts/verify_recovery_receipts_r3.mjs：独立固定提交绑定核验；
- scripts/registry_legacy_replay.py：只读双运行时回放；
- tests/test_m05_closure.py：历史来源编号/规则引用校验；
- .github/workflows/verify-foundation.yml：CI 入口。

核心排盘目录未命中该静态检索。不排除动态构造路径、外部人工工具或历史文档的间接依赖。新增 registry_consumer_audit.py 按同一范围在固定提交扫描，排除自身，输出有界计数与异常预览；新增/缺失直接命中需要复审。已在本地临时 Git 仓验证已知清单、工作树隔离、新增命中、缺失命中、非精确 SHA 拒绝 5 项；实际新提交 CI 待验收。后续兼容实现新增消费者时须明确分类并同步更新清单，不通过改名绕过扫描。

## 人工写入与迁移门禁

已定向核查 README、来源政策、章程、完整 R1、R2 及共同研习方法；既有来源登记路径和学术义务不变。历史文档和未观测外部工具不能据此宣称全部审计。现阶段 SOURCE-REGISTRY-R1.json 仍为唯一权威旧格式。不得在兼容验收前改为 manifest、删除/覆盖原记录、改变编号和顺序，亦不建立第二套正式来源总账。任何人工编辑先核定最新 HEAD 和证据、保持旧记录与状态完整、按现有提交及验收流程处理；大型写入故障仍须记录，不绕过安全检查。

接入次序：先以独立代码提交建立旧/新兼容读取、工作树/固定提交隔离、双语言独立依赖集合与历史引用校验；在旧格式真实 CI 通过后，独立迁移提交（不混入新学术记录）须无损复原原始字节、SHA-256、逻辑顺序及记录数量。全部分片及增量从同一提交读取并按内容摘要验证，回执绑定实际读取对象；后续增量具备前驱摘要、勘误前后值及防回滚验证。迁移过程仍须使用合法传输路径，禁止规避权限与安全检查。兼容代码未完成、未迁移、未验证大型写入恢复。SESSION-2524、189 OPEN、第三书及软件冻结不变。本次为治理单元，不计学术研究成果。

## 工作树兼容接入第一阶段

基线 7622883af8f764b39a1dbb43425ac50ff9341a69，tree fb0668c35225c9f451b674be11ee92c93b815f0a，run50619402333 5/5 success；消费者回执203/5、未知0、缺失0，真实旧格式回放及R2/R3独立审计通过。新增 registry_compat.py，基础工作树校验及 M05 来源编号回归改为统一只读兼容入口。临时工作树合成记录9项本地通过，Windows无符号链接权限时两项明确跳过。候选 R2 manifest、原始快照、增量勘误均校验；工作树读取不作为固定提交回执，不能宣称抗并发污染。新增两个直接消费者并更新清单。固定HEAD回执及独立Node回放仍保持旧格式，不允许迁移；下一步接入两套固定提交读取及实际分片绑定、跨提交历史验证。原台账、研究状态、算法不变，正式迁移和大型写入恢复未验证；本提交CI待验收。
