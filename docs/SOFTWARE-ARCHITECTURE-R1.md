# 大六壬软件架构边界 R1

## 模块划分

- **时间与历法输入**：记录时区、日期时间、占时与月将确定方式；任何历法惯例差异显式注明。
- **确定性起课核心**：地盘、天盘、四课、三传、天将等，优先纯函数、明确前提及独立测试向量。
- **规则/流派层**：历史来源与规则版本绑定；不同流派分歧保留候选，不能只因软件方便就默认合并。
- **展示层**：十二支位置与盘面渲染与计算隔离，可在视觉上借鉴《天问》十二宫组件，但需证明语义一致的部分才复用。
- **断课辅助层**：类神、课体、理气与象意等分别展示判断依据、例外和来源，允许并列与冲突。
- **案例记录层**：起课条件、原始课盘、事前分析、后续反馈和匿名化数据相互区分。
- **史料层**：作者、作品、版本、藏本、数字对象、具体页证据和传承关系逐层登记。

## 跨学科独立性

《天问》维持其现有核心边界，当前不改动、不把四柱/紫微术理作为大六壬规则。将来如出现共享干支循环、布局、格式或时间工具，以独立测试和清晰接口为先；不做未经需求验证的大型共享框架。

## 当前能力

尚无起课或断课程序，只有项目文档与状态校验。文档检查成功不代表任何大六壬排盘功能通过测试。

## 2026-11-22 前向状态勘误：有限确定性模块已建立

上文“尚无起课或断课程序”记录的是项目早期状态，不再代表当前 main。远端已有 daliuren/foundation.py，仅实现固定地盘、月将加已选占时形成的天盘，以及基于日干寄宫和日支生成第一至第四课；tests/test_foundation.py 含8项单元测试，GitHub Actions 在本次核验HEAD对应运行通过。范围严格限于天地盘和四课，不包含历法/日干支计算、九宗门、三传、十二天将、六亲、遁干、断课解释或预测有效性验证。技术状态以 docs/PROJECT-CURRENT-STATE-R1.json 及实时远端代码为准；前段作为历史记录保留。

## 2026-12-01 SOFTWARE-0002
新增独立九宗门三传版本化模块，见 docs/SOFTWARE-IMPLEMENTATION-0002-TRANSMISSIONS-R1.md。精确HEAD CI须核，不等完整排盘；M03及以后按 docs/SOFTWARE-R1-BUILD-PLAN.md。旧能力描述为历史记录。

## 2026-12-01 SOFTWARE-0003
新增版本化天将与支六亲单映射，见 docs/SOFTWARE-IMPLEMENTATION-0003-GENERALS-RELATIVES-R1.md；CI待精确HEAD核验，非完整课盘。

## 2026-12-01 SOFTWARE-0004

已选日柱、月将、占时可通过 `daliuren.dungan.build_dungan_plate` 计算旬首、旬尾、旬遁、五子元遁和两空。天盘支、地盘本宫及两种空源均有独立字段，四课上神和三传可按天盘支查询同一宫位。断法适用条件与原书异文仍见对应研究档案。实现范围和测试见 [SOFTWARE-0004](SOFTWARE-IMPLEMENTATION-0004-DUNGAN-VOID-R1.md)。

## 2026-12-01 SOFTWARE-0005

`daliuren.chart_time.resolve_chart_time` 解析起课地民用时间，输出可核对的 UTC 时刻、日柱日期、日柱、钟表时支和选定占时支。历法层可用真实时刻计算节与中气，排盘层使用选定占时支。已知日柱、月将和占时的课例可直接输入既有排盘接口。[时间规则和基准](SOFTWARE-IMPLEMENTATION-0005-CIVIL-TIME-R1.md)

## 2026-12-01 SOFTWARE-0006

`daliuren.solar_months.resolve_solar_months` 从同一真实时刻解析月建与月将。输出保留规则、时区、历表来源和生效节气。交接有疑时返回两支及相应节气，下游可逐一代入课盘。默认历表为日本国立天文台 2024–2027 年分钟值，程序可另接有出处的连续节气序列。[月建、月将和数据覆盖](SOFTWARE-IMPLEMENTATION-0006-SOLAR-MONTHS-R1.md)

## 2026-12-01 SOFTWARE-0007

`daliuren.structure.build_chart_structure` 从已定日柱和天地盘提供四课关系比较、日禄的天盘地支与所临地宫。单对地支及指定范围内的三支集合各有计算入口，初中末及未裁条件传可沿原顺序定位。配对、集合与作用条件的依据见 [地支关系、盘位与日禄](SOFTWARE-IMPLEMENTATION-0007-STRUCTURE-R1.md)。

## 2026-12-01 SOFTWARE-0008

`daliuren.lifecycle.build_lifecycle` 在已定课盘结构上计算十二长生、日干旺位及两种来源明确的羊刃标记。十二长生随每个天盘支保留日干、日支和自临地宫的参照，土子胎另附候选。[规则来源与范围](SOFTWARE-IMPLEMENTATION-0008-LIFECYCLE-R1.md)

