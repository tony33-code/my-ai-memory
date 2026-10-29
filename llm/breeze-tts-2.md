---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: breeze-tts-2
subcategory: 语音合成模型
graph_include: true
summary: Breeze TTS 2 是 BreezeBlue 的双语语音合成项目。固定版本 README 自述支持声音克隆、自然语言声音设计、语音风格引导和流式
  API；示例要求 Linux、Python 3.10+ 与 CUDA NVIDIA GPU。模型权重受研究和非商业用途限制。
key_points:
- 固定归档 commit 为 6eba901d1845353802652c708a4740fdfc5baa75，源码归档完整。
- README 自述支持中英双语、声音克隆、声音设计、语音引导和中文括号 vocal events。
- README 给出的 GPU 和延迟数据是项目自述；本次未下载模型或执行推理。
- README 区分 Apache 2.0 源代码与研究、非商业用途的模型权重及衍生模型。
repositories:
- https://github.com/breezeblue-ai/breeze-tts
archive_manifests:
- storage/repositories/breezeblue-ai/breeze-tts/versions/6eba901d1845353802652c708a4740fdfc5baa75/manifest.json
discovery_urls:
- https://github.com/breezeblue-ai/breeze-tts
---

# Breeze TTS 2：双语语音生成与声音控制

## Overview

固定 commit 的根 README 将 Breeze TTS 2 描述为面向实时交互的开放权重文本转语音模型。README 自述支持参考音频声音克隆、自然语言声音设计、保留参考说话人并调整表达的 Voice Direction，以及中英文生成和流式输出。本次只归档并阅读源码说明，没有下载权重或运行推理。

## Category

AI 模型与语音生成 / 语音合成模型

## Source

- Repository: https://github.com/breezeblue-ai/breeze-tts
- Discovery URL: https://github.com/breezeblue-ai/breeze-tts
- Capture record: `llm/2026-10-28-231433.md`
- Archived code: `storage/repositories/breezeblue-ai/breeze-tts/mirror.git`
- Captured commit: `6eba901d1845353802652c708a4740fdfc5baa75`
- README: https://github.com/breezeblue-ai/breeze-tts/blob/6eba901d1845353802652c708a4740fdfc5baa75/README.md
- Docker README: https://github.com/breezeblue-ai/breeze-tts/blob/6eba901d1845353802652c708a4740fdfc5baa75/docker/README.md
- License: https://github.com/breezeblue-ai/breeze-tts/blob/6eba901d1845353802652c708a4740fdfc5baa75/LICENSE
- Archive manifest: `storage/repositories/breezeblue-ai/breeze-tts/versions/6eba901d1845353802652c708a4740fdfc5baa75/manifest.json`
- Checked: 2026-10-29; the fixed-commit archive is complete with no warnings or submodules.
- Access: fixed-commit root and Docker README plus code mirror are available; external model weights were not downloaded.

## Repository Description

README 自述支持三类使用方式：提供参考音频与完整准确的逐字稿来克隆声音；仅用自然语言描述来设计声音；或在参考音频基础上用指令调整语气、情绪、节奏和表达。文本中可用标记加入笑、咳嗽、叹气等 vocal events，中文示例使用方括号标记。项目提供 PyTorch 命令行推理、单并发流式 API 和批量 API。

README 列出的环境是 Linux、Python 3.10+、CUDA-capable NVIDIA GPU 和独立获取的 Breeze TTS 2 checkpoint。README 称 eager 路径约需 7.7 GiB GPU 显存，建议 12 GB 显卡；`--fast-all` 路径约需 14.4 GiB，建议 24 GB 显卡。README 报告 warmed-up fast path 在 NVIDIA H100 上 TTFA 低于 40 ms、RTF 为 0.32；这些数值是仓库自述，未独立测量。

## Verified Facts

- 固定归档 commit 为 `6eba901d1845353802652c708a4740fdfc5baa75`，manifest 标记归档完整。
- 固定版本 README 声明源代码采用 Apache 2.0；并声明 Breeze TTS 2 权重、衍生模型和自托管输出仅供研究和非商业用途。两种许可范围不同，使用权重前须阅读权重许可全文。
- README 的快速开始只写 Linux 和 CUDA-capable NVIDIA GPU；没有说明 ROCm/AMD 推理路径。
- README 将 checkpoint 单独列为依赖；代码归档不代表模型权重已归档。

## Analysis

该项目把声音克隆、声音设计和表达控制整合在一套中英双语 TTS 推理接口中，适合与本库的 MegaTTS 3、OmniVoice 等语音合成模型对照。README 的示例依赖 NVIDIA CUDA，不能据此推断它能在 AMD/ROCm 环境运行。声音克隆需要参考录音及准确文本，使用真实人物声音前应取得授权；项目的非商业声明也应与权重许可一起核对。

## Unknowns and Limits

- 未下载 checkpoint、未安装依赖、未生成音频；显存、延迟、质量和语音控制效果都未在本机验证。
- README 的 H100 基准为项目自述，未提供本次独立复测证据。
- README 未说明 ROCm/AMD、Windows 或 macOS 支持情况。
- 外部权重与代码仓库分离；本次仅保留 Git 代码和 README。

## Relation To My Research

- 可与 [MegaTTS 3](megatts3.md) 和 [OmniVoice](omnivoice.md) 对照语音克隆、双语 TTS、参考音频条件和本地推理要求；目前没有证据表明这些项目互相依赖。

## Research Value and Risks

研究参考价值中等。固定版本提供了声音克隆、声音设计、实时流式推理的使用示例，但运行条件集中在 NVIDIA CUDA，且模型许可对权重和衍生模型有非商业限制。任何真实人物声音克隆都应先确认录音授权和使用边界。

## Next Action

- [ ] 如需部署，先核对 Hugging Face 权重许可，再在目标 GPU 上测试显存、流式延迟、音质和中文 vocal events。

## Knowledge Graph

```knowledge-graph
{
  "nodes": [
    {"id": "project:breezeblue-ai/breeze-tts", "label": "Breeze TTS 2", "type": "project"},
    {"id": "task:bilingual-text-to-speech", "label": "中英双语文本转语音", "type": "task"},
    {"id": "feature:voice-cloning-and-design", "label": "声音克隆与声音设计", "type": "feature"}
  ],
  "edges": [
    {"source": "project:breezeblue-ai/breeze-tts", "target": "task:bilingual-text-to-speech", "relation": "README 自述使用单一模型生成自然英文和中文语音", "status": "source_claim", "evidence": "https://github.com/breezeblue-ai/breeze-tts/blob/6eba901d1845353802652c708a4740fdfc5baa75/README.md"},
    {"source": "project:breezeblue-ai/breeze-tts", "target": "feature:voice-cloning-and-design", "relation": "README 提供参考音频克隆与自然语言声音设计示例", "status": "source_claim", "evidence": "https://github.com/breezeblue-ai/breeze-tts/blob/6eba901d1845353802652c708a4740fdfc5baa75/README.md"}
  ]
}
```
