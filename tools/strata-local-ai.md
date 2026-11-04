---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: strata-local-ai
subcategory: 本地 AI 工具
graph_include: true
summary: Strata 是用于本地聊天、编码与图像处理的桌面和终端工具，README 列出多类 NVIDIA、AMD、Intel 与 Apple 硬件支持。
key_points:
- 固定版本 README 列出 Radeon AI PRO R9700 Linux 支持，并报告特定模型与配置的吞吐；该数据是项目自报，未在本机复测。
- DeepSeekV4.1-Flash 大型量化模型需要约 245–280 GB 空闲磁盘；首次启动还会下载运行引擎和模型。
- 项目声明 MIT 许可；应用、驱动、引擎和模型适配范围仍需按目标硬件核对。
repositories:
- https://github.com/niko1221/strata
archive_manifests:
- storage/repositories/niko1221/strata/versions/ffa80d73133ea5c548aefe57889a16e8085a938f/manifest.json
discovery_urls:
- https://github.com/Niko1221/Strata
---

# Strata：本地 AI 桌面与终端工具

## 项目要点

Strata 提供桌面应用与终端入口，可在本机运行模型用于聊天、编码和图像处理；首次启动会按设备下载引擎，模型另行选择与下载。README 列出 Claude Code、Codex CLI、OpenCode、oh-my-pi、pi.dev、Hermes Agent 和 OpenClaw 等客户端连接方式。

固定版本 README 列出 NVIDIA RTX 20/30/40/50 系列、AMD Radeon RX 7700/7800/7900、RX 9060/9070、Radeon AI PRO R9700、Linux Intel Arc、Apple Silicon M1 或更新设备，以及 Ryzen AI Max；RX 6800/6900 被标为实验性支持。具体系统、驱动、引擎和模型组合应按项目安装指南核对。

## 性能与资源

README 报告 DeepSeekV4.1-Flash-1017 在 Strata 0.2.5 上的测试数据：单张 Radeon AI PRO R9700（251 GB 内存）使用 2.00 bpw 版本时，输出速度为 21–25 tokens/s，8K 提示词处理速度为 320–360 tokens/s；四张 R9700 的对应数据为 74–77 tokens/s 和 400–450 tokens/s。以上是项目报告的数据，本次没有独立运行或复测。

同一文档列出该模型 1.75、2.00、2.25 bpw 版本分别约 245、265、280 GB 空闲磁盘需求。README 说明超出内存的部分可从 SSD 读取；这不构成对任意硬件或模型性能的保证。

## 限制

- 未在本机安装或启动 Strata；兼容性与性能仍以项目文档声明为准。
- 大型模型需要大量磁盘空间，且首次启动会下载外部引擎和模型权重。
- 仓库声明 MIT 许可；模型及第三方运行组件需另行核实各自许可。

## 来源

- Repository: https://github.com/niko1221/strata
- Discovery URLs: https://github.com/Niko1221/Strata
- Capture records: `tools/2026-10-28-235936.md`; `tools/2026-11-04-020838.md`
- Archived code: `storage/repositories/niko1221/strata/mirror.git`
- Previous capture commit: `46c152a1310f77cd2f0ce2c7cd213962df14fe83`
- Current commit: `ffa80d73133ea5c548aefe57889a16e8085a938f`
- README: https://github.com/niko1221/strata/blob/ffa80d73133ea5c548aefe57889a16e8085a938f/README.zh-CN.md
- License: https://github.com/niko1221/strata/blob/ffa80d73133ea5c548aefe57889a16e8085a938f/LICENSE
- Archive manifest: `storage/repositories/niko1221/strata/versions/ffa80d73133ea5c548aefe57889a16e8085a938f/manifest.json`
- Checked: 2026-11-05; manifest reports a complete fixed-commit snapshot. The prior over-100-MB mirror was compacted; only the latest archived commit is retained.

## Knowledge Graph

```knowledge-graph
{"nodes":[{"id":"project:niko1221/strata","label":"Strata","type":"project"},{"id":"capability:local-model-inference","label":"本地模型运行","type":"capability"},{"id":"hardware:radeon-ai-pro-r9700","label":"Radeon AI PRO R9700","type":"hardware"},{"id":"model:deepseekv4.1-flash-1017","label":"DeepSeekV4.1-Flash-1017","type":"model"}],"edges":[{"source":"project:niko1221/strata","target":"capability:local-model-inference","relation":"README 将 Strata 描述为在桌面和终端运行本地模型的工具","status":"source_claim","evidence":"https://github.com/niko1221/strata/blob/ffa80d73133ea5c548aefe57889a16e8085a938f/README.zh-CN.md"},{"source":"project:niko1221/strata","target":"hardware:radeon-ai-pro-r9700","relation":"README 将 Radeon AI PRO R9700 列为 Linux 支持硬件并报告特定测试配置结果","status":"source_claim","evidence":"https://github.com/niko1221/strata/blob/ffa80d73133ea5c548aefe57889a16e8085a938f/README.zh-CN.md"},{"source":"project:niko1221/strata","target":"model:deepseekv4.1-flash-1017","relation":"README 报告该模型的磁盘需求与特定硬件吞吐数据","status":"source_claim","evidence":"https://github.com/niko1221/strata/blob/ffa80d73133ea5c548aefe57889a16e8085a938f/README.zh-CN.md"}]}
```
