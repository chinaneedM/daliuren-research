# SOFTWARE-0033 发布包审查与R1验收矩阵

2026-12-01。基线 9b0bd6ec760bfaaa0f54e9fd569c4f78f71e0467 [Actions 46600893477](https://github.com/chinaneedM/daliuren-research/actions/runs/46600893477) 四项全部通过，Ubuntu214/214、Windows9/9、双平台Tk及冻结EXE自测通过；783工作路径完整。下载实际artifact 15463931739，解开外层，内ZIP SHA256 a99c03c23b801d3ffe66e1e9ad92ba64e78cd79803526e4c914d7a4011caf29d 与随附摘要一致；1621项，包含Python3.11.9、Tcl/Tk、OpenSSL、tzdata及Microsoft UCRT/APISet/VCRUNTIME DLL，原包只有Tk和tzdata许可文件，不能宣称发布许可已完成。旧包仅为工程测试产物，不推荐对外分发。

核实官方来源：NAOJ历计算室站点[使用规定](https://eco.mtk.nao.ac.jp/koyomi/site/)允许其页面内容使用并建议署名/链接；本包仅96条公开节气时刻换算的事实数据，新增包内明确来源及变换说明，不推广到其他出版物。PyInstaller [6.16.0许可](https://pyinstaller.org/en/v6.16.0/license.html)明确生成包有许可例外，仍须遵守依赖许可；[Microsoft再分发规则](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files)和[UCRT部署](https://learn.microsoft.com/en-us/cpp/windows/universal-crt-deployment)显示Windows系统运行库不可仅凭打包器收集就推定再分发权限。Windows10/11自带UCRT，另需适用的官方VC v14 x64运行库。自主选择不附Microsoft DLL，README列官方安装入口，无需Python；由新CI验证改动后的真实解压EXE，尚未验证干净用户机。旧artifact不主动删除。

固定Windows打包Python3.11.9（上一实际构建版本，绑定上游notice；不是当前安全维护最优版本）。读取CPython v3.11.9 PCbuild/get_externals.bat，确认OpenSSL3.0.13、tcltk8.6.12.1、bzip2/1.0.8、xz/5.2.5、zlib/1.3.1依赖。保存九份对应上游许可/文档及精确blob来源，构建时补实际已安装Python、Tk、tzdata许可证、原生文件清单与SHA256；检查Tcl/OpenSSL运行时版本、必要资源、排除Microsoft DLL、阻断未知DLL。原生清单非完整嵌入依赖SBOM；CPython附带/静态库的全部许可与维护风险仍需终审，不声明法律认证、也不擅自选项目开源许可或公开发行。新增两项审计单测，实际新包CI未核。Windows自用目标不需要提前美化。

冻结 SOFTWARE-R1-ACCEPTANCE-MATRIX.json 七模块及六门槛，基线已通过不等新提交验收。重点剩余：原子保存与并发/损坏反例、运行时维护及干净目标机边界、包内许可/资源与新CI、最终范围签收。104 OPEN/1 CLOSED与状态集合一致；合法版本P0及独立私人备份不变。

NEXT SOFTWARE-0034：先核本提交四项CI，失败优先修复；实际下载并检查新ZIP没有Microsoft DLL且许可/清单/自测一致，之后处理保存崩溃安全及并发写入，评估Windows运行时维护版本升级风险，按矩阵终验。保持底层优先。
