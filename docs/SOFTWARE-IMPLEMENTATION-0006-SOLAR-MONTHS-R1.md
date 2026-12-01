# SOFTWARE-0006 月建、月将与节气数据

2026-12-01。基线 `a8e8e6cd9f809cd89d5c0cb5d2af0f56ab92e1a7` 的 [Actions 46574913224](https://github.com/chinaneedM/daliuren-research/actions/runs/46574913224) 已通过。术式依据为《六壬金针》第 15–17、103–104 页既有核读档，见 C1 R009–010、SESSION-0020、0128、0468。

## 两个计算入口

- **月建**取十二节，立春起寅建，惊蛰起卯建，依次到小寒丑建。第 103–104 页核读支持以节分月。本版以交节时刻为具体实现口径，历表精度不足时保留前后一对候选。
- **月将**取十二中气，雨水亥将、春分戌将，随后依十二支倒行至大寒子将。默认按《六壬金针》所述交气当日换将，本版用起课地当地民用日期定这一日。交气时刻换将可显式选作对照，古籍流派归属仍待核。

`resolve_solar_months` 使用真实时刻及起课地时区。例：2026-02-18 14:30 UTC 在上海为当日 22:30，默认已用亥将。在东京为当日 23:30，仍用子将，即使日柱采用 23:00 换日也一样。活时则随课盘入口单独使用。同地同日 2026-03-20 09:00 上海，按当日法取戌将，按时刻对照仍为亥将，月建均为卯。

## 来源与覆盖

内置 `NAOJ_ECO_REKIYOU_2024_2027_JST_MINUTE_R1` 包含四年共 96 条节气，取日本国立天文台历计算室发布的中央标准时（UTC+9），转写为黄经与 UTC 分钟。依站点使用规定注明来源。[2024](https://eco.mtk.nao.ac.jp/koyomi/yoko/2024/rekiyou242.html) · [2025](https://eco.mtk.nao.ac.jp/koyomi/yoko/2025/rekiyou252.html) · [2026](https://eco.mtk.nao.ac.jp/koyomi/yoko/2026/rekiyou262.html) · [2027](https://eco.mtk.nao.ac.jp/koyomi/yoko/2027/rekiyou272.html) · [使用规定](https://eco.mtk.nao.ac.jp/koyomi/site/)

与台北市立天文科学教育馆公布的四年数值逐项对照，96 条换算到 UTC 的公布分钟全部相合。2024 年简易表网页提取把寒露黄经显示为 196°，按节气名称对照时刻相合，代码保留日本国立天文台及香港天文台均列出的 195°。[台北简易历象表](https://www-ws.gov.taipei/Download.ashx?icon=..pdf&n=MjAyMS0yMDMw57Ch5piT5puG6LGh6KGoLnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvNDM5L3JlbGZpbGUvNDc1NTcvNzk3MDY5OS8xMTUxOTk4MC1kMGExLTQ1NDctYTJlYS1iODZkNmFkMDZmZWEucGRm#page=7) · [2025](https://www-ws.gov.taipei/001/Upload/439/relfile/21703/3425086/6498f024-739c-4cbe-bf4f-72b025cd14f7.pdf#page=1) · [2026](https://www-ws.gov.taipei/001/Upload/439/relfile/21703/3425086/28f5213a-4834-4958-a452-81477e358e73.pdf#page=1) · [2027](https://www-ws.gov.taipei/001/Upload/439/relfile/21703/3425086/26a88cec-7828-4623-995c-ea7b402723cc.pdf#page=1) · [香港天文台节气定义](https://www.hko.gov.hk/en/gts/time/24solarterms.htm)

公布值的粒度为一分钟。程序以公布时刻前后各一分钟作为判定余量，范围是工程取法，用来保留先后不确定性。交气时刻口径下，落在余量内时两支并列。当日口径下，若余量跨过起课地的民用午夜，也会保留两支。前后窗口完整的日期才可查询，因此内置表完整覆盖 2025 和 2026 两个民用年，2024 年初及 2027 年末的部分日期缺少边界。可通过 `SolarTermTable` 提供外部连续数据及其时间余量，历史课例也可继续手工指定日柱、月将、占时。

## 验算与衔接

新增 11 项测试，遍历十二节、十二中气的映射，核对 96 个公布值，并验证跨年、时区分日、23:00 换日、活时、交接余量和资料缺口。明确一个月将时可用 `result.month_general.branch` 传给既有 `make_plate`，有两个候选时按 `result.month_general.candidates` 逐项复算。下一工作单元 SOFTWARE-0007 进入 M05，按原书规则实现合冲刑害与日禄的结构字段。
