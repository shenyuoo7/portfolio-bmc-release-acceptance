# 服务器管理固件 Redfish 接口回归验收系统

面向服务器管理固件升级验收，读取升级前后的 Redfish 管理接口快照，核对设备身份、健康状态和重启能力。测试人员可按报告中的接口路径或字段定位兼容性变化。

**[查看核心源码 · `redfish_acceptance.py`](portfolio/redfish_acceptance.py)**

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python portfolio/redfish_acceptance.py
```

## 验证范围

回放 3 组模拟快照，版本由 v1 升到 v2 且能力完整时通过。移除重启入口后定位到 Manager.Reset，模拟网关超时则报告 504 和失败的管理接口路径。

[输入格式、接口说明与更多用法](portfolio/README.md)

## 接口与来源

本仓库包含 openbmc-test-automation 工程快照，本页介绍的实现位于 `portfolio/`。[原工程说明](README.upstream.md) · [来源与对应版本](portfolio/UPSTREAM.md)
