# SOFTWARE-0035 维护运行时并行候选与跨版本验证

2026-12-01。精确基线 0b0d0ff18530b6b359a51098ade3f229fdd71e7c [Actions 46602835709](https://github.com/chinaneedM/daliuren-research/actions/runs/46602835709) 四项成功，Ubuntu223/223、Windows适配9/9、Windows原子存储7/7、双平台Tk及冻结EXE自测通过；801工作路径完整，104 OPEN/1 CLOSED一致。G03原子存储基线通过，不保证任意存储设备突然断电或云盘。

官方[Python维护周期](https://devguide.python.org/versions/)标明3.14为bugfix阶段（计划支持至2030-10），3.11为security阶段；[3.14.10](https://www.python.org/downloads/release/python-31410/)有Windows x64安装包，[PyInstaller变更记录](https://pyinstaller.org/en/v6.22.3/CHANGES.html)支持3.14。自主选择固定3.14.10及6.22.3普通GIL版作为候选而非直接替换，不宣称最新版本；tzdata仍固定2025.2、节气表不变，避免混入历法变化。实际读取CPython v3.14.10 PCbuild/get_externals.bat，Tcl9.0.4、OpenSSL3.5.9、mpdecimal4.0.0、zlib-ng2.2.4、zstd1.5.7等版本与旧版不同；取得11份上游对应许可及来源blob。候选审计另收实际安装许可及原生清单，记录未经审核的DLL，不随包分发Microsoft DLL。新候选只在CI内部构建并解压运行，上传指纹/清单/自测证据，不上传候选EXE或ZIP；不得据技术烟测直接晋升，旧基准CI独立保留。候选文件夹的旧README仅供构建验证，不是新候选发布说明；若晋升须更新。第三方完整静态依赖、清单和许可证仍须后续审查。

新增Windows并行任务：3.11.9和3.14.10同一源码、同一时区及节气数据分别生成720抽象课盘、6个代表性文件（正常、未裁、交气、晚子、重叠时刻fold0/1）、5冻结课例全报告，共731 SHA256指纹。双向严格读取两边各6份完整课盘，逐字节一致才通过；每个运行时独立比较，保留候选全量回归和实际冻结EXE自测。不是全8640日柱×月将×占时的证明，也不是所有版本差异或预测准确率；具体记录失败再修复。新HEAD五项CI待核。

NEXT SOFTWARE-0036：核五项CI及候选731指纹、双向12份读入每边、全量测试和冻结EXE；失败优先修复；实际获取候选清单，核未审核原生文件与全部必要许可、维护版本及README，满足后晋升正式自用构建并核实际ZIP；不盲目改术理。G01/G04/G06仍待验收。104 OPEN/1 CLOSED，独立备份不变。
