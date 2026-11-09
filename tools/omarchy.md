---
type: github
status: processed
created: 2026-11-09
record_kind: knowledge_card
card_id: omarchy
graph_include: true
summary: Omarchy 是面向桌面与开发工作的 Linux 发行版；其固定版本提供多种 AI 编码代理的启动入口，但安装会改动目标磁盘并要求调整启动安全设置。
key_points:
- 固定版本手册说明可全盘安装或在未分配空间安装；全盘模式会清除目标磁盘，默认启用全盘加密。
- 安装前需在固件设置中关闭 Secure Boot 和/或 TPM；这会改变现有设备的安全配置。
- AI 手册列出 Claude Code、Codex、OpenCode 等启动器；多数 CLI 在首次启动时经 mise 安装，仍需各自账户认证。
repositories:
- https://github.com/omacom/omarchy
archive_manifests:
- storage/repositories/omacom/omarchy/versions/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manifest.json
discovery_urls:
- https://x.com/omarchy/status/2118216477623067099?a=eAA3tA-LLvrx4tCOcng&s=12
- https://github.com/omacom/omarchy
---

# Omarchy：面向桌面与开发工作的 Linux 发行版

## 项目要点

固定版本将 Omarchy 描述为 Linux 发行版，仓库 README 指向项目手册。手册说明安装器支持全盘安装与利用未分配空间的安装；默认启用全盘加密，全盘模式会清除所选磁盘。[安装手册（固定 commit）](https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manual/02-getting-started.md)

该版本手册列出 Claude Code、Codex、OpenCode、Qwen Code、Cursor CLI 等编码代理启动命令。除 Hermes 外，多数工具通过 mise 延迟安装，首次启动时安装；用户仍需按各工具要求认证。Omarchy 的默认代理可在设置中选择，部分启动快捷方式会以自动批准模式运行，使用前需理解各代理的权限行为。[AI 手册（固定 commit）](https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manual/17-ai.md)

Omarchy 4.5 官方发布说明还介绍了 Apple Silicon 安装支持、50 种界面语言和聚合多个代理订阅用量的面板；这些是项目方发布说明中的能力声明。[Omarchy 4.5 发布说明](https://omarchy.org/news/2026/11/omarchy-4-5/)

## 限制与安全

安装手册要求在 BIOS/UEFI 中关闭 Secure Boot 和/或 TPM。双启动安装使用未分配空间，手册还要求先在 Windows 中关闭 BitLocker。准备安装前应备份数据，并评估关闭这些安全功能对现有系统的影响。[安装手册（固定 commit）](https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manual/02-getting-started.md)

本次只检查了固定版本仓库文档和代码归档，未在设备上安装或验证硬件兼容性、代理安装流程或订阅面板。README 声明项目采用 MIT 许可；第三方代理、应用及其服务仍分别受各自许可和账户条款约束。

## 来源

- Repository: https://github.com/omacom/omarchy
- Discovery URL: https://x.com/omarchy/status/2118216477623067099?a=eAA3tA-LLvrx4tCOcng&s=12
- Capture record: `tools/2026-11-07-161734.md`
- Archived code: `storage/repositories/omacom/omarchy/mirror.git`
- Commit: `cbd0029fddcfcae0b73cf1c01a1c6031eae98f99`
- README: https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/README.md
- Archive manifest: `storage/repositories/omacom/omarchy/versions/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manifest.json`
- Checked: 2026-11-09; manifest reports a complete fixed-commit shallow archive with no submodules or LFS objects.

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id":"project:omacom/omarchy","label":"Omarchy","type":"project"},
    {"id":"capability:linux-desktop-distribution","label":"Linux 桌面发行版","type":"capability"},
    {"id":"capability:ai-coding-agent-launchers","label":"AI 编码代理启动入口","type":"capability"},
    {"id":"concept:mise-lazy-installation","label":"mise 延迟安装","type":"concept"}
  ],
  "edges": [
    {"source":"project:omacom/omarchy","target":"capability:linux-desktop-distribution","relation":"固定版本 README 将 Omarchy 描述为 Linux 发行版","status":"source_claim","evidence":"https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/README.md"},
    {"source":"project:omacom/omarchy","target":"capability:ai-coding-agent-launchers","relation":"固定版本 AI 手册列出多个编码代理的启动命令","status":"source_claim","evidence":"https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manual/17-ai.md"},
    {"source":"project:omacom/omarchy","target":"concept:mise-lazy-installation","relation":"手册说明多数 CLI 通过 mise 在首次启动时安装","status":"source_claim","evidence":"https://github.com/omacom/omarchy/blob/cbd0029fddcfcae0b73cf1c01a1c6031eae98f99/manual/17-ai.md"}
  ]
}
```
