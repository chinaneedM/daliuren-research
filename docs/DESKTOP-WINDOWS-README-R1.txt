大六壬 · 确定性排盘 R1（Windows x64 研究测试版）

完整解压整个 Daliuren-R1 文件夹，再双击 Daliuren-R1.exe。
不要单独移动 EXE；_internal 目录是运行必需的资源。
无需自行安装 Python，不联网起课。首次运行须在正常 Windows 桌面环境。
手动入口可输入已知日柱、月将、占时；时间入口需显式选择时区、换日和换将规则。
内置节气表仅覆盖2024–2027年内有充分前后节气数据的时段。未裁候选不是已裁结论。
保存课盘使用新JSON文件，不覆盖旧文件。保留私人文件，不上传真实问占信息。
本版不包含自动断课或经验证的预测能力；无代码签名，非正式安装程序。
BUILD-MANIFEST.txt 记录构建提交与实际依赖版本，SHA256 校验值随 ZIP 产物提供。

运行环境：Windows 10/11 x64，系统已更新并具有适用的 Microsoft Visual C++ v14 x64 运行库。若缺少运行库，从微软官方地址单独安装：https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist
软件包不再随附 Microsoft 系统/运行库 DLL；无需安装 Python。
THIRD-PARTY 目录保存上游许可文本、已安装许可及国立天文台节气数据来源；NATIVE-INVENTORY.json 列出实际原生文件与校验值。
当前固定 CPython 3.11.9 是研究构建基准，仍须评估维护版本和目标机兼容性，非正式对外发行。
