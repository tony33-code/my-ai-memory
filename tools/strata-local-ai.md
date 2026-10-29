---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: strata-local-ai
subcategory: 本地 AI 工具
graph_include: true
summary: Strata 是一个本地 AI 桌面应用和终端工具。固定版本中文 README 自述可在个人电脑上聊天、写代码和处理图片，列出 NVIDIA、AMD、Intel
  与 Apple Silicon 等设备支持，并提供 Windows、Linux、macOS 安装方式。大仓库按规则只保留固定 commit 浅快照。
key_points:
- 固定归档 commit 为 46c152a1310f77cd2f0ce2c7cd213962df14fe83，manifest 确认代码树完整，Git 历史已按大仓库规则移除。
- README 将项目描述为个人电脑上的本地 AI 桌面应用与终端工具，并列出多种显卡与芯片平台。
- README 硬件兼容与模型性能均为项目自述；本次没有安装或运行。
- 固定版本 README 标注 MIT 许可，并说明首次启动会下载适配显卡的引擎和模型。
repositories:
- https://github.com/niko1221/strata
archive_manifests:
- storage/repositories/niko1221/strata/versions/46c152a1310f77cd2f0ce2c7cd213962df14fe83/manifest.json
discovery_urls:
- https://github.com/Niko1221/Strata
---

# Strata：本地 AI 桌面与终端工具

## Overview

固定 commit 的简体中文 README 将 Strata 描述为可在个人电脑上运行的 AI 软件，提供桌面应用和终端入口，用于本地聊天、编程和图片处理。它支持用户选择模型，也可通过兼容 OpenAI 或 Anthropic 的 API 连接其他工具。本次只归档并阅读 README 和对应提交，没有安装软件或验证平台支持。

## Category

本地 AI 应用与模型运行工具

## Source

- Repository: https://github.com/niko1221/strata
- Discovery URL: https://github.com/Niko1221/Strata
- Capture record: `tools/2026-10-28-235936.md`
- Archived code: `storage/repositories/niko1221/strata/mirror.git`
- Captured commit: `46c152a1310f77cd2f0ce2c7cd213962df14fe83`
- Chinese README: https://github.com/Niko1221/Strata/blob/46c152a1310f77cd2f0ce2c7cd213962df14fe83/README.zh-CN.md
- English README: https://github.com/Niko1221/Strata/blob/46c152a1310f77cd2f0ce2c7cd213962df14fe83/README.md
- License: https://github.com/Niko1221/Strata/blob/46c152a1310f77cd2f0ce2c7cd213962df14fe83/LICENSE
- Archive manifest: `storage/repositories/niko1221/strata/versions/46c152a1310f77cd2f0ce2c7cd213962df14fe83/manifest.json`
- Checked: 2026-10-29; manifest marks the archive complete and retains only the fixed commit shallow snapshot. The mirror measured 32,061,072 bytes after history removal; before removal it measured 299,764,165 bytes.
- Access: fixed-commit README and code tree are available; Git history is not retained under the over-100-MB repository rule.

## Repository Description

简体中文 README 自述 Strata 可通过桌面应用或终端使用，在本机运行模型以聊天、写代码和处理图片。桌面应用发布 Windows、Linux 和 macOS 安装包；首次启动会下载适合显卡的引擎，模型按用户选择获取。终端入口包括 `strata launch` 和用于配置外部编码工具的 `strata connect`。README 提到可以接入 Claude Code、Codex CLI、OpenCode 等客户端。

README 列出的硬件包括 NVIDIA GeForce RTX 20/30/40/50 系列、AMD Radeon RX 7700/7800/7900 与 RX 9060/9070、Radeon AI PRO R9700（Linux）、Linux Intel Arc、Apple Silicon 和 Ryzen AI Max；RX 6800/6900 被标为实验性支持。README 还给出部分大模型内存与磁盘需求，例如 DeepSeek 41 系列某些量化版本需要约 245–280 GB 空闲磁盘。上述平台、速度和资源说明均为 README 自述。

## Verified Facts

- 固定版本根 README 与中文 README 均已从 commit `46c152a1310f77cd2f0ce2c7cd213962df14fe83` 提取；manifest 标记 `complete: true`、`local_content_retained: true`，保留提交列表仅含该 commit。
- 归档前镜像为 299,764,165 字节，超过 100,000,000 字节阈值；清理历史后固定 commit 的浅快照为 32,061,072 字节。
- 固定版本 README 标注 MIT；该提交根目录 LICENSE 也以 MIT License 开始。
- README 提供 Windows、Linux、macOS 桌面安装包名称及终端安装命令；本卡没有运行安装程序。

## Analysis

Strata 的定位接近本地模型入口与桌面工作台，而非单一模型本身。README 所列 R9700 和部分 Radeon 支持使它值得作为本地 AI 环境的候选工具，但这些兼容性信息尚未在目标设备独立验证。大型模型还可能要求大量 RAM 或磁盘空间；需按具体模型和硬件文档确认，不能只根据显卡列表判断可运行。

## Unknowns and Limits

- 未在本机安装或启动 Strata；README 中的硬件兼容、模型能力及速度均未独立复测。
- README 未覆盖的操作系统、显卡驱动版本、ROCm 版本和具体模型组合仍待核实。
- 大仓库镜像只保存固定 commit 浅快照，完整代码树保留但历史不可用。
- 模型与首次启动引擎需另行下载，本次归档不包含外部模型权重。

## Relation To My Research

- 可作为本地模型运行和 AMD GPU 兼容性评估的候选工具；在目标 Radeon 设备上仍需单独实测。

## Research Value and Risks

对本地部署研究有一定参考价值，尤其是其 README 明确列出 AMD GPU 支持范围和模型资源需求。文档兼容性陈述不能替代真实环境中的安装、模型下载、推理和数值验证；大模型的磁盘与内存门槛也需先核实。

## Next Action

- [ ] 如需在 AMD 设备上使用，按固定版本 AMD 指南核实驱动、操作系统、引擎和模型组合后再实测。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:niko1221/strata", "label": "Strata", "type": "project"},
    {"id": "capability:local-model-inference", "label": "本地模型运行", "type": "capability"},
    {"id": "hardware:radeon-ai-pro-r9700", "label": "Radeon AI PRO R9700", "type": "hardware"}
  ],
  "edges": [
    {"source": "project:niko1221/strata", "target": "capability:local-model-inference", "relation": "README 将 Strata 描述为在个人电脑上运行本地 AI 的桌面和终端工具", "status": "source_claim", "evidence": "https://github.com/Niko1221/Strata/blob/46c152a1310f77cd2f0ce2c7cd213962df14fe83/README.zh-CN.md"},
    {"source": "project:niko1221/strata", "target": "hardware:radeon-ai-pro-r9700", "relation": "README 将 Radeon AI PRO R9700 列为 Linux 支持硬件", "status": "source_claim", "evidence": "https://github.com/Niko1221/Strata/blob/46c152a1310f77cd2f0ce2c7cd213962df14fe83/README.zh-CN.md"}
  ]
}
```