## 2026-12-01 SOFTWARE-0009

`daliuren.year_life.resolve_year_life` 将个人年柱、岁序、行年取法及其盘位连接到已定课盘。本支与上神可分别查课传出现位置。缺出生旬、年差或方向时按可知程度输出。[本命、行年与盘位](SOFTWARE-IMPLEMENTATION-0009-YEAR-LIFE-R1.md)

## 2026-12-01 SOFTWARE-0010

`daliuren.shensha.build_shensha` 组合四课结构与旬遁宫位，按日干、日支、旬遁分别定位五项标记。课传投影保留输入顺序及重复传位，别称与共用空态可逐项核查。[计算与证据](SOFTWARE-IMPLEMENTATION-0010-DAY-XUN-SHENSHA-R1.md)

## 2026-12-01 SOFTWARE-0011

`daliuren.calendar_markers` 对已选课盘或节气候选逐组计算岁月标记，显式保留年支未知、月破对冲与p246六破称法候选及同源空态。见 [SOFTWARE-0011](SOFTWARE-IMPLEMENTATION-0011-CALENDAR-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0012

`daliuren.month_qi` 计算指定月建的生气、死气及两支五行关系，数字表异文隔离记录，绝不与十二长生、普通生扶或疾病判断混用。见 [SOFTWARE-0012](SOFTWARE-IMPLEMENTATION-0012-MONTH-QI-R1.md)。

## 2026-12-01 SOFTWARE-0013

`daliuren.horses` 计算年、月、日支驿马和独立天马规则，记录各自来源、三合组和同宫标记；天马与月支马不合并，旬丁保持独立。见 [SOFTWARE-0013](SOFTWARE-IMPLEMENTATION-0013-HORSES-R1.md)。

## 2026-12-01 SOFTWARE-0014

`daliuren.du_markers` 按日干计算游都、鲁都，大全存验完整表与翠雨歌部分录文候选分立，疑字未知；与四时游神分离。见 [SOFTWARE-0014](SOFTWARE-IMPLEMENTATION-0014-DU-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0015

`daliuren.seasonal_markers` 保留月德天干本体、寄宫支及数字疑文；季煞天喜、游神两表独立候选；月季缺失及节气交接分立。见 [SOFTWARE-0015](SOFTWARE-IMPLEMENTATION-0015-SEASONAL-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0016

`daliuren.pardon_markers` 区分季煞天赦、指定旬遁匹配、实际干支日与两张皇恩月表；同用月季输入校验，缺值未知、末月录文隔离。见 [SOFTWARE-0016](SOFTWARE-IMPLEMENTATION-0016-PARDON-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0017

`daliuren.binding_markers` 计算悬索、长绳、丝麻、绞神、勾神，记录对冲父项、同宫命中与未知种类；绞神复用既有六破，不将古籍片段当完整异法。见 [SOFTWARE-0017](SOFTWARE-IMPLEMENTATION-0017-BINDING-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0018

`daliuren.annual_markers` 复用太岁岁破，保留大耗别名、丧门吊客病符及未裁反向假设，显式年支、缺值未知。见 [SOFTWARE-0018](SOFTWARE-IMPLEMENTATION-0018-ANNUAL-MARKERS-R1.md)。

## 2026-12-01 SOFTWARE-0019

`daliuren.strength` 计算五态与明示参照的盘位双向观察，整月土旺仅研究敏感性方案，p105列项不裁断课权重。见 [SOFTWARE-0019](SOFTWARE-IMPLEMENTATION-0019-STRENGTH-R1.md)。

## 2026-12-01 SOFTWARE-0020

`daliuren.course_features` 区分门法、来源限定名称、有序结构及条件投影；无预测权重，古名定义不全者保留。见 [SOFTWARE-0020](SOFTWARE-IMPLEMENTATION-0020-COURSE-FEATURES-R1.md)。

## 2026-12-01 SOFTWARE-0021

`daliuren.compound_features` 保留六种干支关系、四课有向边、天将本体、初传夹克/攒眉、旬首尾结构和条件分支。见 [SOFTWARE-0021](SOFTWARE-IMPLEMENTATION-0021-COMPOUND-FEATURES-R1.md)。

## 2026-12-01 SOFTWARE-0022

[M05范围清单](SOFTWARE-M05-SCOPE-R1.json) 记录15模块及候选、未裁、解释边界；跨模块一致性自动验收通过后进入M06，统一课盘仍待实现。

## 2026-12-01 SOFTWARE-0023

`daliuren.chart_record` 提供统一已选课盘记录及公开入口，固定宫位键、同源标记索引、未选候选组和原模块证据。[实现及边界](SOFTWARE-IMPLEMENTATION-0023-CHART-RECORD-R1.md)。

## 2026-12-01 SOFTWARE-0024

`daliuren.civil_record` 接显式民用时间规则及原始节气表，生成独立候选统一课盘、保留历表指纹和原始未过滤候选；不推年界。[实现](SOFTWARE-IMPLEMENTATION-0024-CIVIL-RECORD-R1.md)。

## 2026-12-01 SOFTWARE-0025

`daliuren.chart_file` 标准JSON完整快照，固定输入解码、摘要及全字段重算，拒绝未支持版本及覆盖既有文件。[实现](SOFTWARE-IMPLEMENTATION-0025-CHART-FILE-R1.md)。

## 2026-12-01 SOFTWARE-0026

`daliuren.case_replay` 按原题及独立假设逐字段复算，保留候选，`compare_records` 对同类快照输出路径差异。[实现](SOFTWARE-IMPLEMENTATION-0026-CASE-REPLAY-R1.md)。

## 2026-12-01 SOFTWARE-0027

`daliuren.chart_view` 为既有统一记录提供无GUI依赖的固定方盘及有序角色投影；M06限定范围验收门槛及性能脚本见 [收口](SOFTWARE-IMPLEMENTATION-0027-M06-CLOSURE-R1.md)。

## 2026-12-01 SOFTWARE-0028

`daliuren.desktop_model` 和 `daliuren.desktop` 提供无GUI规则适配与Tk窗口原型，复用既有统一记录与文件；[实际验收边界](SOFTWARE-IMPLEMENTATION-0028-DESKTOP-R1.md)。

## 2026-12-01 SOFTWARE-0029

桌面适配扩充年命和历法候选输入，原盘文件读回与再次起课分开，固定正方形布局，真实Tk烟测及截图CI待核。[范围](SOFTWARE-IMPLEMENTATION-0029-DESKTOP-WINDOW-R1.md)

## 2026-12-01 SOFTWARE-0030

Windows打包入口复用原Tk程序及烟测，携带节气与IANA时区数据，ZIP解压后实际EXE自测；截图所见裁切修复，待精确HEAD CI。[范围](SOFTWARE-IMPLEMENTATION-0030-WINDOWS-PACKAGE-R1.md)

## 2026-12-01 SOFTWARE-0031

用户确认工程底板优先，不提前美化。独立历表交换模块、桌面复算比较入口使用现有核心，不重复排盘规则；[范围](SOFTWARE-IMPLEMENTATION-0031-RESEARCH-TOOLS-R1.md)。

## 2026-12-01 SOFTWARE-0032

独立研究课例数据文件与桌面编辑入口分离，复用核心复算，原始观察不由计算结果自动填写。见[范围](SOFTWARE-IMPLEMENTATION-0032-CASE-FILE-R1.md)。

## 2026-12-01 SOFTWARE-0033

发布包审计与核心独立：固定实际构建版本、原生依赖清单、明确数据来源、拒绝未审DLL、不随包分发微软运行库；新包仍待CI及最终许可检查。见[范围](SOFTWARE-IMPLEMENTATION-0033-PACKAGE-AUDIT-R1.md)。

## 2026-12-01 SOFTWARE-0034

四类本地研究文件复用统一原子发布，不覆盖，不改变数据模型及术理计算。明确强杀残留、同步错误及文件系统限制；不替代备份。[范围](SOFTWARE-IMPLEMENTATION-0034-ATOMIC-STORAGE-R1.md)

## 2026-12-01 SOFTWARE-0035

运行时升级采用并行候选，逐字节排盘文件与候选报告指纹验证，不改变算法或历法。候选证据与正式构建分离。[范围](SOFTWARE-IMPLEMENTATION-0035-RUNTIME-PARITY-R1.md)

## 2026-12-01 SOFTWARE-0036

Tcl/Tk9真实Windows DLL名和额外依赖由CPython构建及官方二进制标签核实，候选审计修复与来源身份检查独立于排盘核心。[范围](SOFTWARE-IMPLEMENTATION-0036-TK9-CANDIDATE-FIX-R1.md)

## 2026-12-01 SOFTWARE-0037

候选Tcl/Tk9许可绑定实际官方二进制发行源与Git blob，不依赖旧安装路径；未知DLL及身份不符阻断，不改变排盘核心。[范围](SOFTWARE-IMPLEMENTATION-0037-TK9-LICENSE-BINDING-R1.md)

## 2026-12-01 SOFTWARE-0038

3.14维护运行时通过候选验证并切换自用构建；保留3.11兼容回归和五项CI，实际ZIP逐哈希、资源和冻结自测门槛不降级，不改变规则层。[范围](SOFTWARE-IMPLEMENTATION-0038-RUNTIME-PROMOTION-R1.md)

## 2026-12-01 SOFTWARE-0039

冻结限定范围R1自用工程基线（0038精确HEAD），未来新典籍规则采用证据与版本候选、严格回归，不破坏既有复算。见[最终验收](SOFTWARE-R1-FINAL-ACCEPTANCE-20261201.md)。
