# 大六壬 · 共同研习、历史考据与软件构建

本仓库为**独立的长期大六壬工程**：由已学过大六壬的用户与助手共同重读、互相质疑和核验典籍与术理，把确认的起课规则逐步实现为可测试的软件，随后建立断课辅助、案例与历史传承研究。

## 已确认的工作方式

- 每门术数独立建库，不因未来融合而更改其他项目的规则。与[《天问》](https://github.com/chinaneedM/ziwei-bazi-model)可互相借鉴经过验证的通用代码，但当前不改其核心。
- 先整体框架、后深入细节；学术考据、现代解释、可重复的排盘规则、经验断课及案例反馈分开。
- 公开 GitHub、零付费优先；不向仓库公开上传无授权的现代书籍全文、校注、扫描件或个人占问信息。
- 用户现有实体书：北海闲人《六壬金针》、陈公献《大六壬指南》（华龄出版社版）。先寻找并核验合法在线文本和版本，尽量避免反复拍照。
- 历史研究覆盖典籍、版本、传承和规则变迁；相学、风水及其他术数均非当前开发范围。

## 工作入口

- [章程](docs/PROJECT-CHARTER-R1.md)
- [连续性协议](docs/PROJECT-CONTINUITY-PROTOCOL-R1.md)
- [当前状态](docs/PROJECT-CURRENT-STATE-R1.json)
- [研究路线](docs/RESEARCH-ROADMAP-R1.md)
- [架构约束](docs/SOFTWARE-ARCHITECTURE-R1.md)
- [来源登记](docs/SOURCE-REGISTRY-R1.json)
- [未决问题](docs/OPEN-QUESTIONS-R1.json)
- [版权与资料入库规范](docs/DIGITAL-SOURCE-POLICY-R1.md)
- [共同研习记录模板](study/SESSION-TEMPLATE-R1.md)

## 新对话续接

```text
继续《大六壬》项目。仓库 chinaneedM/daliuren-research。
按 docs/PROJECT-CONTINUITY-PROTOCOL-R1.md 启动，
以 GitHub 远端最新状态为唯一事实源，重新核验分支、HEAD/tree、最新提交、
Actions、当前状态和协议指定的工作文件，再推进最高优先级未决事项。
```

## 排盘软件 R1（2026-12-01 更新）

《六壬金针》共同研习已完成阶段验收，M01–M06 限定范围确定性核心及研究工具已通过基线测试，M07 限定范围工程验收通过。已实现天地盘、四课、九宗门三传、天将、六亲、旬遁与五子元遁、旬空落空、历法候选、明确范围内神煞/旺衰/课体、年命、课盘保存、历表与课例复算比较。保持异法候选和未知边界；不等同所有流派实现或预测验证。

源码运行：Python 3.11+（含 Tk），安装 `python -m pip install -r requirements-desktop.txt` 后运行 `python -m daliuren.desktop`。Windows x64 独立程序研究构建基准切换至 CPython 3.14.10；0038 已通过五项CI、实际ZIP独立复核、冻结EXE与跨运行时验证，见[最终验收及冻结代码基线](docs/SOFTWARE-R1-FINAL-ACCEPTANCE-20261201.md)。见[使用说明](docs/DESKTOP-WINDOWS-README-R1.txt)、[建设计划](docs/SOFTWARE-R1-BUILD-PLAN.md)、[验收矩阵](docs/SOFTWARE-R1-ACCEPTANCE-MATRIX.json)。目标物理机与公开发行尚未验收。
