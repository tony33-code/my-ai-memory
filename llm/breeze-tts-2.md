---
type: github
status: processed
created: 2026-10-29
record_kind: knowledge_card
card_id: breeze-tts-2
subcategory: 语音合成模型
graph_include: true
summary: "Breeze TTS 2 是中英双语语音生成项目，支持声音克隆、音色设计和语气控制。推理依赖 Linux、Python 3.10+ 与 CUDA NVIDIA GPU；模型权重仅限研究和非商业用途。"
key_points:
- "可用参考音频克隆声音、用自然语言设计音色，或通过指令调整语气、情绪和节奏；文本标记可生成笑声、咳嗽等声音事件。"
- "项目公布的 GPU 占用和延迟数据未独立复现；本机未下载权重或运行推理。"
- "代码为 Apache-2.0；模型权重及其衍生模型另受研究和非商业用途限制。"
repositories:
- https://github.com/breezeblue-ai/breeze-tts
archive_manifests:
- storage/repositories/breezeblue-ai/breeze-tts/versions/6eba901d1845353802652c708a4740fdfc5baa75/manifest.json
discovery_urls:
- https://github.com/breezeblue-ai/breeze-tts
---

# Breeze TTS 2：双语语音生成与声音控制

## 项目要点

Breeze TTS 2 是中英文语音生成模型，除文本转语音外，还提供参考音色克隆、描述式声音设计和表达控制，适用于需要生成或调整说话声音的流程。输入可是一段文本、参考音频或声音描述，按下文选择推理接口；模型和硬件条件保持按项目文档记录。

项目支持三类使用方式：提供参考音频与完整准确的逐字稿来克隆声音；仅用自然语言描述来设计声音；或在参考音频基础上用指令调整语气、情绪、节奏和表达。文本中可用标记加入笑、咳嗽、叹气等 vocal events，中文示例使用方括号标记。项目提供 PyTorch 命令行推理、单并发流式 API 和批量 API。

运行环境是 Linux、Python 3.10+、CUDA-capable NVIDIA GPU 和独立获取的 Breeze TTS 2 checkpoint。项目称 eager 路径约需 7.7 GiB GPU 显存，建议 12 GB 显卡；`--fast-all` 路径约需 14.4 GiB，建议 24 GB 显卡。项目报告 warmed-up fast path 在 NVIDIA H100 上 TTFA 低于 40 ms、RTF 为 0.32；这些数值是仓库自述，未独立测量。

## 核实结果

- 源代码采用 Apache 2.0； Breeze TTS 2 权重、衍生模型和自托管输出仅供研究和非商业用途。两种许可范围不同，使用权重前须阅读权重许可全文。
- README 的快速开始只写 Linux 和 CUDA-capable NVIDIA GPU；没有说明 ROCm/AMD 推理路径。
- checkpoint 需单独获取；代码归档不代表模型权重已归档。

## 判断

该项目把声音克隆、声音设计和表达控制整合在一套中英双语 TTS 推理接口中，适合与本库的 MegaTTS 3、OmniVoice 等语音合成模型对照。README 的示例依赖 NVIDIA CUDA，不能据此推断它能在 AMD/ROCm 环境运行。声音克隆需要参考录音及准确文本，使用真实人物声音前应取得授权；项目的非商业声明也应与权重许可一起核对。

## 限制

- 未下载 checkpoint、未安装依赖、未生成音频；显存、延迟、质量和语音控制效果都未在本机验证。
- README 的 H100 基准为项目自述，未提供本次独立复测证据。
- README 未说明 ROCm/AMD、Windows 或 macOS 支持情况。
- 外部权重与代码仓库分离；本次仅保留 Git 代码和 README。

## 相关项目

- 可与 [MegaTTS 3](megatts3.md) 和 [OmniVoice](omnivoice.md) 对照语音克隆、双语 TTS、参考音频条件和本地推理要求；目前没有证据表明这些项目互相依赖。

## 来源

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
