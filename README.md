# 服务器管理固件 Redfish 接口回归验收系统

面向服务器管理固件升级验收，读取升级前后的 Redfish 管理接口快照，核对设备身份、健康状态和重启能力。测试人员可按报告中的接口路径或字段定位兼容性变化。

## 比对固件升级前后的 Redfish 响应

运行环境为 Python 3.11 或更高版本。

```sh
python portfolio/redfish_acceptance.py
```

回放 3 组模拟快照，版本由 v1 升到 v2 且能力完整时通过。移除重启入口后定位到 Manager.Reset，模拟网关超时则报告 504 和失败的管理接口路径。

## 实现与文档

- [查看核心源码 · redfish_acceptance.py](portfolio/redfish_acceptance.py)
- [OpenBMC Test Automation 业务实现](redfish/managers/test_bmc_logservices.robot)
- [接口、输入格式与示例](portfolio/README.md)

## 开源组件与许可

OpenBMC Test Automation 提供BMC 管理接口自动化测试。 [OpenBMC Test Automation 固定版本](https://github.com/openbmc/openbmc-test-automation/tree/1acd70ae3232ed99a55b11779db5b12707370621) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
