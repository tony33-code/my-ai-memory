---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: strata-local-ai
subcategory: 本地 AI 工具
graph_include: true
summary: "Strata 是本地 AI 桌面应用和终端工具，提供 Windows、Linux 与 macOS 安装方式；硬件兼容性和性能未实测。"
key_points:
- "项目列出 NVIDIA、AMD、Intel、Apple Silicon 等设备；首次启动会按设备下载引擎和模型。"
- "本机未安装或运行，硬件兼容和模型性能仍以项目声明为准。"
- "许可为 MIT。"
repositories:
- https://github.com/niko1221/strata
archive_manifests:
- storage/repositories/niko1221/strata/versions/46c152a1310f77cd2f0ce2c7cd213962df14fe83/manifest.json
discovery_urls:
- https://github.com/Niko1221/Strata
---

# Strata：本地 AI 桌面与终端工具

## 项目要点

Strata 是本地模型的桌面与终端入口，用于在个人设备上聊天、写代码、处理图片并把模型接给外部 Agent。用户安装后选择模型，桌面端下载相应引擎，终端可用 `strata launch` 或 `strata connect` 配置客户端；支持硬件和资源要求按 README 清单另列。

Strata 可通过桌面应用或终端使用，在本机运行模型以聊天、写代码和处理图片。桌面应用发布 Windows、Linux 和 macOS 安装包；首次启动会下载适合显卡的引擎，模型按用户选择获取。终端入口包括 `strata launch` 和用于配置外部编码工具的 `strata connect`。README 提到可以接入 Claude Code、Codex CLI、OpenCode 等客户端。

兼容性列表包含 NVIDIA GeForce RTX 20/30/40/50 系列、AMD Radeon RX 7700/7800/7900 与 RX 9060/9070、Radeon AI PRO R9700（Linux）、Linux Intel Arc、Apple Silicon 和 Ryzen AI Max；RX 6800/6900 被标为实验性支持。README 还给出部分大模型内存与磁盘需求，例如 DeepSeek 41 系列某些量化版本需要约 245–280 GB 空闲磁盘。平台、速度和资源要求均来自项目文档，未独立验证。

## 核实结果



- 该版本采用 MIT 许可，根目录的 `LICENSE` 文件也标明 MIT。
- README 提供 Windows、Linux、macOS 桌面安装包名称及终端安装命令；未运行安装程序。

## 判断

Strata 的定位接近本地模型入口与桌面工作台，而非单一模型本身。README 所列 R9700 和部分 Radeon 支持使它值得作为本地 AI 环境的候选工具，但这些兼容性信息尚未在目标设备独立验证。大型模型还可能要求大量 RAM 或磁盘空间；需按具体模型和硬件文档确认，不能只根据显卡列表判断可运行。

## 限制

- 未在本机安装或启动 Strata；项目的硬件兼容、模型能力及速度均未独立复测。
- README 未覆盖的操作系统、显卡驱动版本、ROCm 版本和具体模型组合仍待核实。

- 模型与首次启动引擎需另行下载，本次归档不包含外部模型权重。

## 相关项目

- 可作为本地模型运行和 AMD GPU 兼容性评估的候选工具；在目标 Radeon 设备上仍需单独实测。

## 来源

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
