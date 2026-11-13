---
type: github
status: processed
created: 2026-10-21
record_kind: knowledge_card
card_id: google-artemis
subcategory: 开发与设计参考
graph_include: true
summary: "Google ARTEMIS 可把自然语言指令转成 Android 设备上的测试与操作，并提供 Web 控制台、MCP、CLI 和 Python SDK。项目报告 AndroidWorld 完成率超过 99%，本机未运行或独立验证。"
key_points:
- "连接开启 USB 调试的真机或模拟器后，可执行跨应用操作并收集截图、Logcat 与回放记录。"
- "提供 Flash 与 Pro 两种配置，规划、执行速度和验证方式不同。"
- "快速启动要求 Android 设备/模拟器、Python 3.12+；Windows 使用 start.bat。"
- "主仓库许可为 Apache-2.0，third_party 下游代码另有许可。"
repositories:
- https://github.com/google/artemis
archive_manifests:
- storage/repositories/google/artemis/versions/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/manifest.json
discovery_urls:
- https://github.com/google/artemis
---

# Google ARTEMIS：Android 自然语言自动化与测试

## 项目要点

Google ARTEMIS 是面向 Android 应用测试与设备操作的自然语言自动化工具，能把测试指令转成界面动作，并从设备收集截图和日志。它同时提供 Web 控制台、MCP、CLI 和 Python SDK，适合人工试用、Agent 操作或接入测试框架；输入是连接的 Android 设备/模拟器与任务描述。

ARTEMIS 可通过无障碍节点、坐标和视觉定位操控 Android 界面，并提供 Web 测试控制台、MCP Server、命令行和 Python SDK。MCP 可让 AI IDE 连接设备执行测试、复现问题并收集 Logcat 与截图；SDK 可接入自动化框架或 CI/CD。快速开始要求连接已开启 USB 调试的 Android 设备或模拟器：Windows 运行 `start.bat`，其他平台运行 `start.sh`。启动脚本会配置 ADB、scrcpy、FFmpeg 与 Python/uv 依赖。

项目定义 Flash 与 Pro 两种执行配置：项目报告 Flash 通常每步约 3–5 秒，但不提供任务计划、安全检查和最终复核；Pro 引入计划、执行前检查与退出复核，单步更慢。首次任务会在手机上安装 Accessibility Helper 读取屏幕结构，项目要求可卸载、可切换 UIAutomator2，并称助手只在手机本地监听。部署前应理解其无障碍权限和设备操作范围。

## 判断

ARTEMIS 将设备控制、模型交互与测试诊断整合在一套工作流中，适合作为移动应用自动化和 Agent 连接真机的参考。真实设备操作具有影响性，使用前应在测试设备上确认待执行动作、MCP 连接范围和 Accessibility Helper 权限；README 的基准成绩不等同于用户环境中的成功率。

## 限制

- 未安装依赖、连接设备或运行示例；未验证各 IDE 的 MCP 配置和 Windows 环境兼容性。
- AndroidWorld 成绩、速度与性能指标来自项目报告，未独立测量。
- 第三方代码许可需逐项查看 `third_party/` 中的许可证和元数据。

## 相关项目

- 与 MCP 驱动的移动端自动化和软件测试相关；可结合 [my-ai-memory](../README.md) 的工具链记录继续比较，但未测试集成。

## 来源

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
