---
type: github
status: processed
created: 2026-10-23
record_kind: knowledge_card
card_id: lcu-computer-use
subcategory: 开发与设计参考
graph_include: true
summary: LCU 将 ChatGPT 桌面应用提供的 Computer Use 运行时接入 Pi、Codex CLI、Claude Code 等 agent
  harness。README 当前将 Windows 11 x64 列为候选平台，实际兼容性仍须按项目验证记录确认。
key_points:
- LCU 复用本机 ChatGPT 桌面应用的 Computer Use 运行时，不需要 Codex 登录认证。
- README 列出 Pi、Codex CLI、Claude Code 适配器，并将部分其他集成标为实验性。
- README 表示 Windows 11 x64 仍是候选平台；Mac 和 Linux 另有系统及权限要求。
repositories:
- https://github.com/amontlabs/lcu
archive_manifests:
- storage/repositories/amontlabs/lcu/versions/99d0759a7610e38251037759a69fcdbef816a8c2/manifest.json
discovery_urls:
- https://github.com/amontlabs/lcu
---

# LCU：把 Computer Use 接入不同 Agent Harness

## Overview

LCU 是一个用于接入 ChatGPT 桌面应用原生 Computer Use 运行时的项目。它负责把该运行时连接到不同的 agent harness；本地仍须安装官方 ChatGPT 桌面应用，由应用提供运行时和操作说明。

本文依据归档 commit 的 README 整理。功能描述及平台状态均为仓库自述，不代表本机已安装或验收。

## Category

通用开发工具；关联 Codex、Agent 与桌面自动化。

## Source

- Repository: https://github.com/amontlabs/lcu
- Discovery URL: https://github.com/amontlabs/lcu
- Capture records: `tools/2026-10-20-123742.md`, `tools/2026-10-23-013819.md`
- Archived code: `storage/repositories/amontlabs/lcu/mirror.git`
- Captured commit: `99d0759a7610e38251037759a69fcdbef816a8c2`
- README: https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md
- Checked: 2026-10-23
- Access: 已访问

## Repository Description

README 自述 LCU 将 Codex Computer Use 运行时从 Codex 应用界面中解耦，供不同 harness 使用。官方 ChatGPT 桌面应用仍须在本机安装，它提供原始运行时与操作说明；LCU 本身处理安装设置及 harness 集成。README 强调不需要 Codex 身份认证。[归档 README](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L6-L18)

README 列出 Pi、Codex CLI 和 Claude Code 适配器；Oh My Pi、Hermes 和 DeepSeek Harness 等集成标为实验性。桌面窗口操作包括读取窗口、点击、输入和截图；启用 Chrome 扩展后可操作浏览器标签，并按站点请求批准。[归档 README](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L25-L29)

README 说明平台要求因系统不同：Linux 需要兼容 Ubuntu 24.04 的 glibc、活动 X11 桌面和 D-Bus；Apple Silicon macOS 需要为 ChatGPT 应用授权辅助功能和屏幕录制；Windows 11 x64 被列为候选平台，README 暂未将其列入已支持平台。安装指南推荐从对应版本归档下载并核对 SHA256。[归档 README](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L75-L93)

## Verified Facts

- 归档固定 commit 为 `99d0759a7610e38251037759a69fcdbef816a8c2`，本地 Git 镜像及 README 均已保存。
- 仓库 README 声明 LCU 使用 MIT 许可；OpenAI 桌面应用及其说明沿用各自条款。[归档 README](https://github.com/amontlabs/lcu/blob/99d0759a7610e38251037759a69fcdbef816a8c2/README.md#L120-L124)
- 两条 Inbox 记录指向同一个仓库，并已关联到本卡片及同一份代码归档。

## Analysis

LCU 的主要价值是复用桌面应用已有的 Computer Use 运行时，让多种 Agent 客户端调用桌面操作能力。部署前应先核对当前操作系统的支持状态和官方桌面应用要求；当前 README 将 Windows 11 x64 标为候选，因此不能仅凭项目可安装就推断 Windows 已完整支持。

## Unknowns and Limits

- 本项目环境中尚未安装或验收 LCU，本文不代表兼容性或功能测试结果。
- README 指向单独的验证状态文件，本文尚未逐项复核其全部适配器验证记录。
- 第三方 release 归档与随包依赖不包含在本地 Git 镜像中。

## Relation To My Research

- 可与桌面 Agent、浏览器自动化及 Codex CLI 工具链资料关联；目前没有找到适合补入的现有正式卡片。

## Research Value and Risks

对需要让本地 Agent 操作桌面或浏览器的人有参考价值。平台兼容和授权交互是实际部署前的主要核验点；尤其在 Windows 上，应等待项目验证状态更新后再将其视为可用方案。

## Next Action

- [ ] 如需部署，先检查所用 OS 与 harness 是否在当前支持矩阵中。
- [ ] 阅读归档版本的 installation 与 adapter 验证记录。
