---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: google-artemis
subcategory: 开发与设计参考
graph_include: true
summary: Google ARTEMIS 将自然语言转成 Android 设备上的测试和操作流程，并提供 Web 控制台、MCP、CLI 与 Python SDK。README
  报告 AndroidWorld 99%+ 完成率；该数字为项目自述，本次未运行或独立验证。
key_points:
- 可连接 USB 调试的真机或模拟器，通过自然语言执行跨应用操作并收集截图、Logcat 与执行回放。
- 提供 Flash 与 Pro 两种配置；README 描述其速度、规划和验证能力有差异。
- 快速启动要求 Android 设备/模拟器；README 标明 Python 3.12+，Windows 使用 start.bat。
- 项目许可为 Apache-2.0，third_party 下游代码另有许可。
repositories:
- https://github.com/google/artemis
archive_manifests:
- storage/repositories/google/artemis/versions/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/manifest.json
discovery_urls:
- https://github.com/google/artemis
---

# Google ARTEMIS：Android 自然语言自动化与测试

## Overview

ARTEMIS 是 Google 的 Android 自动化项目。固定版本 README 描述它把自然语言请求转成真机或模拟器上的操作，可用于跨应用任务、移动端测试、探索与稳定性检查，并回传执行轨迹和诊断信息。本次未连接设备或运行项目，能力与基准结果均按 README 自述记录。

## Category

通用开发工具 / 开发与设计参考

## Source

- Repository: https://github.com/google/artemis
- Discovery URL: https://github.com/google/artemis
- Capture record: `tools/2026-10-21-200223.md`
- Archived code: `storage/repositories/google/artemis/mirror.git`
- Captured commit: `351ca8422f7b5b54e80a9c1ce03a222e02415b6b`
- README: https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md
- License: https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/LICENSE
- Archive manifest: `storage/repositories/google/artemis/versions/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/manifest.json`
- Checked: 2026-10-24; manifest reports complete with no warnings or submodules. The 34,363,143-byte mirror is below the 100,000,000-byte threshold and retains Git history.
- Access: fixed-commit README and code are locally archived; no device execution was performed.

## Repository Description

README 自述 ARTEMIS 可通过可访问性节点、坐标和视觉定位操控 Android 界面，并提供 Web 可视化测试控制台、MCP Server、命令行和 Python SDK。MCP 可让 AI IDE 连接设备执行测试、复现问题并收集 Logcat 与截图；SDK 可用于现有自动化框架或 CI/CD。Quick Start 要求连接开启 USB 调试的 Android 设备或模拟器，Windows 流程运行 `start.bat`，其他平台使用 `start.sh`；启动脚本会设置 ADB、scrcpy、FFmpeg 与 Python/uv 依赖。

项目定义 Flash 与 Pro 两种执行配置：README 报告 Flash 通常每步约 3–5 秒，但不提供任务计划、安全检查和最终复核；Pro 引入计划、执行前检查与退出复核，单步更慢。首次任务会在手机上安装 Accessibility Helper 读取屏幕结构，README 说明可卸载、可切换 UIAutomator2，并称助手只在手机本地监听。部署前应理解其无障碍权限和设备操作范围。

README 报告 ARTEMIS 在 AndroidWorld 的 100 多项多步任务上达到 99%+ 完成率，并声明项目为 Apache-2.0；第三方代码按各自目录中的许可处理。基准、速度和功能信息均为项目自述。

## Verified Facts

- 固定归档 commit 为 `351ca8422f7b5b54e80a9c1ce03a222e02415b6b`。源码镜像 34,363,143 字节，保留 Git 历史；manifest 为 `complete: true`、无警告、无子模块。
- README 标明 Python 3.12+，并提供 Windows `start.bat`、macOS/Linux `start.sh` 的启动说明。
- 固定版本 README 声明项目采用 Apache License 2.0，并将 `third_party/` 中代码的许可和元数据分开保存。
- 99%+ AndroidWorld 完成率、每步用时和所列支持能力没有在本机独立复现；本次未连接 Android 设备。

## Analysis

ARTEMIS 将设备控制、模型交互与测试诊断整合在一套工作流中，适合作为移动应用自动化和 Agent 连接真机的参考。真实设备操作具有影响性，使用前应在测试设备上确认待执行动作、MCP 连接范围和 Accessibility Helper 权限；README 的基准成绩不等同于用户环境中的成功率。

## Unknowns and Limits

- 未安装依赖、连接设备或运行示例；未验证各 IDE 的 MCP 配置和 Windows 环境兼容性。
- AndroidWorld 成绩、速度与性能指标均为 README 报告，未独立测量。
- 第三方代码许可需逐项查看 `third_party/` 中的许可证和元数据。

## Relation To My Research

- 与 MCP 驱动的移动端自动化和软件测试相关；可结合 [my-ai-memory](../README.md) 的工具链记录继续比较，但未测试集成。

## Research Value and Risks

提供 Web、MCP、CLI、Python SDK 多种入口，便于对照移动端 Agent 和自动化测试的架构。真机自动化涉及系统设置、应用数据和账号操作，应使用专用测试设备与测试账号。

## Next Action

- [ ] 如需试用，先按固定 README 在模拟器或专用测试设备上启动，并审查 MCP 工具与无障碍权限。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:google/artemis", "label": "Google ARTEMIS", "type": "project"},
    {"id": "platform:android", "label": "Android 真机与模拟器", "type": "platform"},
    {"id": "protocol:mcp", "label": "Model Context Protocol", "type": "protocol"},
    {"id": "interface:python-sdk", "label": "Python SDK", "type": "interface"},
    {"id": "benchmark:androidworld", "label": "AndroidWorld", "type": "benchmark"},
    {"id": "license:apache-2.0", "label": "Apache License 2.0", "type": "license"}
  ],
  "edges": [
    {"source": "project:google/artemis", "target": "platform:android", "relation": "README 描述 Android 设备自动化", "status": "source_claim", "evidence": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"},
    {"source": "project:google/artemis", "target": "protocol:mcp", "relation": "README 描述 MCP 设备控制与诊断入口", "status": "source_claim", "evidence": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"},
    {"source": "project:google/artemis", "target": "interface:python-sdk", "relation": "README 提供 Python SDK", "status": "source_claim", "evidence": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"},
    {"source": "project:google/artemis", "target": "benchmark:androidworld", "relation": "README 报告 99% 以上任务完成率", "status": "source_claim", "evidence": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"},
    {"source": "project:google/artemis", "target": "license:apache-2.0", "relation": "README 声明项目许可", "status": "source_claim", "evidence": "https://github.com/google/artemis/blob/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/README.md"}
  ]
}
```
