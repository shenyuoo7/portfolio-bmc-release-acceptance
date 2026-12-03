# 服务器管理固件的 Redfish 接口回归

服务器管理控制器升级固件后，运维工具仍需识别同一台控制器、读取健康状态并找到重启入口。OpenBMC 社区的 Test Automation 提供面向 BMC 的 Redfish 等接口测试。本项目的验收器读取升级前后的两份 Manager 响应快照，在本地复核兼容性，并把异常定位到请求 URI 或具体字段。

## 从响应状态查到缺失能力

输入快照保存 `status`、`uri` 和 Redfish 资源 `body`。程序仅对 HTTP 200 响应检查资源，其他状态直接报告请求失败及状态码。成功响应中的 `Id`、`Model`、`FirmwareVersion` 和 `Status` 均须有值。`Id` 要与基线一致，`Status.Health` 要为 `OK`，`#Manager.Reset` 要有目标地址。固件版本允许更新，重启操作的入口通过已保存的响应核对。

内置基线为 `/redfish/v1/Managers/bmc`，控制器 ID 为 `bmc`。第一组只把固件版本由 `v1` 改为 `v2`，差异清单为空。第二组清空 `Actions`，报告字段 `#Manager.Reset`、原因为 `no_reset_action`。第三组模拟 HTTP 504，报告 `request_failed` 和上述 URI，便于区分端点不可达与资源能力缺失。

## 复现升级验收

在仓库根目录使用 Python 3.11 或更高版本运行。内置回归依次检查三个样例，终端只打印后两组异常。

```sh
python portfolio/redfish_acceptance.py
```

对已保存的响应，依次传入基线、候选 JSON 文件路径即可复核。有发现时退出码为 1，全部通过时为 0。
